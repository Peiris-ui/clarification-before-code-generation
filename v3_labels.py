"""Final experiment, step 2: label the questions asked on the INCOMPLETE prompts.

For each question you see the detail that was removed from the task and the
model's question. Answer:
    y  the question targets the removed detail (a useful question)
    n  it asks about something else
    s  skip for now
Labels are saved in results/final/gate/question_labels.json (you can edit it by
hand). Re-running only shows questions that are not labelled yet.

Written rule for the report: a question is useful if answering it would let a
developer choose the removed behaviour, even if it is worded loosely or also
mentions other things. If it only asks about something the prompt already
states, or about another behaviour, it is not useful for this gap.

Questions asked on COMPLETE prompts need no label: nothing was removed, so the
reply is always "No further relevant information is available."
"""
from v3_common import FINAL, final_task_ids, load_json, load_tasks, save_json

OUT = FINAL / "gate"
LABELS = OUT / "question_labels.json"


def main():
    tasks = load_tasks()
    labels = load_json(LABELS) if LABELS.exists() else {}
    pending = []
    for task_id in final_task_ids():
        for file in sorted(OUT.glob(f"*/incomplete/task_{task_id}.json")):
            record = load_json(file)
            if record["status"] != "ASKED":
                continue
            key = f"{record['condition']}|{task_id}"
            if key not in labels:
                pending.append((key, record))
    if not pending:
        print("Nothing to label.")
        return
    print(f"{len(pending)} question(s) to label. Answer y / n / s.\n")
    for key, record in pending:
        task = tasks[record["task_id"]]
        print("=" * 72)
        print(f"Task {record['task_id']}")
        print(f"REMOVED DETAIL : {task['removed_requirement']}")
        print(f"MODEL QUESTION : {record['question']}")
        while True:
            try:
                reply = input("Does the question target the removed detail? [y/n/s] ")
            except EOFError:
                save_json(LABELS, labels)
                print("\nInput ended; labels so far are saved.")
                return
            reply = reply.strip().lower()
            if reply in ("y", "n", "s"):
                break
        if reply != "s":
            labels[key] = "relevant" if reply == "y" else "not_relevant"
            save_json(LABELS, labels)
    print("\nAll done. Next: v3_stage2.py (three runs, see README).")


if __name__ == "__main__":
    main()
