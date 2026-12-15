"""Final experiment, step 1: the clarification check (gate) on every final task.

Sends BOTH the incomplete prompt and the complete (original) prompt through the
separate check step G1 ("is anything left open? if yes, ask one question"),
thinking off, temperature 0, seed 42. This is the wording that asked on all 14
incomplete prompts in the 14-task pilot (results/gate_v2).

Uses the prompts and settings defined in run_gate_v2.py, so nothing differs from
the pilot. Finished calls are skipped; stop and resume any time. About 5-15 s
per call.

  .venv/bin/python3 v3_gate.py
  .venv/bin/python3 v3_gate.py --limit 2        # quick test on two tasks
"""
import argparse
from collections import Counter, defaultdict

from run_gate_v2 import CONDITIONS, interpret
from v3_common import (FINAL, baseline_config, chat_once, connect,
                       final_task_ids, load_json, load_tasks, save_json)

OUT = FINAL / "gate"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--conditions", nargs="+", default=["G1_open_check"],
                        choices=list(CONDITIONS))
    args = parser.parse_args()

    ids = final_task_ids()
    if args.limit:
        ids = ids[:args.limit]
    tasks = load_tasks()
    config = baseline_config()

    manifest = {"purpose": "final experiment clarification gate, thinking off",
                "model": config["model"], "model_digest": config["model_digest"],
                "conditions": {c: CONDITIONS[c] for c in args.conditions}}
    manifest_file = OUT / "manifest.json"
    if manifest_file.exists():
        if load_json(manifest_file) != manifest:
            raise SystemExit("Prompts or settings changed since the first run. "
                             "Move results/final/gate aside to start fresh.")
    else:
        save_json(manifest_file, manifest)

    client = connect(config)
    jobs = [(c, v, t) for c in args.conditions
            for v in ("incomplete", "complete") for t in ids]
    counts = defaultdict(Counter)
    for number, (condition, variant, task_id) in enumerate(jobs, start=1):
        spec = CONDITIONS[condition]
        file = OUT / condition / variant / f"task_{task_id}.json"
        if file.exists():
            status = load_json(file)["status"]
            counts[(condition, variant)][status] += 1
            print(f"[{number}/{len(jobs)}] {variant} task {task_id}: "
                  f"already saved ({status})", flush=True)
            continue
        prompt = tasks[task_id]["incomplete_prompt" if variant == "incomplete"
                                else "original_prompt"]
        user = ("Function specification:\n\n" + prompt) if spec["wrap_user"] else prompt
        messages = [{"role": "system", "content": spec["system"]},
                    {"role": "user", "content": user}]
        try:
            record = chat_once(client, config, messages, spec["options"],
                               spec["think"], spec["schema"])
        except Exception as error:
            save_json(OUT / "error.json", {"condition": condition,
                                           "variant": variant,
                                           "task_id": task_id,
                                           "error": str(error)})
            raise SystemExit(f"Request failed; earlier results are saved: {error}")
        status, question = interpret(condition, record)
        record.update(condition=condition, variant=variant, task_id=task_id,
                      status=status, question=question)
        save_json(file, record)
        counts[(condition, variant)][status] += 1
        print(f"[{number}/{len(jobs)}] {variant} task {task_id}: {status} "
              f"({record['elapsed_seconds']}s)", flush=True)
        if question:
            print(f"      Q: {question}", flush=True)

    print("\nQuestions asked:")
    for (condition, variant), counter in counts.items():
        print(f"  {condition} {variant:<10} asked {counter['ASKED']} / "
              f"{sum(counter.values())}   {dict(counter)}")
    print("\nNext: .venv/bin/python3 v3_labels.py")


if __name__ == "__main__":
    main()
