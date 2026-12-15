"""Shared helpers for the v2 clarification experiments.

Nothing here changes the earlier baseline, pilot or batch_v1 results: every v2
script writes only into new folders under results/ (gate_v2, stage2_v2).
"""
import json
import re
import subprocess
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

PROJECT = Path(__file__).resolve().parent

# The 14 tasks that have a reviewed incomplete prompt (same list as batch_v1).
TASK_IDS = [8, 23, 29, 56, 58, 87, 108, 140, 151, 152, 207, 208, 223, 224]

# Used when a question does not address the missing detail (proposal rule).
NO_INFO_REPLY = "No further relevant information is available."


def save_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, indent=2, ensure_ascii=False),
                   encoding="utf-8")
    tmp.replace(path)


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def baseline_config():
    """Model name, digest and sampling options of the saved 16k baseline."""
    return load_json(PROJECT / "results/baseline_16384/config.json")


def load_tasks(ids=TASK_IDS):
    """Original prompt, incomplete prompt, answer sheet and tests per task."""
    selection = load_json(PROJECT / "data/baseline_tasks.json")
    lookup = {t["task_id"]: t for t in selection["tasks"]}
    tasks = {}
    for task_id in ids:
        variant = load_json(PROJECT / f"data/prompt_variants/task_{task_id}.json")
        base = lookup[task_id]
        if variant["task_id"] != task_id:
            raise SystemExit(f"Task id mismatch for {task_id}")
        if variant["original_prompt"] != base["prompt"]:
            raise SystemExit(f"Original prompt changed for task {task_id}")
        answers = [k for k in variant if k.startswith("clarification_answer")]
        if len(answers) != 1:
            raise SystemExit(f"Task {task_id}: expected exactly one answer-sheet field")
        tasks[task_id] = {
            "task_id": task_id,
            "original_prompt": base["prompt"],
            "incomplete_prompt": variant["incomplete_prompt"],
            "removed_requirement": variant["removed_requirement"],
            "answer": variant[answers[0]],
            "tests": base["tests"],
        }
    return tasks


def connect(config):
    """Connect to local Ollama and check the model matches the baseline."""
    from ollama import Client  # imported late so --help works without it

    client = Client(host="http://localhost:11434", timeout=1200)
    model = next(
        (m for m in client.list().models if m.model == config["model"]), None
    )
    if model is None:
        raise SystemExit(f"Model {config['model']} is not installed.")
    if model.digest != config["model_digest"]:
        raise SystemExit("The model version differs from the saved baseline.")
    return client


def chat_once(client, config, messages, options, think, schema=None):
    """One Ollama call. Returns a plain dict with everything worth saving."""
    request = {
        "model": config["model"],
        "messages": messages,
        "options": options,
        "think": think,
    }
    if schema is not None:
        request["format"] = schema
    started = datetime.now(timezone.utc).isoformat()
    timer = time.perf_counter()
    response = client.chat(**request)
    elapsed = time.perf_counter() - timer
    message = response.message
    return {
        "request": request,
        "started_utc": started,
        "elapsed_seconds": round(elapsed, 2),
        "content": message.content or "",
        "thinking": getattr(message, "thinking", None) or "",
        "done_reason": response.done_reason,
        "generated_tokens": response.eval_count,
        "prompt_tokens": response.prompt_eval_count,
    }


def parse_json_object(text):
    """Parse a JSON object; tolerate stray text around it. Returns dict/None."""
    try:
        value = json.loads(text)
        return value if isinstance(value, dict) else None
    except (ValueError, TypeError):
        pass
    match = re.search(r"\{.*\}", text or "", flags=re.DOTALL)
    if match:
        try:
            value = json.loads(match.group(0))
            return value if isinstance(value, dict) else None
        except ValueError:
            return None
    return None


def strip_fence(code):
    """Remove one enclosing Markdown fence (same rule as the old evaluator)."""
    code = (code or "").strip()
    fenced = re.fullmatch(
        r"```(?:python|py)?[ \t]*\n(.*?)\n```", code,
        flags=re.DOTALL | re.IGNORECASE,
    )
    return fenced.group(1) if fenced else code


# ---------------------------------------------------------------------------
# Docker evaluator: identical sandbox settings to test_clarification_batch.py
# ---------------------------------------------------------------------------
RUNNER = r"""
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


def docker_image():
    return subprocess.run(
        ["docker", "image", "inspect", "python:3.12.10-slim",
         "--format", "{{.Id}}"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()


def evaluate(image, code, tests):
    name = "neural-test-" + uuid.uuid4().hex
    marker = "RESULT_" + uuid.uuid4().hex + ":"
    command = [
        "docker", "run", "--rm", "-i", "--name", name,
        "--network", "none", "--read-only", "--user", "65534:65534",
        "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
        "--memory", "512m", "--memory-swap", "512m", "--cpus", "1",
        "--pids-limit", "64",
        image, "python", "-I", "-B", "-c", RUNNER,
    ]
    started = time.monotonic()
    try:
        process = subprocess.run(
            command,
            input=json.dumps({"code": code, "tests": tests, "marker": marker}),
            capture_output=True, text=True, timeout=30,
        )
        result = {"status": "EXECUTION_ERROR",
                  "detail": "No valid test result received; inspect logs."}
        for line in process.stdout.splitlines():
            if line.startswith(marker):
                result = json.loads(line[len(marker):])
        if process.returncode != 0:
            result = {"status": "EXECUTION_ERROR",
                      "detail": f"Container exit code: {process.returncode}"}
        result.update(stdout=process.stdout, stderr=process.stderr,
                      returncode=process.returncode)
    except subprocess.TimeoutExpired:
        result = {"status": "EXECUTION_ERROR",
                  "detail": "Outer 30-second limit reached; requires review."}
    finally:
        subprocess.run(["docker", "rm", "-f", name],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                       timeout=15)
    result["elapsed_seconds"] = round(time.monotonic() - started, 2)
    return result


def check_evaluator(image):
    """Same three sanity checks as the existing evaluation scripts."""
    checks = [
        ("correct answer", "def f(x): return x + 1", "assert f(1) == 2", "PASS"),
        ("incorrect answer", "def f(x): return x", "assert f(1) == 2",
         "ASSERTION_FAILURE"),
        ("endless loop", "while True: pass", "assert True", "TIMEOUT"),
    ]
    for label, code, tests, expected in checks:
        result = evaluate(image, code, tests)
        print(f"  evaluator check - {label}: {result['status']}", flush=True)
        if result["status"] != expected:
            raise SystemExit("Evaluator self-check failed:\n"
                             + json.dumps(result, indent=2))
