import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from ollama import Client

parser = argparse.ArgumentParser()
parser.add_argument("--limit", type=int, default=50)
args = parser.parse_args()

selection = json.loads(
    Path("data/baseline_tasks.json").read_text(encoding="utf-8")
)
diagnostic_ids = {56, 57, 151, 155, 211}
tasks = [task for task in selection["tasks"] if task["task_id"] in diagnostic_ids]
if len(tasks) != 5:
    raise SystemExit("Expected exactly five diagnostic tasks.")

client = Client(host="http://localhost:11434", timeout=1200)
model_name = "qwen3.5:9b"

system_prompt = (
    "Implement the requested Python function. "
    "Return the complete function and any required imports. "
    "Return only Python code, without Markdown fences or explanations."
)
options = {
    "temperature": 0,
    "seed": 42,
    "num_ctx": 32768,
    "num_predict": 16384,
}

root = Path("results/diagnostic_remaining_16384")
root.mkdir(parents=True, exist_ok=True)

# Record the model version and settings used for this baseline.
model = next(
    item for item in client.list().models
    if item.model == model_name
)
config = {
    "model": model_name,
    "model_digest": model.digest,
    "system_prompt": system_prompt,
    "options": options,
    "think": True,
    "python": sys.version,
}
config_file = root / "config.json"

if config_file.exists():
    previous = json.loads(config_file.read_text(encoding="utf-8"))
    if previous != config:
        raise SystemExit(
            "Settings or model version changed. Stop and check before resuming."
        )
else:
    config_file.write_text(json.dumps(config, indent=2), encoding="utf-8")

for position, task in enumerate(tasks, start=1):
    task_id = task["task_id"]
    folder = root / f"task_{task_id}"
    folder.mkdir(exist_ok=True)

    # Never overwrite an already saved response.
    if (folder / "response.json").exists():
        print(f"[{position}/{len(tasks)}] Task {task_id}: already saved")
        continue

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": task["prompt"]},
    ]
    request = {
        "model": model_name,
        "messages": messages,
        "options": options,
        "think": True,
    }

    (folder / "task.json").write_text(
        json.dumps(task, indent=2), encoding="utf-8"
    )
    (folder / "request.json").write_text(
        json.dumps(request, indent=2), encoding="utf-8"
    )

    print(
        f"[{position}/{len(tasks)}] Generating task {task_id}...",
        flush=True,
    )
    started = datetime.now(timezone.utc).isoformat()
    start = time.perf_counter()

    try:
        response = client.chat(**request)
    except Exception as error:
        error_file = folder / f"error_{time.time_ns()}.json"
        error_file.write_text(
            json.dumps(
                {"started_utc": started, "error": str(error)},
                indent=2,
            ),
            encoding="utf-8",
        )
        print(f"Request failed: {error}")
        print("Stopped. Earlier answers are saved.")
        break

    elapsed = time.perf_counter() - start

    (folder / "answer.txt").write_text(
        response.message.content or "", encoding="utf-8"
    )
    (folder / "run_info.json").write_text(
        json.dumps(
            {"started_utc": started, "elapsed_seconds": elapsed},
            indent=2,
        ),
        encoding="utf-8",
    )

    # Write the completion record last.
    temporary = folder / "response.tmp"
    temporary.write_text(
        response.model_dump_json(indent=2), encoding="utf-8"
    )
    temporary.replace(folder / "response.json")

    print(
        f"Saved task {task_id}: {elapsed:.1f}s; "
        f"finish reason={response.done_reason}",
        flush=True,
    )

    if response.done_reason == "length" or not response.message.content:
        print("Response may be incomplete. Saved for review; continuing.")

print("\nFinished this run. Results are in results/diagnostic_remaining_16384/")
