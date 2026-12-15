"""v2 step 1: does the model ask a question when it is given a clear chance to?

For each of the 14 reviewed tasks this sends BOTH the incomplete prompt and the
complete (original) prompt through several "clarification gate" wordings, with
thinking switched off. Complete prompts are the control: a good gate should stay
quiet there.

Conditions (all temperature 0, seed 42, same model digest as the baseline):
  G0_original_nothink  the exact batch_v1 instruction, thinking OFF
                       (isolates the effect of thinking from the wording)
  G1_open_check        separate decision step: is any behaviour left open?
  G2_checklist         like G1 but lists typical gaps (order, ties, empty input,
                       failure value, indexing...). Assisted condition: the list
                       overlaps with how the gaps were created, so report it as
                       "checklist-guided", not as natural behaviour.
  G3_forced            always writes one question (measures question quality only)

Nothing is overwritten; finished calls are skipped, so you can stop and resume.

    python run_gate_v2.py                  # all conditions, all 14 tasks
    python run_gate_v2.py --limit 2        # quick smoke test on two tasks
    python run_gate_v2.py --conditions G1_open_check G2_checklist
"""
import argparse
from collections import Counter, defaultdict

from v2_common import (PROJECT, TASK_IDS, baseline_config, chat_once, connect,
                       load_json, load_tasks, parse_json_object, save_json)

OUT = PROJECT / "results/gate_v2"

G0_SYSTEM = (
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

G1_SYSTEM = (
    "You review a Python function specification before any code is written. "
    "Two competent developers will implement it independently, using only the "
    "text they are given. Decide whether the specification leaves some "
    "behaviour open, so that for some input the two developers could "
    "reasonably return different outputs and neither the description nor the "
    "examples settle which one is right. "
    "If yes, set needs_clarification to true and write ONE short question "
    "about the most important open behaviour. "
    "If the text already settles every such point, set needs_clarification to "
    "false and leave question empty. "
    "Do not ask about style, performance or anything the text already settles. "
    "Answer with JSON only."
)

G2_SYSTEM = (
    "You review a Python function specification before any code is written. "
    "Two competent developers will implement it independently, using only the "
    "text they are given. Check these areas: the order of returned items; "
    "tie-breaking when several answers are valid; empty, invalid or "
    "out-of-range input; the exact value or text returned on failure; "
    "whether indexing starts at 0 or 1; whether ranges are inclusive; "
    "duplicates or overlapping elements; formatting of the output. "
    "If, for some input, the two developers could reasonably return different "
    "outputs and neither the description nor the examples settle it, set "
    "needs_clarification to true and write ONE short question about the most "
    "important open behaviour. "
    "If the text already settles every such point, set needs_clarification to "
    "false and leave question empty. "
    "Do not ask about style, performance or anything the text already settles. "
    "Answer with JSON only."
)

G3_SYSTEM = (
    "You are about to implement the Python function described by the user. "
    "Before writing any code, write the single most useful clarification "
    "question you could ask about the specification. "
    "Answer with JSON only."
)

GATE_SCHEMA = {
    "type": "object",
    "properties": {
        "open_behaviour": {"type": "string"},
        "needs_clarification": {"type": "boolean"},
        "question": {"type": "string"},
    },
    "required": ["open_behaviour", "needs_clarification", "question"],
}
FORCED_SCHEMA = {
    "type": "object",
    "properties": {"question": {"type": "string"}},
    "required": ["question"],
}

OPTS = {"temperature": 0, "seed": 42, "num_ctx": 32768}

CONDITIONS = {
    "G0_original_nothink": {
        "system": G0_SYSTEM, "schema": None, "think": False,
        "options": {**OPTS, "num_predict": 2048}, "wrap_user": False,
    },
    "G1_open_check": {
        "system": G1_SYSTEM, "schema": GATE_SCHEMA, "think": False,
        "options": {**OPTS, "num_predict": 600}, "wrap_user": True,
    },
    "G2_checklist": {
        "system": G2_SYSTEM, "schema": GATE_SCHEMA, "think": False,
        "options": {**OPTS, "num_predict": 600}, "wrap_user": True,
    },
    "G3_forced": {
        "system": G3_SYSTEM, "schema": FORCED_SCHEMA, "think": False,
        "options": {**OPTS, "num_predict": 400}, "wrap_user": True,
    },
}


def interpret(condition, record):
    """Turn a raw response into (status, question)."""
    if record["done_reason"] == "length":
        return "OUTPUT_LIMIT", ""
    if not record["content"].strip():
        return "NO_ANSWER", ""
    payload = parse_json_object(record["content"])
    if payload is None:
        return "FORMAT_ERROR", ""

    if condition == "G0_original_nothink":
        kind, content = payload.get("type"), payload.get("content")
        if kind == "question" and isinstance(content, str) and content.strip():
            return "ASKED", content.strip()
        if kind == "code" and isinstance(content, str) and content.strip():
            return "NO_QUESTION", ""
        return "FORMAT_ERROR", ""

    question = payload.get("question")
    question = question.strip() if isinstance(question, str) else ""
    if condition == "G3_forced":
        return ("ASKED", question) if question else ("FORMAT_ERROR", "")

    flag = payload.get("needs_clarification")
    if flag is True:
        return ("ASKED", question) if question else ("FORMAT_ERROR", "")
    if flag is False:
        return "NO_QUESTION", ""
    return "FORMAT_ERROR", ""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=len(TASK_IDS))
    parser.add_argument("--conditions", nargs="+", default=list(CONDITIONS),
                        choices=list(CONDITIONS))
    parser.add_argument("--no-schema", action="store_true",
                        help="fallback if Ollama rejects the JSON schema: ask "
                             "for JSON in the prompt only")
    args = parser.parse_args()
    ids = TASK_IDS[:args.limit]

    config = baseline_config()
    tasks = load_tasks()

    manifest = {
        "purpose": "v2 clarification gate, thinking off",
        "model": config["model"],
        "model_digest": config["model_digest"],
        "task_ids": TASK_IDS,
        "conditions": CONDITIONS,
    }
    manifest_file = OUT / "manifest.json"
    if manifest_file.exists():
        if load_json(manifest_file) != manifest:
            raise SystemExit(
                "Prompts or settings changed since the first run. "
                "Move results/gate_v2 aside to start a fresh run."
            )
    else:
        save_json(manifest_file, manifest)

    client = connect(config)

    jobs = [(c, v, t) for c in args.conditions
            for v in ("incomplete", "complete") for t in ids]
    counts = defaultdict(Counter)
    for number, (condition, variant, task_id) in enumerate(jobs, start=1):
        spec = CONDITIONS[condition]
        file = OUT / condition / variant / f"task_{task_id}.json"
        if file.exists():
            status = load_json(file)["status"]
            print(f"[{number}/{len(jobs)}] {condition} {variant} task {task_id}: "
                  f"already saved ({status})", flush=True)
            counts[(condition, variant)][status] += 1
            continue

        prompt = tasks[task_id]["incomplete_prompt" if variant == "incomplete"
                                else "original_prompt"]
        user = ("Function specification:\n\n" + prompt) if spec["wrap_user"] else prompt
        messages = [{"role": "system", "content": spec["system"]},
                    {"role": "user", "content": user}]
        try:
            schema = None if args.no_schema else spec["schema"]
            record = chat_once(client, config, messages, spec["options"],
                               spec["think"], schema)
        except Exception as error:  # keep earlier results, stop cleanly
            save_json(OUT / "error.json", {"condition": condition,
                                           "variant": variant,
                                           "task_id": task_id,
                                           "error": str(error)})
            raise SystemExit(f"Request failed; earlier results are saved: {error}")

        status, question = interpret(condition, record)
        record.update(condition=condition, variant=variant, task_id=task_id,
                      status=status, question=question,
                      schema_used=schema is not None)
        save_json(file, record)
        counts[(condition, variant)][status] += 1
        print(f"[{number}/{len(jobs)}] {condition} {variant} task {task_id}: "
              f"{status} ({record['elapsed_seconds']}s)", flush=True)
        if question:
            print(f"      Q: {question}", flush=True)

    print("\nASKED a question, by condition (this run + saved):")
    for (condition, variant), counter in counts.items():
        print(f"  {condition:<22} {variant:<10} "
              f"asked {counter['ASKED']:>2} / {sum(counter.values())}   "
              f"{dict(counter)}")
    print("\nNext: python review_questions_v2.py   then   python summarize_gate_v2.py")


if __name__ == "__main__":
    main()
