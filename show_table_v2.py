import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = sys.argv[1] if len(sys.argv) > 1 else "G1_open_check"
GATE = HERE / "results" / "gate_v2"
STAGE2 = HERE / "results" / "stage2_v2"


def load(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def short(text, n=70):
    text = " ".join(str(text).split())
    return text if len(text) <= n else text[: n - 3] + "..."


folders = sorted(STAGE2.glob("evaluation_*"))
if not folders:
    sys.exit("No results/stage2_v2/evaluation_* folder found. Run evaluate_stage2_v2.py first.")
rows = load(folders[-1] / "summary.json")["rows"]
print("Using:", folders[-1].name, "| gate condition:", SOURCE)

labels_file = GATE / "question_labels.json"
labels = load(labels_file) if labels_file.exists() else {}


def gate_record(variant, task_id):
    file = GATE / SOURCE / variant / f"task_{task_id}.json"
    return load(file) if file.exists() else {}


def mark(status):
    return "PASS" if status == "PASS" else ("-" if status is None else "fail")


print()
print(f"{'task':>4} | {'complete':<8} | {'incompl.':<8} | {'asked?':<6} | "
      f"{'label':<12} | {'after answer':<12} | complete prompt asked?")
print("-" * 100)
table = []
for r in rows:
    t = r["task_id"]
    inc = gate_record("incomplete", t)
    com = gate_record("complete", t)
    asked = inc.get("status") == "ASKED"
    label = labels.get(f"{SOURCE}|{t}", "n/a" if not asked else "NOT LABELLED")
    after = r["incomplete_plus_answered_question"]
    if after is None:
        after = r["condition3_effective"]
    table.append((t, r, inc, com, asked, label, after))
    print(f"{t:>4} | {mark(r['original_prompt']):<8} | "
          f"{mark(r['incomplete_direct']):<8} | {str(asked):<6} | "
          f"{label:<12} | {mark(after):<12} | "
          f"{'yes' if com.get('status') == 'ASKED' else 'no'}")

print("\nQuestions Qwen asked on the INCOMPLETE prompts, and what happened:")
for t, r, inc, com, asked, label, after in table:
    if asked:
        print(f"\n  task {t}  [{label}]  direct: {mark(r['incomplete_direct'])}"
              f"  ->  after answer: {mark(after)}")
        print(f"    Q: {short(inc.get('question', ''), 160)}")

print("\nStill FAILED after Qwen asked and got an answer:")
for t, r, inc, com, asked, label, after in table:
    if asked and after != "PASS":
        print(f"  task {t}: label={label}, result={after}, "
              f"complete prompt={mark(r['original_prompt'])}")

print("\nQuestions Qwen asked on the COMPLETE prompts (nothing was missing):")
for t, r, inc, com, asked, label, after in table:
    if com.get("status") == "ASKED":
        print(f"  task {t} (complete prompt, direct: "
              f"{mark(r['original_prompt'])}): {short(com.get('question', ''), 130)}")


def count(group):
    return sum(1 for item in group if item == "PASS"), len(group)


print("\nSummary by kind of question (incomplete prompts):")
for name in ("relevant", "not_relevant"):
    chosen = [x for x in table if x[5] == name]
    d = count([mark(x[1]["incomplete_direct"]) for x in chosen])
    a = count([mark(x[6]) for x in chosen])
    print(f"  {name:<13} {len(chosen)} tasks: direct {d[0]}/{d[1]} pass, "
          f"after answer {a[0]}/{a[1]} pass")
