"""v2 step 4: what happens to the CODE after a question is asked and answered?

Two modes, both using the same code-only system prompt, thinking ON and sampling
settings as the 16k baseline (so results compare with the original-prompt
baseline):

  clarified          For every task where the chosen gate condition asked a
                     question on the incomplete prompt, answer it and let the model
                     write the code. Relevant question -> the answer-sheet text for
                     that task. Question about something else -> "No further
                     relevant information is available." (proposal rule).
                     Needs your labels from review_questions_v2.py.
  direct_incomplete  Incomplete prompt, no question allowed (the proposal's
                     condition 2). Needed so condition 3 can be compared fairly.

Each call takes roughly 1.5-6 minutes (thinking on). Finished tasks are skipped;
stop with Ctrl+C and resume any time.

    python run_stage2_v2.py --mode clarified --source G1_open_check
    python run_stage2_v2.py --mode direct_incomplete
"""
import argparse

from v2_common import (NO_INFO_REPLY, PROJECT, TASK_IDS, baseline_config,
                       chat_once, connect, load_json, load_tasks, save_json)

GATE = PROJECT / "results/gate_v2"
OUT = PROJECT / "results/stage2_v2"

FOLLOW_UP = (
    "\n\nThe single clarification round is complete. Now implement the "
    "requested function. Return the complete function and any required "
    "imports. Return only Python code, without Markdown fences or "
    "explanations. Do not ask another question."
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["clarified", "direct_incomplete"],
                        required=True)
    parser.add_argument("--source", default="G1_open_check",
                        help="gate condition whose questions to answer "
                             "(clarified mode only)")
    parser.add_argument("--limit", type=int, default=len(TASK_IDS))
    args = parser.parse_args()

    config = baseline_config()
    tasks = load_tasks()
    folder = OUT / (f"clarified_{args.source}" if args.mode == "clarified"
                    else "direct_incomplete")

    jobs = []
    if args.mode == "direct_incomplete":
        jobs = [(t, None, None, None) for t in TASK_IDS[:args.limit]]
    else:
        labels_file = GATE / "question_labels.json"
        labels = load_json(labels_file) if labels_file.exists() else {}
        for t in TASK_IDS[:args.limit]:
            file = GATE / args.source / "incomplete" / f"task_{t}.json"
            if not file.exists():
                continue
            gate = load_json(file)
            if gate["status"] != "ASKED":
                continue
            label = labels.get(f"{args.source}|{t}")
            if label is None:
                print(f"Task {t}: question not labelled yet; skipped "
                      "(run review_questions_v2.py).")
                continue
            if label == "relevant":
                answer, source = tasks[t]["answer"], "answer_sheet"
            else:
                answer, source = NO_INFO_REPLY, "no_info_reply"
            jobs.append((t, gate["question"], answer, source))

    if not jobs:
        raise SystemExit("Nothing to run for this mode/source.")

    manifest = {"mode": args.mode, "source": args.source,
                "model_digest": config["model_digest"],
                "system_prompt": config["system_prompt"],
                "options": config["options"], "think": config["think"]}
    manifest_file = folder / "manifest.json"
    if manifest_file.exists():
        if load_json(manifest_file) != manifest:
            raise SystemExit("Settings changed since the first run of this folder.")
    else:
        save_json(manifest_file, manifest)

    client = connect(config)
    for number, (t, question, answer, answer_source) in enumerate(jobs, start=1):
        file = folder / f"task_{t}.json"
        if file.exists():
            print(f"[{number}/{len(jobs)}] task {t}: already saved "
                  f"({load_json(file)['status']})", flush=True)
            continue

        messages = [{"role": "system", "content": config["system_prompt"]},
                    {"role": "user", "content": tasks[t]["incomplete_prompt"]}]
        if question is not None:
            messages += [{"role": "assistant", "content": question},
                         {"role": "user", "content": answer + FOLLOW_UP}]

        print(f"[{number}/{len(jobs)}] task {t}: generating...", flush=True)
        try:
            record = chat_once(client, config, messages, config["options"],
                               config["think"])
        except Exception as error:
            save_json(folder / f"error_task_{t}.json", {"error": str(error)})
            raise SystemExit(f"Request failed; earlier results are saved: {error}")

        if record["done_reason"] == "length":
            status = "OUTPUT_LIMIT"
        elif not record["content"].strip():
            status = "NO_ANSWER"
        else:
            status = "CODE_READY"
        record.update(task_id=t, mode=args.mode, status=status,
                      question=question, answer_given=answer,
                      answer_source=answer_source)
        save_json(file, record)
        print(f"      {status} ({record['elapsed_seconds']}s, "
              f"{record['generated_tokens']} tokens)", flush=True)

    print("\nNext: python evaluate_stage2_v2.py")


if __name__ == "__main__":
    main()
