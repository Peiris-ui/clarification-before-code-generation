"""v2 step 3: summarise run_gate_v2.py (and your question labels).

Writes results/gate_v2/summary.md, summary.json and per_task.csv and prints the
tables. Reads only saved files; never calls the model.
"""
import csv
from collections import Counter

from v2_common import PROJECT, TASK_IDS, load_json, load_tasks, save_json

OUT = PROJECT / "results/gate_v2"
RESULTS = PROJECT / "results"
CONDITIONS = ["G0_original_nothink", "G1_open_check", "G2_checklist", "G3_forced"]


def load_records():
    records = {}
    for file in OUT.glob("*/*/task_*.json"):
        record = load_json(file)
        records[(record["condition"], record["variant"], record["task_id"])] = record
    return records


def earlier_results():
    """Original-prompt baseline and batch_v1 outcomes, if the folders exist."""
    def newest(pattern):
        folders = sorted(RESULTS.glob(pattern))
        return load_json(folders[-1] / "summary.json") if folders else None

    base = newest("evaluation_16384_*")
    batch = newest("evaluation_clarification_batch_v1_*")
    pick = lambda s: ({r["task_id"]: r["status"] for r in s["results"]} if s else {})
    return pick(base), pick(batch)


def mark(record, labels, condition, task_id):
    if record is None:
        return "·"                     # not run yet
    status = record["status"]
    if status == "ASKED":
        label = labels.get(f"{condition}|{task_id}")
        if record["variant"] == "complete":
            return "Q"
        return {"relevant": "Q✓", "not_relevant": "Q✗"}.get(label, "Q?")
    return {"NO_QUESTION": "-", "OUTPUT_LIMIT": "T", "NO_ANSWER": "T",
            "FORMAT_ERROR": "F"}[status]


def main():
    if not OUT.exists():
        raise SystemExit("No results/gate_v2 folder yet. Run run_gate_v2.py first.")
    records = load_records()
    labels = load_json(OUT / "question_labels.json") if (
        OUT / "question_labels.json").exists() else {}
    tasks = load_tasks()
    base, batch = earlier_results()

    summary = {"conditions": {}, "per_task": []}
    lines = []

    lines.append("# v2 clarification gate: summary\n")
    lines.append("Model qwen3.5:9b, temperature 0, seed 42, thinking OFF, "
                 "one attempt per task and condition.\n")
    lines.append("## Does the model ask?\n")
    lines.append("| Condition | Asked on INCOMPLETE | of which useful | "
                 "Asked on COMPLETE (control) | Truncated / format error |")
    lines.append("|---|---|---|---|---|")

    for cond in CONDITIONS:
        inc = [records.get((cond, "incomplete", t)) for t in TASK_IDS]
        com = [records.get((cond, "complete", t)) for t in TASK_IDS]
        done_inc = [r for r in inc if r]
        done_com = [r for r in com if r]
        if not done_inc and not done_com:
            continue
        asked_inc = [r for r in done_inc if r["status"] == "ASKED"]
        useful = sum(labels.get(f"{cond}|{r['task_id']}") == "relevant"
                     for r in asked_inc)
        unlabeled = sum(f"{cond}|{r['task_id']}" not in labels for r in asked_inc)
        asked_com = [r for r in done_com if r["status"] == "ASKED"]
        bad = Counter(r["status"] for r in done_inc + done_com
                      if r["status"] in ("OUTPUT_LIMIT", "NO_ANSWER", "FORMAT_ERROR"))
        forced = cond == "G3_forced"
        summary["conditions"][cond] = {
            "incomplete_runs": len(done_inc), "asked_incomplete": len(asked_inc),
            "useful_incomplete": useful, "unlabeled": unlabeled,
            "complete_runs": len(done_com), "asked_complete": len(asked_com),
            "truncated_or_format": dict(bad),
        }
        useful_text = f"{useful} / {len(asked_inc)}" + (
            f" ({unlabeled} unlabelled)" if unlabeled else "")
        complete_text = ("n/a (always asks)" if forced
                         else f"{len(asked_com)} / {len(done_com)}")
        lines.append(f"| {cond} | {len(asked_inc)} / {len(done_inc)} | {useful_text} | "
                     f"{complete_text} | {sum(bad.values())} |")

    lines.append("\nKey: useful = you labelled the question as targeting the removed "
                 "detail (review_questions_v2.py). G3 is forced to ask, so it only "
                 "shows question quality.\n")

    lines.append("## Task by task\n")
    lines.append("Cell = incomplete-prompt result / complete-prompt result. "
                 "Q✓ useful question, Q✗ question about something else, "
                 "Q? not labelled yet, Q question on a complete prompt, "
                 "- no question, T truncated, F format error, · not run.\n")
    header = ["Task", "Removed detail", "Original prompt (baseline)",
              "batch_v1 (thinking on, no question)"] + CONDITIONS
    lines.append("| " + " | ".join(header) + " |")
    lines.append("|" + "---|" * len(header))
    rows = []
    for t in TASK_IDS:
        cells = []
        for cond in CONDITIONS:
            i = mark(records.get((cond, "incomplete", t)), labels, cond, t)
            c = mark(records.get((cond, "complete", t)), labels, cond, t)
            cells.append(f"{i} / {c}")
        row = [str(t), tasks[t]["removed_requirement"][:60],
               base.get(t, "?"), batch.get(t, "?")] + cells
        rows.append(row)
        summary["per_task"].append(dict(zip(header, row)))
        lines.append("| " + " | ".join(row) + " |")

    questions = []
    lines.append("\n## Questions asked on the incomplete prompts\n")
    for t in TASK_IDS:
        for cond in CONDITIONS:
            r = records.get((cond, "incomplete", t))
            if r and r["status"] == "ASKED":
                label = labels.get(f"{cond}|{t}", "unlabelled")
                lines.append(f"- task {t} [{cond}, {label}]: {r['question']}")
                questions.append((t, cond, label, r["question"]))

    text = "\n".join(lines) + "\n"
    (OUT / "summary.md").write_text(text, encoding="utf-8")
    save_json(OUT / "summary.json", summary)
    with open(OUT / "per_task.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)
    print(text)
    print("Saved: results/gate_v2/summary.md, summary.json, per_task.csv")


if __name__ == "__main__":
    main()
