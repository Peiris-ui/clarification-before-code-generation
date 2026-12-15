import json
import time
from datetime import datetime, timezone
from pathlib import Path

from ollama import Client

task = json.loads(
    Path("data/pilot_tasks/task_5.json").read_text(encoding="utf-8")
)
baseline = json.loads(
    Path("results/baseline_16384/config.json").read_text(encoding="utf-8")
)

root = Path("results/pilot_task5_original_clarification")
if root.exists():
    raise SystemExit(
        "This pilot folder already exists. Stop and inspect it before rerunning."
    )

client = Client(host="http://localhost:11434", timeout=1200)
model_name = baseline["model"]
model = next(
    (item for item in client.list().models if item.model == model_name),
    None,
)
if model is None:
    raise SystemExit("The required model is not installed.")
if model.digest != baseline["model_digest"]:
    raise SystemExit("The model version differs from the saved baseline.")

system_prompt = (
    "Implement the requested Python function. "
    "If an important requirement is unclear and clarification is needed "
    "to produce the intended solution, ask one concise clarification question. "
    "Otherwise, provide the complete Python function and required imports. "
    "You may ask at most one clarification question. "
    "Return exactly one JSON object with two fields: "
    "\"type\", which must be \"question\" or \"code\", and "
    "\"content\", containing your question or Python code as a string. "
    "Do not include Markdown fences or text outside the JSON object."
)

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": task["original_prompt"]},
]
request = {
    "model": model_name,
    "messages": messages,
    "options": baseline["options"],
    "think": baseline["think"],
}

root.mkdir(parents=True)

def save_json(name, value):
    (root / name).write_text(
        json.dumps(value, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

save_json("request.json", request)
save_json("config.json", {
    "task_id": 5,
    "purpose": "Pilot only",
    "model": model_name,
    "model_digest": model.digest,
    "options": baseline["options"],
    "think": baseline["think"],
    "system_prompt": system_prompt,
})
save_json("task_snapshot.json", task)

print("Asking Qwen about pilot task 5 with the original prompt. Please wait...", flush=True)
started = datetime.now(timezone.utc).isoformat()
timer = time.perf_counter()

try:
    response = client.chat(**request)
except Exception as error:
    save_json("error.json", {
        "started_utc": started,
        "error": str(error),
    })
    raise SystemExit(f"Request failed; details saved: {error}")

elapsed = time.perf_counter() - timer
(root / "response.json").write_text(
    response.model_dump_json(indent=2), encoding="utf-8"
)
raw = response.message.content or ""
(root / "answer.txt").write_text(raw, encoding="utf-8")

result = {
    "task_id": 5,
    "started_utc": started,
    "elapsed_seconds": elapsed,
    "finish_reason": response.done_reason,
    "generated_tokens": response.eval_count,
}

if response.done_reason == "length":
    result["status"] = "OUTPUT_LIMIT"
elif not raw.strip():
    result["status"] = "NO_ANSWER"
else:
    try:
        payload = json.loads(raw)
        if not isinstance(payload, dict):
            raise ValueError("Expected a JSON object.")
        if payload.get("type") not in ("question", "code"):
            raise ValueError("Type must be question or code.")
        if not isinstance(payload.get("content"), str):
            raise ValueError("Content must be a string.")
        if not payload["content"].strip():
            raise ValueError("Content is empty.")

        if payload["type"] == "question":
            result["status"] = "AWAITING_HUMAN_ANSWER"
            save_json("clarification.json", {
                "task_id": 5,
                "question": payload["content"],
                "answer": "",
                "status": "awaiting_human_answer",
            })
            print("\nQWEN'S QUESTION:\n")
            print(payload["content"])
        else:
            result["status"] = "CODE_READY"
            (root / "generated_code.py").write_text(
                payload["content"], encoding="utf-8"
            )
            print("\nQwen returned code without asking a question.")
    except (ValueError, TypeError) as error:
        result["status"] = "RESPONSE_FORMAT_ERROR"
        result["format_error"] = str(error)
        print("\nThe response format needs inspection. Raw response saved.")

save_json("run_info.json", result)
print("\nStatus:", result["status"])
print("Finish reason:", response.done_reason)
print(f"Elapsed time: {elapsed:.1f} seconds")
print("Saved in:", root)
print("No generated code was executed.")
