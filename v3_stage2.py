"""Final experiment, step 3: write the CODE for conditions 2, 3 and 4.

Same code-only system prompt, thinking ON, temperature 0, seed 42 and 16,384
token limit as the 16k baseline (condition 1 = the baseline itself).

  --mode direct_incomplete   condition 2: incomplete prompt, no question allowed
  --mode clarified           condition 3: incomplete prompt; the model's gate
                             question is answered from your answer sheet when you
                             labelled it "relevant", otherwise with
                             "No further relevant information is available."
  --mode clarified_complete  condition 4: complete prompt; the gate question is
                             always answered "No further relevant information is
                             available." (nothing was removed)

Where the gate did not ask a question, the prompt is identical to the one without
a question, so that task is not run again; the analysis reuses the other result.

About 1.5-2 min per task. Finished tasks are skipped: Ctrl+C and resume any time.

  .venv/bin/python3 v3_stage2.py --mode direct_incomplete
  .venv/bin/python3 v3_stage2.py --mode clarified
  .venv/bin/python3 v3_stage2.py --mode clarified_complete
"""
import argparse

from v3_common import (FINAL, NO_INFO_REPLY, baseline_config, chat_once,
                       connect, final_task_ids, load_json, load_tasks, save_json)

GATE = FINAL / "gate"
OUT = FINAL / "stage2"

FOLLOW_UP = (
    "\n\nThe single clarification round is complete. Now implement the "
    "requested function. Return the complete function and any required "
    "imports. Return only Python code, without Markdown fences or "
    "explanations. Do not ask another question."
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", required=True,
                        choices=["direct_incomplete", "clarified",
                                 "clarified_complete"])
    parser.add_argument("--source", default="G1_open_check",
                        help="gate condition whose questions to answer")
    parser.add_argument("--limit", type=int, default=None)
    args = parser.parse_args()

    ids = final_task_ids()
    if args.limit:
        ids = ids[:args.limit]
    config = baseline_config()
    tasks = load_tasks()
    folder = OUT / (args.mode if args.mode == "direct_incomplete"
                    else f"{args.mode}_{args.source}")

    jobs = []   # (task, prompt, question, answer, answer_source)
    if args.mode == "direct_incomplete":
        jobs = [(t, tasks[t]["incomplete_prompt"], None, None, None) for t in ids]
    elif args.mode == "clarified":
        labels_file = GATE / "question_labels.json"
        labels = load_json(labels_file) if labels_file.exists() else {}
        for t in ids:
            file = GATE / args.source / "incomplete" / f"task_{t}.json"
            if not file.exists() or load_json(file)["status"] != "ASKED":
                continue
            label = labels.get(f"{args.source}|{t}")
            if label is None:
                print(f"Task {t}: question not labelled yet; skipped "
                      "(run v3_labels.py first).")
                continue
            answer, kind = ((tasks[t]["answer"], "answer_sheet")
                            if label == "relevant"
                            else (NO_INFO_REPLY, "no_info_reply"))
            jobs.append((t, tasks[t]["incomplete_prompt"],
                         load_json(file)["question"], answer, kind))
    else:
        for t in ids:
            file = GATE / args.source / "complete" / f"task_{t}.json"
            if not file.exists() or load_json(file)["status"] != "ASKED":
                continue
            jobs.append((t, tasks[t]["original_prompt"],
                         load_json(file)["question"], NO_INFO_REPLY,
                         "no_info_reply"))
    if not jobs:
        raise SystemExit("Nothing to run for this mode (run v3_gate.py first).")

    manifest = {"mode": args.mode, "source": args.source,
                "model_digest": config["model_digest"],
                "system_prompt": config["system_prompt"],
                "options": config["options"], "think": config["think"]}
    manifest_file = folder / "manifest.json"
    if manifest_file.exists():
        if load_json(manifest_file) != manifest:
            raise SystemExit("Settings changed since the first run of this folder.")
    else:
        save_json(manifest_file, manifest)

    client = connect(config)
    for number, (t, prompt, question, answer, kind) in enumerate(jobs, start=1):
        file = folder / f"task_{t}.json"
        if file.exists():
            print(f"[{number}/{len(jobs)}] task {t}: already saved "
                  f"({load_json(file)['status']})", flush=True)
            continue
        messages = [{"role": "system", "content": config["system_prompt"]},
                    {"role": "user", "content": prompt}]
        if question is not None:
            messages += [{"role": "assistant", "content": question},
                         {"role": "user", "content": answer + FOLLOW_UP}]
        print(f"[{number}/{len(jobs)}] task {t}: generating...", flush=True)
        try:
            record = chat_once(client, config, messages, config["options"],
                               config["think"])
        except Exception as error:
            save_json(folder / f"error_task_{t}.json", {"error": str(error)})
            raise SystemExit(f"Request failed; earlier results are saved: {error}")
        if record["done_reason"] == "length":
            status = "OUTPUT_LIMIT"
        elif not record["content"].strip():
            status = "NO_ANSWER"
        else:
            status = "CODE_READY"
        record.update(task_id=t, mode=args.mode, status=status,
                      question=question, answer_given=answer,
                      answer_source=kind)
        save_json(file, record)
        print(f"      {status} ({record['elapsed_seconds']}s, "
              f"{record['generated_tokens']} tokens)", flush=True)

    print("\nNext: the other modes, then .venv/bin/python3 v3_analyze.py")


if __name__ == "__main__":
    main()
