"""Final experiment, step 4: test the generated code and build the result tables.

Runs the code of conditions 2, 3 and 4 in the Docker sandbox (no network, 10 s
limit, same as always) and puts the four conditions side by side on the same
tasks:

  1 complete prompt, no question          (the baseline run)
  2 incomplete prompt, no question
  3 incomplete prompt, question answered
  4 complete prompt, question answered ("No further relevant information...")

Where the gate asked no question, the prompt equals the one without a question,
so conditions 3 / 4 reuse the result of condition 2 / 1 for that task.

Needs Docker Desktop open. Writes
  results/final/analysis.md       the tables for the report
  results/final/per_task.csv      one row per task
  results/final/evaluation_<time>/summary.json   raw test outcomes

  .venv/bin/python3 v3_analyze.py
"""
import argparse
import csv
import math
from datetime import datetime, timezone

from v3_common import (FINAL, baseline_statuses, check_evaluator,
                       docker_image, evaluate, final_task_ids, load_json,
                       load_tasks, save_json, strip_fence)

GATE = FINAL / "gate"
STAGE2 = FINAL / "stage2"


def sign_test_p(only_a, only_b):
    """Exact two-sided sign test on the tasks where the two conditions differ."""
    n = only_a + only_b
    if n == 0:
        return 1.0
    k = min(only_a, only_b)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def evaluate_folder(image, folder, tasks):
    results = {}
    if not folder.exists():
        return results
    for file in sorted(folder.glob("task_*.json")):
        record = load_json(file)
        t = record["task_id"]
        if t not in tasks:
            continue
        if record["status"] == "CODE_READY":
            code = strip_fence(record["content"])
            result = (evaluate(image, code, tasks[t]["tests"]) if code
                      else {"status": "NO_ANSWER"})
            result.pop("stdout", None)
            result.pop("stderr", None)
        elif record["status"] == "OUTPUT_LIMIT":
            result = {"status": "OUTPUT_LIMIT_INCOMPLETE"}
        else:
            result = {"status": record["status"]}
        result.update(task_id=t,
                      generated_tokens=record.get("generated_tokens") or 0,
                      generation_seconds=record.get("elapsed_seconds") or 0)
        results[t] = result
        print(f"  {folder.name} task {t}: {result['status']}", flush=True)
    return results


def passed(status):
    return None if status is None else status == "PASS"


def compare(rows, a, b):
    """Counts for two conditions over the tasks that have both results."""
    both = only_a = only_b = neither = 0
    for row in rows:
        x, y = passed(row[a]), passed(row[b])
        if x is None or y is None:
            continue
        if x and y:
            both += 1
        elif x:
            only_a += 1
        elif y:
            only_b += 1
        else:
            neither += 1
    return both, only_a, only_b, neither


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="G1_open_check")
    args = parser.parse_args()
    src = args.source

    ids = final_task_ids()
    tasks = load_tasks()
    image = docker_image()
    check_evaluator(image)

    print("Testing generated code...")
    direct = evaluate_folder(image, STAGE2 / "direct_incomplete", tasks)
    clar = evaluate_folder(image, STAGE2 / f"clarified_{src}", tasks)
    clar_c = evaluate_folder(image, STAGE2 / f"clarified_complete_{src}", tasks)

    labels_file = GATE / "question_labels.json"
    labels = load_json(labels_file) if labels_file.exists() else {}
    base = baseline_statuses()

    def gate(variant, t):
        file = GATE / src / variant / f"task_{t}.json"
        return load_json(file) if file.exists() else None

    rows = []
    for t in ids:
        g_inc, g_com = gate("incomplete", t), gate("complete", t)
        asked_inc = bool(g_inc) and g_inc["status"] == "ASKED"
        asked_com = bool(g_com) and g_com["status"] == "ASKED"
        c1 = base.get(t)
        c2 = direct.get(t, {}).get("status")
        if asked_inc:
            c3 = clar.get(t, {}).get("status")
        else:
            c3 = c2 if g_inc else None
        if asked_com:
            c4 = clar_c.get(t, {}).get("status")
        else:
            c4 = c1 if g_com else None
        rows.append({
            "task": t, "removed": tasks[t]["removed_requirement"],
            "asked_incomplete": asked_inc,
            "question_incomplete": g_inc["question"] if asked_inc else "",
            "label": labels.get(f"{src}|{t}", "not labelled") if asked_inc else "",
            "asked_complete": asked_com,
            "question_complete": g_com["question"] if asked_com else "",
            "c1": c1, "c2": c2, "c3": c3, "c4": c4,
        })

    def count(key):
        values = [r[key] for r in rows if r[key] is not None]
        return sum(v == "PASS" for v in values), len(values)

    out = []
    w = out.append
    w("# Final results (generated by v3_analyze.py)\n")
    w(f"Gate wording: {src}. Model, temperature 0, seed 42, thinking on, "
      "one attempt per task and condition. Tests run in the Docker sandbox.\n")
    w("## 1. Passes per condition\n")
    w("| Condition | Passes | Tasks |\n| --- | --- | --- |")
    names = {"c1": "1 complete prompt, no question",
             "c2": "2 incomplete prompt, no question",
             "c3": "3 incomplete prompt, question answered",
             "c4": "4 complete prompt, question answered"}
    for key, label in names.items():
        p, n = count(key)
        w(f"| {label} | {p} | {n} |")
    w("")

    w("## 2. Same tasks side by side\n")
    w("Only-first / only-second count tasks that pass in just one of the two "
      "conditions. The p-value is an exact sign test on those tasks; with so "
      "few tasks and one attempt each, read it as descriptive.\n")
    w("| Comparison | both pass | only first | only second | neither | p |")
    w("| --- | --- | --- | --- | --- | --- |")
    pairs = [("1 vs 2: what the missing detail costs", "c1", "c2"),
             ("2 vs 3: does asking and answering help", "c2", "c3"),
             ("1 vs 3: does asking recover the loss", "c1", "c3"),
             ("1 vs 4: does asking hurt when nothing is missing", "c1", "c4")]
    for label, a, b in pairs:
        both, oa, ob, nei = compare(rows, a, b)
        w(f"| {label} | {both} | {oa} | {ob} | {nei} | "
          f"{sign_test_p(oa, ob):.3f} |")
    w("")

    asked_i = sum(r["asked_incomplete"] for r in rows)
    asked_c = sum(r["asked_complete"] for r in rows)
    relevant = [r for r in rows if r["label"] == "relevant"]
    other = [r for r in rows if r["asked_incomplete"] and r["label"] == "not_relevant"]
    w("## 3. Questions\n")
    w(f"- The check asked on {asked_i} of {len(rows)} incomplete prompts and on "
      f"{asked_c} of {len(rows)} complete prompts.")
    w(f"- On incomplete prompts {len(relevant)} questions targeted the removed "
      f"detail and {len(other)} did not (your labels).\n")
    w("| Question on incomplete prompt | tasks | pass without question | "
      "pass after the exchange |")
    w("| --- | --- | --- | --- |")
    for label, group in (("targets the removed detail", relevant),
                         ("asks about something else", other)):
        w(f"| {label} | {len(group)} | "
          f"{sum(r['c2'] == 'PASS' for r in group)} | "
          f"{sum(r['c3'] == 'PASS' for r in group)} |")
    w("")

    def names_of(cond):
        return sorted(r["task"] for r in rows if cond(r))
    w("## 4. Which tasks changed\n")
    w(f"- Asking helped (2 fail, 3 pass): {names_of(lambda r: r['c2'] is not None and r['c2'] != 'PASS' and r['c3'] == 'PASS')}")
    w(f"- Asking hurt on an incomplete prompt (2 pass, 3 fail): {names_of(lambda r: r['c2'] == 'PASS' and r['c3'] is not None and r['c3'] != 'PASS')}")
    w(f"- Asking hurt on a complete prompt (1 pass, 4 fail): {names_of(lambda r: r['c1'] == 'PASS' and r['c4'] is not None and r['c4'] != 'PASS')}")
    w(f"- Fail in every condition: {names_of(lambda r: all(r[k] not in (None, 'PASS') for k in ('c1', 'c2', 'c3', 'c4')))}\n")

    w("## 5. Task by task\n")
    w("| Task | Detail removed | Asked (incomplete) | Label | Asked (complete) | 1 | 2 | 3 | 4 |")
    w("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")

    def short(x):
        return "-" if x is None else ("pass" if x == "PASS" else "fail")
    for r in rows:
        w(f"| {r['task']} | {r['removed'][:60]} | "
          f"{'yes' if r['asked_incomplete'] else 'no'} | {r['label'] or '-'} | "
          f"{'yes' if r['asked_complete'] else 'no'} | {short(r['c1'])} | "
          f"{short(r['c2'])} | {short(r['c3'])} | {short(r['c4'])} |")
    w("")

    def total(results, task_filter):
        tok = sum(r["generated_tokens"] for t, r in results.items() if t in task_filter)
        sec = sum(r["generation_seconds"] for t, r in results.items() if t in task_filter)
        return tok, sec / 60
    w("## 6. Cost of asking (code generation only)\n")
    w("Compared on the same tasks. The check call itself is extra.\n")
    w("| Comparison | tasks | tokens | minutes |\n| --- | --- | --- | --- |")
    same3 = set(clar) & set(direct)
    for label, res, grp in (("2: incomplete, no question", direct, same3),
                            ("3: incomplete, question answered", clar, same3)):
        tok, minutes = total(res, grp)
        w(f"| {label} | {len(grp)} | {tok} | {minutes:.1f} |")
    for label, variant in (("check on incomplete prompts", "incomplete"),
                           ("check on complete prompts", "complete")):
        tok = sec = n = 0
        for t in ids:
            g = gate(variant, t)
            if g:
                tok += g.get("generated_tokens") or 0
                sec += g.get("elapsed_seconds") or 0
                n += 1
        w(f"| {label} | {n} | {tok} | {sec / 60:.1f} |")
    w("")

    text = "\n".join(out)
    FINAL.mkdir(parents=True, exist_ok=True)
    (FINAL / "analysis.md").write_text(text, encoding="utf-8")
    with open(FINAL / "per_task.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    save_json(FINAL / f"evaluation_{stamp}" / "summary.json",
              {"direct_incomplete": direct, f"clarified_{src}": clar,
               f"clarified_complete_{src}": clar_c, "rows": rows})
    print("\n" + text)
    print("Saved: results/final/analysis.md, per_task.csv")


if __name__ == "__main__":
    main()
