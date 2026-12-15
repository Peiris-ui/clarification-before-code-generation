"""v3 step 2: run the COMPLETE prompt of extra tasks and test the code.

Same model, same settings and same code-only system prompt as your 16k
baseline (read from results/baseline_16384/config.json), so the results are
comparable with the 50 baseline tasks. Tests are never sent to the model.

Saves
  results/baseline_extra/task_N/response.json     (one file per task, resumable)
  results/baseline_extra/evaluation_<time>/summary.json
         same layout as results/evaluation_16384_*/summary.json

Needs Ollama running and Docker Desktop open.

  caffeinate -i .venv/bin/python3 v3_baseline_extra.py --ids 11 32 37
  caffeinate -i .venv/bin/python3 v3_baseline_extra.py --ids-file data/extra_selected_ids.json
"""
import argparse
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from v2_common import (PROJECT, baseline_config, chat_once, check_evaluator,
                       connect, docker_image, evaluate, load_json, save_json,
                       strip_fence)

OUT = PROJECT / "results/baseline_extra"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ids", type=int, nargs="*", default=[])
    parser.add_argument("--ids-file", help="JSON list of task ids")
    args = parser.parse_args()

    ids = list(args.ids)
    if args.ids_file:
        ids += load_json(PROJECT / args.ids_file)
    ids = sorted(set(ids))
    if not ids:
        raise SystemExit("Give --ids 11 32 ... or --ids-file <file>.")

    pool = {}
    for pool_file in sorted((PROJECT / "data").glob("extra_pool*.json")):
        for t in load_json(pool_file)["tasks"]:
            pool[t["task_id"]] = t
    unknown = [i for i in ids if i not in pool]
    if unknown:
        raise SystemExit(f"Not in any data/extra_pool*.json file: {unknown}")

    config = baseline_config()
    image = docker_image()          # fail early, before the long generation
    check_evaluator(image)
    client = connect(config)

    config_file = OUT / "config.json"
    if config_file.exists():
        if load_json(config_file) != config:
            raise SystemExit("Baseline settings changed since the first run "
                             "of this folder. Stop and check.")
    else:
        save_json(config_file, config)

    started_all = time.perf_counter()
    for position, task_id in enumerate(ids, start=1):
        file = OUT / f"task_{task_id}" / "response.json"
        if file.exists():
            print(f"[{position}/{len(ids)}] task {task_id}: already saved",
                  flush=True)
            continue
        messages = [
            {"role": "system", "content": config["system_prompt"]},
            {"role": "user", "content": pool[task_id]["prompt"]},
        ]
        print(f"[{position}/{len(ids)}] task {task_id}: generating...",
              flush=True)
        try:
            record = chat_once(client, config, messages, config["options"],
                               config["think"])
        except Exception as error:      # keep earlier answers, stop cleanly
            save_json(OUT / f"task_{task_id}" / f"error_{time.time_ns()}.json",
                      {"error": str(error)})
            print(f"Request failed: {error}\nStopped. Earlier answers are saved.")
            break
        record["task_id"] = task_id
        save_json(file, record)
        print(f"   saved: {record['elapsed_seconds']}s, "
              f"finish={record['done_reason']}, "
              f"tokens={record['generated_tokens']}", flush=True)

    # ---- evaluation of every saved task in the list
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    folder = OUT / f"evaluation_{stamp}"
    rows = []
    for task_id in ids:
        file = OUT / f"task_{task_id}" / "response.json"
        if not file.exists():
            continue
        record = load_json(file)
        code = strip_fence(record["content"])
        finish = record["done_reason"]
        if not code:
            result = {"status": "NO_ANSWER"}
        elif finish == "length":
            result = {"status": "OUTPUT_LIMIT_INCOMPLETE"}
        else:
            result = evaluate(image, code, pool[task_id]["tests"])
            result.pop("stdout", None)
            result.pop("stderr", None)
        result.update(task_id=task_id, finish_reason=finish,
                      generated_tokens=record["generated_tokens"],
                      elapsed_seconds_generation=record["elapsed_seconds"])
        rows.append(result)
        print(f"task {task_id}: {result['status']}", flush=True)

    save_json(folder / "summary.json", {
        "evaluated_tasks": len(rows),
        "counts": dict(Counter(r["status"] for r in rows)),
        "results": rows,
    })
    passed = [r["task_id"] for r in rows if r["status"] == "PASS"]
    failed = [(r["task_id"], r["status"]) for r in rows if r["status"] != "PASS"]
    print(f"\nPASS ({len(passed)} of {len(rows)}): {passed}")
    print(f"Not passing: {failed}")
    print(f"Total time: {(time.perf_counter() - started_all) / 60:.1f} min")
    print("Saved in:", folder)


if __name__ == "__main__":
    main()
