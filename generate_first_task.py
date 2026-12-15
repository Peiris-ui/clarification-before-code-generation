import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from datasets import load_dataset
from ollama import Client

# Create a new folder for each run to preserve earlier results.
run_name = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
output = Path("results") / f"setup_task_0_{run_name}"
output.mkdir(parents=True)

tasks = load_dataset("Devy1/mceval-hard", split="python")
task = tasks[0]

messages = [
    {
        "role": "system",
        "content": (
            "Implement the requested Python function. "
            "Return the complete function and any required imports. "
            "Return only Python code, without Markdown fences or explanations."
        ),
    },
    {"role": "user", "content": task["prompt"]},
]

options = {
    "temperature": 0,
    "seed": 42,
    "num_ctx": 8192,
    "num_predict": 4096,
}

# Save the task and exact request. Tests are not sent to the model.
(output / "task.json").write_text(
    json.dumps(task, indent=2), encoding="utf-8"
)
request = {
    "model": "qwen3.5:9b",
    "messages": messages,
    "options": options,
    "think": True,
}
(output / "request.json").write_text(
    json.dumps(request, indent=2), encoding="utf-8"
)

client = Client(host="http://localhost:11434", timeout=600)

print("Asking Qwen to solve task 0. Please wait...", flush=True)
start = time.perf_counter()
response = client.chat(**request)
elapsed = time.perf_counter() - start

(output / "response.json").write_text(
    response.model_dump_json(indent=2), encoding="utf-8"
)
(output / "answer.txt").write_text(
    response.message.content or "", encoding="utf-8"
)
(output / "run_info.json").write_text(
    json.dumps(
        {"python": sys.version, "elapsed_seconds": elapsed},
        indent=2,
    ),
    encoding="utf-8",
)

print("\nMODEL ANSWER:\n")
print(response.message.content)
print("\nFinish reason:", response.done_reason)
print(f"Elapsed time: {elapsed:.1f} seconds")
print("Saved in:", output)
