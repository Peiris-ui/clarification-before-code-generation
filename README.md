# Clarification Before Code Generation

Individual project for *Neural Code Analysis 2026* (USI), by Shonali Peiris.

**Question.** A task description leaves one detail open. Does it help a small local code model (Qwen3.5:9b) to ask one clarifying question and get the answer before it writes the code?

## Main result

32 Python tasks from McEval-Hard, one sentence removed from each task text, one attempt per task and condition, temperature 0.

| Condition | Tasks solved (of 32) |
| --- | --- |
| 1. Complete text, no question | 32 |
| 2. One detail removed, no question | 17 |
| 3. One detail removed, the model asks, the answer is given | 25 |
| 4. Complete text, the model asks, empty reply | 27 |

All final tables are in `results/final/analysis.md` and `results/final/per_task.csv`. The written report is submitted to the course.

## How the pipeline works

1. **Check step** (`v3_gate.py`): the model reads the task text and, if some behaviour is left open, writes one question. Thinking off, JSON output, 600 tokens.
2. **Answer sheet**: for every task a fixed answer was written before the runs (`data/prompt_variants/task_N.json`). If the question targets the removed detail, the reply is the original sentence. Otherwise the reply is "No further relevant information is available." Whether a question targets the removed detail is a label we set (`results/final/gate/question_labels.json`).
3. **Code step** (`v3_stage2.py`): the model gets the task text, its question and the reply, and writes the function. Thinking on, 16,384 output tokens, one attempt.
4. **Tests** (`v3_analyze.py`): generated code runs against the hidden tests in Docker (no network, 10 s limit).

## Requirements

- macOS or Linux, Python 3.12 or newer
- [Ollama](https://ollama.com) running locally with `qwen3.5:9b` (the exact model digest of our runs is in `results/baseline_16384/config.json`)
- Docker with the image `python:3.12.10-slim`
- Python packages: `ollama` (all scripts) and `datasets` (only `v3_draw_pool.py`)

    python3 -m venv .venv
    .venv/bin/pip install ollama datasets
    ollama pull qwen3.5:9b
    docker pull python:3.12.10-slim

## Folder guide

| Path | Content |
| --- | --- |
| `data/baseline_tasks.json` | the first 50 random tasks (seed 42) with prompts and hidden tests |
| `data/extra_pool.json`, `data/extra_pool2.json` | two more random samples of 50 tasks (seed 42), drawn with `v3_draw_pool.py` |
| `data/prompt_variants/` | 39 files: the 32 final tasks (complete prompt, incomplete prompt, removed detail, answer sheet), 5 tasks used only in the pilot (56, 108, 151, 152, 207) and 2 excluded tasks (216, 221) |
| `data/final_task_ids.json` | the 32 final tasks |
| `data/pilot_tasks/`, `data/task_reviews/` | the two-task test of November (tasks 3 and 5) and early review notes |
| `reports/` | the task prompts as plain text, used for reading and review |
| `results/baseline_16384/`, `results/evaluation_16384_*` | condition 1 for the first 50 tasks |
| `results/baseline_extra/` | condition 1 for the candidates of the two extra samples |
| `results/clarification_batch_v1/` | first attempt: one prompt "ask a question or write code" (0 questions on 14 tasks) |
| `results/gate_v2/`, `results/stage2_v2/` | the 14-task pilot: separate check step (all wordings G0 to G3) and its code step |
| `results/final/gate/` | check step on the 32 final tasks (incomplete and complete prompts) and the question labels |
| `results/final/stage2/` | generated code of conditions 2, 3 and 4 |
| `results/final/analysis.md`, `per_task.csv` | final tables |
| `results/final_24tasks/` | an interim analysis of the first 24 tasks (first and second sample), made before the 8 tasks of the third sample were added; kept for transparency |
| `results/baseline`, `baseline_8192`, `diagnostic_*`, `pilot_*`, `setup_task_0_*` | earlier runs, kept for transparency |

## Replicate the study

Run everything from the project folder. Ollama and Docker must be running. All calls use temperature 0 and seed 42. A full rerun takes several hours on a laptop. Finished tasks are skipped, so every step can be stopped and resumed.

    # 1. Condition 1 on the first 50 tasks
    .venv/bin/python3 run_baseline_16384.py
    .venv/bin/python3 test_baseline_16384.py --limit 50

    # 2. The two extra samples are saved in data/. To draw them again, use a copy
    #    without data/extra_pool*.json and run the next line twice: the first run
    #    writes extra_pool.json, the second extra_pool2.json (needs internet).
    .venv/bin/python3 v3_draw_pool.py

    # 3. Condition 1 on the candidates of the two extra samples
    .venv/bin/python3 v3_baseline_extra.py --ids 3 30 69 77 120 146 198 204 215 216
    .venv/bin/python3 v3_baseline_extra.py --ids 6 22 26 61 67 200 203 220 221

    # 4. The 32 final tasks are listed in data/final_task_ids.json.
    #    Their incomplete prompts and answer sheets are in data/prompt_variants/
    #    (written by hand with Claude and checked against the tests; not generated).

    # 5. Check step (questions) on incomplete and complete prompts
    .venv/bin/python3 v3_gate.py

    # 6. Question labels: use our file results/final/gate/question_labels.json,
    #    or label the questions yourself with:  .venv/bin/python3 v3_labels.py

    # 7. Code step for conditions 2, 3 and 4
    .venv/bin/python3 v3_stage2.py --mode direct_incomplete
    .venv/bin/python3 v3_stage2.py --mode clarified
    .venv/bin/python3 v3_stage2.py --mode clarified_complete

    # 8. Run the tests and build the tables
    .venv/bin/python3 v3_analyze.py

Step 8 needs only Docker and the saved outputs, so all tables can be rebuilt without running the model again.

Identical outputs on another machine are likely but not guaranteed, even at temperature 0. The raw outputs of our runs are in `results/`.

## Earlier scripts (pilot and first attempts)

| Script | Purpose |
| --- | --- |
| `generate_first_task.py`, `run_baseline.py`, `test_baseline.py`, `run_baseline_8192.py`, `test_baseline_8192.py` | first test task and the first baseline runs |
| `diagnose_*.py`, `test_diagnostic_*.py` | checks of the token limit on failed baseline tasks |
| `run_pilot_task3.py`, `run_pilot_task5.py`, `run_pilot_task5_original.py`, `resume_pilot_task3_simulated.py`, `test_pilot_*.py` | the two-task test of November |
| `run_clarification_batch.py`, `test_clarification_batch.py` | first attempt, one prompt "ask or code" |
| `run_gate_v2.py`, `summarize_gate_v2.py`, `review_questions_v2.py`, `run_stage2_v2.py`, `evaluate_stage2_v2.py`, `show_table_v2.py`, `v2_common.py` | the 14-task pilot with the separate check step (G0 to G3) |

## Data source

Task texts and hidden tests come from [McEval-Hard](https://huggingface.co/datasets/Devy1/mceval-hard) (Giagnorio, Martin-Lopez, Bavota; CC-BY-SA-4.0), Python split, derived from McEval. The files in `data/` are derived from it and are shared under the same license.

## Use of generative AI

Claude (Anthropic) assisted with the study design, the scripts, the incomplete prompts and answer sheets, the question labels. The author chose the question, ran all experiments and checked the results. Details are in the report. Qwen3.5:9b is the model under study.
