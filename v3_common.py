"""Shared helpers for the final (v3) experiment.

Reuses everything from v2_common.py (model connection, Docker evaluator, JSON
helpers) and only changes WHICH tasks are used:
  - the task list comes from data/final_task_ids.json
  - original prompts and tests come from data/baseline_tasks.json (the 50) and,
    for the extra tasks, from data/extra_pool*.json
  - results go into results/final/ so the v2 pilot results stay untouched
"""
from v2_common import (NO_INFO_REPLY, PROJECT, baseline_config, chat_once,  # noqa: F401
                       check_evaluator, connect, docker_image, evaluate,
                       load_json, parse_json_object, save_json, strip_fence)

FINAL = PROJECT / "results/final"


def final_task_ids():
    file = PROJECT / "data/final_task_ids.json"
    if not file.exists():
        raise SystemExit("data/final_task_ids.json is missing. It must hold the "
                         "final list of task ids, for example [8, 23, 87].")
    ids = load_json(file)
    if len(ids) != len(set(ids)):
        raise SystemExit("data/final_task_ids.json contains a repeated id.")
    return ids


def load_tasks(ids=None):
    """Original prompt, incomplete prompt, answer sheet and tests per task."""
    ids = ids if ids is not None else final_task_ids()
    lookup = {t["task_id"]: t
              for t in load_json(PROJECT / "data/baseline_tasks.json")["tasks"]}
    for pool_file in sorted((PROJECT / "data").glob("extra_pool*.json")):
        for t in load_json(pool_file)["tasks"]:
            lookup.setdefault(t["task_id"], t)
    tasks = {}
    for task_id in ids:
        variant_file = PROJECT / f"data/prompt_variants/task_{task_id}.json"
        if not variant_file.exists():
            raise SystemExit(f"Task {task_id}: no data/prompt_variants file.")
        variant = load_json(variant_file)
        base = lookup.get(task_id)
        if base is None:
            raise SystemExit(f"Task {task_id} is not in baseline_tasks.json "
                             "or extra_pool.json.")
        if variant["task_id"] != task_id:
            raise SystemExit(f"Task id mismatch for {task_id}")
        if variant["original_prompt"] != base["prompt"]:
            raise SystemExit(f"Original prompt changed for task {task_id}")
        answers = [k for k in variant if k.startswith("clarification_answer")]
        if len(answers) != 1:
            raise SystemExit(f"Task {task_id}: expected exactly one "
                             "clarification_answer field")
        tasks[task_id] = {
            "task_id": task_id,
            "original_prompt": base["prompt"],
            "incomplete_prompt": variant["incomplete_prompt"],
            "removed_requirement": variant["removed_requirement"],
            "answer": variant[answers[0]],
            "tests": base["tests"],
        }
    return tasks


def baseline_statuses():
    """Status of the COMPLETE prompt (condition 1) for every task we have.

    Merges the 50-task 16k baseline evaluation and every evaluation of the
    extra tasks; a later evaluation overrides an earlier one.
    """
    rows = {}
    for pattern in ("results/evaluation_16384_*",
                    "results/baseline_extra/evaluation_*"):
        for folder in sorted(PROJECT.glob(pattern)):
            summary = folder / "summary.json"
            if summary.exists():
                for row in load_json(summary)["results"]:
                    rows[row["task_id"]] = row["status"]
    return rows
