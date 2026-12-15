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
parser.add_argument("--limit", type=int, default=2)
args = parser.parse_args()

project = Path(__file__).resolve().parent
tasks = [
    json.loads(
        (project / "data/pilot_tasks/task_3.json").read_text(
            encoding="utf-8"
        )
    )
]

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
output = project / "results" / f"evaluation_pilot_task3_simulated_{stamp}"
output.mkdir(parents=True)

settings = {
    "purpose": "Simulated-question workflow check; not an experimental result",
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
    source = project / "results/pilot_task3_simulated_question/resumed"
    run_info = json.loads(
        (source / "run_info.json").read_text(encoding="utf-8")
    )
    if run_info.get("status") != "CODE_READY":
        raise SystemExit("Pilot response is not ready for code testing.")

    response = json.loads(
        (source / "response.json").read_text(encoding="utf-8")
    )
    payload = json.loads(response["message"]["content"])
    if payload.get("type") != "code":
        raise SystemExit("The saved response does not contain a code answer.")

    answer = payload["content"]
    saved_code = (source / "generated_code.py").read_text(encoding="utf-8")
    if answer != saved_code:
        raise SystemExit("Saved code differs from the original model response.")

    finish = response.get("done_reason")

    # Remove only a Markdown fence enclosing the entire answer.
    code = answer.strip()
    fenced = re.fullmatch(
        r"```(?:python|py)?[ \t]*\n(.*?)\n```",
        code, flags=re.DOTALL | re.IGNORECASE
    )
    if fenced:
        code = fenced.group(1)

    destination = output / f"task_{task_id}"
    destination.mkdir()
    (destination / "extracted_code.py").write_text(code)
    (destination / "benchmark_tests.py").write_text(task["tests"])

    if not code:
        result = {"status": "NO_ANSWER"}
    elif finish == "length":
        result = {"status": "OUTPUT_LIMIT_INCOMPLETE"}
    else:
        result = evaluate(code, task["tests"])

    result.update(task_id=task_id, finish_reason=finish)
    (destination / "test_result.json").write_text(
        json.dumps(result, indent=2)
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
