"""v2 step 5: run the generated code in Docker and compare conditions.

Uses the same sandbox as the earlier evaluations (no network, 10 s limit).
Needs Docker running and the python:3.12.10-slim image already pulled.
Compares, per task:
  original prompt (16k baseline)  |  incomplete, no question  |
  incomplete + question answered (falls back to the "no question" result when
  the gate did not ask, because the prompt is then identical)
"""
import argparse
from datetime import datetime, timezone

from v2_common import (PROJECT, TASK_IDS, check_evaluator, docker_image,
                       evaluate, load_json, load_tasks, save_json, strip_fence)

STAGE2 = PROJECT / "results/stage2_v2"
GATE = PROJECT / "results/gate_v2"


def baseline_statuses():
    folders = sorted((PROJECT / "results").glob("evaluation_16384_*"))
    if not folders:
        return {}
    summary = load_json(folders[-1] / "summary.json")
    return {r["task_id"]: r["status"] for r in summary["results"]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="G1_open_check")
    args = parser.parse_args()

    tasks = load_tasks()
    image = docker_image()
    check_evaluator(image)

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    out = STAGE2 / f"evaluation_{stamp}"
    results = {}  # (folder_name, task_id) -> result dict

    for folder in sorted(p for p in STAGE2.iterdir()
                         if p.is_dir() and not p.name.startswith("evaluation_")):
        for t in TASK_IDS:
            file = folder / f"task_{t}.json"
            if not file.exists():
                continue
            record = load_json(file)
            if record["status"] == "CODE_READY":
                code = strip_fence(record["content"])
                result = evaluate(image, code, tasks[t]["tests"]) if code \
                    else {"status": "NO_ANSWER"}
                result.pop("stdout", None)
                result.pop("stderr", None)
            elif record["status"] == "OUTPUT_LIMIT":
                result = {"status": "OUTPUT_LIMIT_INCOMPLETE"}
            else:
                result = {"status": record["status"]}
            result["task_id"] = t
            results[(folder.name, t)] = result
            print(f"{folder.name} task {t}: {result['status']}", flush=True)

    base = baseline_statuses()
    clar_name = f"clarified_{args.source}"
    rows = []
    for t in TASK_IDS:
        direct = results.get(("direct_incomplete", t), {}).get("status")
        clar = results.get((clar_name, t), {}).get("status")
        asked = (GATE / args.source / "incomplete" / f"task_{t}.json").exists() and \
            load_json(GATE / args.source / "incomplete" / f"task_{t}.json")["status"] == "ASKED"
        cond3 = clar if clar else (direct if not asked else None)
        rows.append({"task_id": t, "original_prompt": base.get(t),
                     "incomplete_direct": direct, "gate_asked": asked,
                     "incomplete_plus_answered_question": clar,
                     "condition3_effective": cond3})

    def passes(key):
        values = [r[key] for r in rows if r[key] is not None]
        return f"{sum(v == 'PASS' for v in values)} / {len(values)}"

    print(f"\n{'task':>4} | {'original':<24} | {'incomplete direct':<24} | "
          f"{'asked':<5} | {'after answered question':<24} | condition 3")
    for r in rows:
        print(f"{r['task_id']:>4} | {str(r['original_prompt']):<24} | "
              f"{str(r['incomplete_direct']):<24} | {str(r['gate_asked']):<5} | "
              f"{str(r['incomplete_plus_answered_question']):<24} | "
              f"{r['condition3_effective']}")
    if not any(r["incomplete_direct"] for r in rows):
        print("\nNOTE: direct_incomplete has not been run, so condition 3 only "
              "covers the tasks where a question was asked. Run\n"
              "  python run_stage2_v2.py --mode direct_incomplete\n"
              "for a fair comparison.")
    print("\nPASS counts (tasks with a result):")
    print("  original prompt          ", passes("original_prompt"))
    print("  incomplete, no question  ", passes("incomplete_direct"))
    print("  incomplete + question    ", passes("condition3_effective"))
    print("Truncated responses count as not passing. Only 14 tasks, one attempt "
          "each: report as descriptive, not statistically conclusive.")

    save_json(out / "summary.json", {"rows": rows, "source": args.source,
                                     "raw": {f"{k[0]}|{k[1]}": v
                                             for k, v in results.items()}})
    print("\nSaved in:", out)


if __name__ == "__main__":
    main()
