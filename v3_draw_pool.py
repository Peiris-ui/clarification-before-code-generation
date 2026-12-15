"""v3 step 1: draw extra candidate tasks. No model is run here.

The professors asked for about 30 tasks that Qwen passes with the complete
prompt. Besides your current 50, this draws more tasks from the MCEval-hard
Python split with the same random seed (42), skipping setup task 0 and the 50
tasks already chosen.

Saves (first draw / second draw / ...)
  data/extra_pool.json,  data/extra_pool2.json, ...   prompts AND tests
  reports/extra_pool_for_review.txt, ...              prompts only
The script never overwrites a pool file. A new draw skips the tasks of every
earlier pool, so the same task is never drawn twice.

Run from the project folder:
  .venv/bin/python3 v3_draw_pool.py            (default: 50 tasks)
  .venv/bin/python3 v3_draw_pool.py --n 60
"""
import argparse
import json
import random
from pathlib import Path

from datasets import load_dataset

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=50)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    saved = json.loads((ROOT / "data/baseline_tasks.json").read_text("utf-8"))
    chosen = {t["task_id"] for t in saved["tasks"]}
    excluded = set(saved.get("excluded_setup_task_ids", [0])) | chosen

    # skip every task of an earlier pool, and pick a free output name
    earlier = sorted((ROOT / "data").glob("extra_pool*.json"))
    for pool_file in earlier:
        excluded |= {t["task_id"]
                     for t in json.loads(pool_file.read_text("utf-8"))["tasks"]}
    n_out = 1
    while True:
        suffix = "" if n_out == 1 else str(n_out)
        out = ROOT / f"data/extra_pool{suffix}.json"
        if not out.exists():
            break
        n_out += 1
    print(f"Earlier pool files: {[f.name for f in earlier]} -> writing {out.name}")

    ds = load_dataset("Devy1/mceval-hard", split="python")
    names = ds.column_names
    print("Dataset columns:", names, "| rows:", len(ds))

    # Safety check 1: the saved 50 tasks must be the same rows of this dataset
    # (task_id = row number), otherwise the pool would be drawn from the wrong
    # numbering.
    for t in saved["tasks"]:
        i = t["task_id"]
        if not (0 <= i < len(ds)) or ds[i]["prompt"] != t["prompt"]:
            raise SystemExit(
                f"Task {i} of your saved selection does not match this dataset. "
                "Stop and send me this message together with the column names."
            )
    first = saved["tasks"][0]
    # Find which dataset columns hold the tests and the original id.
    tests_key = next((k for k in names
                      if ds[first["task_id"]][k] == first["tests"]), None)
    id_key = next((k for k in names
                   if ds[first["task_id"]][k] == first["original_mceval_id"]),
                  None)
    if tests_key is None:
        raise SystemExit("Could not find the tests column. Columns: "
                         f"{names}. Send me this message.")
    print("Tests column:", tests_key, "| original id column:", id_key)
    for t in saved["tasks"]:
        if ds[t["task_id"]][tests_key] != t["tests"]:
            raise SystemExit(f"Tests of task {t['task_id']} differ from the "
                             "saved selection. Stop and send me this message.")
    print("Check passed: your 50 saved tasks match the dataset exactly.")

    fingerprint = getattr(ds, "_fingerprint", None)
    if fingerprint and saved.get("dataset_fingerprint") \
            and fingerprint != saved["dataset_fingerprint"]:
        print("NOTE: dataset fingerprint differs from the saved one "
              f"({fingerprint} vs {saved['dataset_fingerprint']}); the row "
              "check above passed, so the content is the same.")

    remaining = sorted(i for i in range(len(ds)) if i not in excluded)
    drawn = sorted(random.Random(args.seed).sample(remaining, args.n))
    print(f"{len(remaining)} tasks left to draw from; drew {len(drawn)}.")

    tasks = [{
        "task_id": i,
        "original_mceval_id": ds[i][id_key] if id_key else None,
        "prompt": ds[i]["prompt"],
        "tests": ds[i][tests_key],
    } for i in drawn]

    pool = {
        "dataset": saved.get("dataset", "Devy1/mceval-hard"),
        "split": saved.get("split", "python"),
        "dataset_fingerprint": fingerprint,
        "selection_seed": args.seed,
        "how": ("random.Random(seed).sample over all row numbers except the "
                "setup task, the 50 tasks in data/baseline_tasks.json and the "
                "tasks of every earlier extra_pool file"),
        "excluded_task_ids": sorted(excluded),
        "number_of_tasks": len(tasks),
        "tasks": tasks,
    }
    out.write_text(json.dumps(pool, indent=2, ensure_ascii=False),
                   encoding="utf-8")

    (ROOT / "reports").mkdir(exist_ok=True)
    lines = []
    for t in tasks:
        lines += [f"=== task {t['task_id']} ({t['original_mceval_id']}) ===",
                  t["prompt"].rstrip(), ""]
    review = ROOT / f"reports/extra_pool{'' if n_out == 1 else n_out}_for_review.txt"
    review.write_text("\n".join(lines), encoding="utf-8")

    print("\nDrawn task ids:", drawn)
    print(f"Saved: data/{out.name}  and  reports/{review.name}")
    print(f"Next: send data/{out.name} to Claude in the chat.")


if __name__ == "__main__":
    main()
