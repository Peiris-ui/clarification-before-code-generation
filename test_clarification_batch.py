import argparse
import json
import re
import subprocess
import time
import uuid
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--limit", type=int, default=14)
args = parser.parse_args()

project = Path(__file__).resolve().parent

batch = project / "results/clarification_batch_v1"
manifest = json.loads(
    (batch / "batch_manifest.json").read_text(encoding="utf-8")
)
ids = manifest["task_ids"]

if not 1 <= args.limit <= len(ids):
    raise SystemExit("--limit must be between 1 and 14.")

selection = json.loads(
    (project / "data/baseline_tasks.json").read_text(encoding="utf-8")
)
lookup = {task["task_id"]: task for task in selection["tasks"]}
tasks = [lookup[task_id] for task_id in ids[:args.limit]]

# Check the saved task identity and response records before testing.
for task in tasks:
    task_id = task["task_id"]
    snapshot = manifest["task_snapshots"][str(task_id)]
    if snapshot["original_prompt"] != task["prompt"]:
        raise SystemExit(f"Original prompt mismatch for task {task_id}.")
    folder = batch / f"task_{task_id}"
    for filename in ("run_info.json", "response.json"):
        if not (folder / filename).exists():
            raise SystemExit(f"Missing file: {folder / filename}")


image = subprocess.run(
    ["docker", "image", "inspect", "python:3.12.10-slim",
     "--format", "{{.Id}}"],
    capture_output=True, text=True, check=True
).stdout.strip()

runner = r"""
import json
import signal
import sys
import traceback

payload = json.load(sys.stdin)
marker = payload["marker"]

def expired(signum, frame):
    raise TimeoutError("Execution exceeded 10 seconds")

signal.signal(signal.SIGALRM, expired)
namespace = {"__name__": "__main__"}
phase = "generated_code"
status = "PASS"
detail = ""

try:
    signal.alarm(10)
    exec(compile(payload["code"], "generated_code.py", "exec"), namespace)
    phase = "benchmark_tests"
    exec(compile(payload["tests"], "benchmark_tests.py", "exec"), namespace)
except TimeoutError:
    status = "TIMEOUT"
    detail = traceback.format_exc()
except AssertionError:
    status = "ASSERTION_FAILURE"
    detail = traceback.format_exc()
except SyntaxError:
    status = "SYNTAX_ERROR"
    detail = traceback.format_exc()
except ImportError:
    status = "IMPORT_ERROR"
    detail = traceback.format_exc()
except BaseException:
    status = "RUNTIME_ERROR"
    detail = traceback.format_exc()
finally:
    signal.alarm(0)

print("\n" + marker + json.dumps({
    "status": status, "phase": phase, "detail": detail
}))
"""

def evaluate(code, tests):
    name = "neural-test-" + uuid.uuid4().hex
    marker = "RESULT_" + uuid.uuid4().hex + ":"
    command = [
        "docker", "run", "--rm", "-i", "--name", name,
        "--network", "none",
        "--read-only",
        "--user", "65534:65534",
        "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges",
        "--memory", "512m",
        "--memory-swap", "512m",
        "--cpus", "1",
        "--pids-limit", "64",
        image, "python", "-I", "-B", "-c", runner
    ]
    started = time.monotonic()
    try:
        process = subprocess.run(
            command,
            input=json.dumps({
                "code": code, "tests": tests, "marker": marker
            }),
            capture_output=True, text=True, timeout=30
        )
        result = {
            "status": "EXECUTION_ERROR",
            "detail": "No valid test result received; inspect logs."
        }
        for line in process.stdout.splitlines():
            if line.startswith(marker):
                result = json.loads(line[len(marker):])
        if process.returncode != 0:
            result = {
                "status": "EXECUTION_ERROR",
                "detail": f"Container exit code: {process.returncode}"
            }
        result.update(
            stdout=process.stdout,
            stderr=process.stderr,
            returncode=process.returncode
        )
    except subprocess.TimeoutExpired:
        result = {
            "status": "EXECUTION_ERROR",
            "detail": "Outer 30-second limit reached; requires review."
        }
    finally:
        subprocess.run(
            ["docker", "rm", "-f", name],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=15
        )
    result["elapsed_seconds"] = round(time.monotonic() - started, 2)
    return result

print("Checking the testing script...")
checks = [
    ("correct answer", "def f(x): return x + 1",
     "assert f(1) == 2", "PASS"),
    ("incorrect answer", "def f(x): return x",
     "assert f(1) == 2", "ASSERTION_FAILURE"),
    ("endless loop", "while True: pass",
     "assert True", "TIMEOUT"),
]
for label, code, tests, expected in checks:
    result = evaluate(code, tests)
    print(f"  {label}: {result['status']}", flush=True)
    if result["status"] != expected:
        raise SystemExit(
            "Testing-script check failed:\n" + json.dumps(result, indent=2)
        )

stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
output = project / "results" / f"evaluation_clarification_batch_v1_{stamp}"
output.mkdir(parents=True)

settings = {
    "image_id": image,
    "execution_timeout_seconds": 10,
    "memory_limit": "512m",
    "cpu_limit": 1,
    "task_ids": [t["task_id"] for t in tasks]
}
(output / "settings.json").write_text(json.dumps(settings, indent=2))
rows = []


for task in tasks:
    task_id = task["task_id"]
    source = batch / f"task_{task_id}"
    run_info = json.loads(
        (source / "run_info.json").read_text(encoding="utf-8")
    )
    response = json.loads(
        (source / "response.json").read_text(encoding="utf-8")
    )

    generation_status = run_info["status"]
    finish = response.get("done_reason")
    destination = output / f"task_{task_id}"
    destination.mkdir()

    (destination / "benchmark_tests.py").write_text(
        task["tests"], encoding="utf-8"
    )

    if finish == "length" or generation_status == "OUTPUT_LIMIT":
        result = {"status": "OUTPUT_LIMIT_INCOMPLETE"}

    elif generation_status == "CODE_READY":
        payload = json.loads(response["message"]["content"])
        if payload.get("type") != "code":
            raise SystemExit(f"Task {task_id}: expected a code response.")

        answer = payload["content"]
        saved_code = (source / "generated_code.py").read_text(
            encoding="utf-8"
        )
        if answer != saved_code:
            raise SystemExit(
                f"Task {task_id}: saved code differs from the response."
            )

        # Use the same enclosing-fence removal as the existing evaluator.
        code = answer.strip()
        fenced = re.fullmatch(
            r"```(?:python|py)?[ \t]*\n(.*?)\n```",
            code, flags=re.DOTALL | re.IGNORECASE
        )
        if fenced:
            code = fenced.group(1)

        (destination / "extracted_code.py").write_text(
            code, encoding="utf-8"
        )
        if not code:
            result = {"status": "NO_ANSWER"}
        else:
            result = evaluate(code, task["tests"])

    elif generation_status == "AWAITING_HUMAN_ANSWER":
        result = {"status": "AWAITING_HUMAN_ANSWER"}

    elif generation_status in ("NO_ANSWER", "RESPONSE_FORMAT_ERROR"):
        result = {"status": generation_status}

    else:
        raise SystemExit(
            f"Task {task_id}: unexpected status {generation_status}"
        )

    result.update(
        task_id=task_id,
        generation_status=generation_status,
        finish_reason=finish,
        source_folder=str(source),
    )
    (destination / "test_result.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    rows.append(result)
    print(f"Task {task_id}: {result['status']}", flush=True)

summary = {
    "evaluated_tasks": len(rows),
    "counts": dict(Counter(row["status"] for row in rows)),
    "results": rows
}
(output / "summary.json").write_text(json.dumps(summary, indent=2))

print("\nSUMMARY")
for status, count in summary["counts"].items():
    print(f"{status}: {count}")
print("\nSaved in:", output)
