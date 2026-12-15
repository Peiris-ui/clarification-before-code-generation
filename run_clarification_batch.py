
import argparse
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--limit", type=int, default=14)
args = parser.parse_args()

ids = [
    8, 23, 29, 56, 58, 87, 108,
    140, 151, 152, 207, 208, 223, 224
]
if not 1 <= args.limit <= len(ids):
    raise SystemExit("--limit must be between 1 and 14.")

project = Path(__file__).resolve().parent
root = project / "results/clarification_batch_v1"
template = (project / "run_pilot_task5.py").read_text(encoding="utf-8")
baseline = json.loads(
    (project / "results/baseline_16384/config.json").read_text(
        encoding="utf-8"
    )
)

# Check all files before starting any model calls.
tasks = {}
originals = {
    t["task_id"]: t["prompt"]
    for t in json.loads(
        (project / "data/baseline_tasks.json").read_text(
            encoding="utf-8"
        )
    )["tasks"]
}

for task_id in ids:
    task = json.loads(
        (project / f"data/prompt_variants/task_{task_id}.json")
        .read_text(encoding="utf-8")
    )
    if task["task_id"] != task_id:
        raise SystemExit(f"Task ID mismatch: {task_id}")
    if task["original_prompt"] != originals[task_id]:
        raise SystemExit(f"Original prompt changed: task {task_id}")
    if task["incomplete_prompt"] == task["original_prompt"]:
        raise SystemExit(f"No prompt edit found: task {task_id}")
    compile(task["incomplete_prompt"], f"task_{task_id}", "exec")
    tasks[str(task_id)] = task

# Adapt only task identifiers, file locations and descriptive labels.
scripts = {}
for task_id in ids:
    replacements = {
        'Path("data/pilot_tasks/task_5.json")':
            f'Path("data/prompt_variants/task_{task_id}.json")',
        'Path("results/pilot_task5_clarification")':
            f'Path("results/clarification_batch_v1/task_{task_id}")',
        '"task_id": 5': f'"task_id": {task_id}',
        '"purpose": "Pilot only"':
            '"purpose": "Incomplete prompts with optional clarification; first batch"',
        'Asking Qwen about pilot task 5.':
            f'Asking Qwen about incomplete task {task_id}.',
    }
    adapted = template
    for old, new in replacements.items():
        if old not in adapted:
            raise SystemExit(
                f"Pilot script differs from expected version. Missing: {old}"
            )
        adapted = adapted.replace(old, new)
    compile(adapted, f"batch_task_{task_id}", "exec")
    scripts[task_id] = adapted

# Preserve the exact inputs and source script used by this batch.
manifest = {
    "task_ids": ids,
    "baseline_config": baseline,
    "pilot_script_source": template,
    "task_snapshots": tasks,
    "condition": "incomplete_prompt_optional_clarification",
    "repetition": 1,
}
manifest_path = root / "batch_manifest.json"

if manifest_path.exists():
    previous = json.loads(manifest_path.read_text(encoding="utf-8"))
    if previous != manifest:
        raise SystemExit(
            "Inputs, settings or pilot script changed. "
            "Stop and inspect before resuming this batch."
        )
else:
    if root.exists() and any(root.iterdir()):
        raise SystemExit("Batch folder exists without a manifest; inspect it.")
    root.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

for position, task_id in enumerate(ids[:args.limit], start=1):
    folder = root / f"task_{task_id}"
    record = folder / "run_info.json"

    if record.exists():
        result = json.loads(record.read_text(encoding="utf-8"))
        print(
            f"[{position}/{args.limit}] Task {task_id}: "
            f"already saved ({result['status']})",
            flush=True,
        )
        continue

    if folder.exists():
        print(
            f"Task {task_id} has an unfinished folder. "
            "Stopped for inspection; no files overwritten.",
            flush=True,
        )
        break

    print(
        f"\n[{position}/{args.limit}] Starting task {task_id}",
        flush=True,
    )
    process = subprocess.run(
        [sys.executable, "-c", scripts[task_id]],
        cwd=project,
    )
    if process.returncode != 0:
        print("Stopped after a script error. Earlier results are saved.")
        break

# Summarise completed initial responses, without running any code.
rows = []
for task_id in ids:
    record = root / f"task_{task_id}/run_info.json"
    if record.exists():
        rows.append(json.loads(record.read_text(encoding="utf-8")))

summary = {
    "selected_tasks": len(ids),
    "recorded_initial_responses": len(rows),
    "counts": dict(Counter(row["status"] for row in rows)),
    "results": rows,
}
(root / "initial_response_summary.json").write_text(
    json.dumps(summary, indent=2, ensure_ascii=False),
    encoding="utf-8",
)

print("\nINITIAL RESPONSE SUMMARY")
print("Recorded:", len(rows), "of", len(ids))
for status, count in summary["counts"].items():
    print(f"{status}: {count}")
print("\nSaved in:", root)
print("No generated code was executed.")
