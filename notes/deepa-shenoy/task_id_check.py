"""For each O*NET 31.0 task with no Anthropic score, look up the same occupation and Task ID in the
O*NET task list Anthropic published, and report whether that older wording has an Anthropic score.
Run from the top of the repo. Writes only OUT.csv.
Usage: python3 -I notes/deepa-shenoy/task_id_check.py ONET31_TASK_STATEMENTS.csv AEI_ONET_TASK_STATEMENTS.csv OUT.csv"""
import csv, json, re, sys, difflib
from collections import Counter
norm = lambda s: re.sub(r"\s+", " ", s.strip().lower())
new = {(r["O*NET-SOC Code"], r["Task ID"]): r["Task"] for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"))}
old = {(r["O*NET-SOC Code"], r["Task ID"]): r["Task"] for r in csv.DictReader(open(sys.argv[2], encoding="utf-8-sig"))}
pen = {norm(r["task"]): float(r["penetration"]) for r in csv.DictReader(open("research-data/sources/anthropic-task-penetration.csv", encoding="utf-8"))}
d = json.load(open("page/data/onet.json"))
by_text = {}
for k, t in new.items():
    by_text.setdefault((k[0], norm(t)), k[1])

# 1. Do Task IDs keep their meaning across versions? Compare every task present in both files.
same_text = changed = 0; sims = []
for k in new.keys() & old.keys():
    if norm(new[k]) == norm(old[k]): same_text += 1
    else:
        changed += 1; sims.append(difflib.SequenceMatcher(None, norm(new[k]), norm(old[k])).ratio())
sims.sort()
print(f"Tasks with the same occupation + Task ID in both files: {same_text + changed}; identical text {same_text}, reworded {changed}")
if sims:
    print(f"  reworded pairs, text similarity: min {sims[0]:.2f}, median {sims[len(sims)//2]:.2f}, share >= 0.5: {sum(s>=.5 for s in sims)/len(sims):.0%}")
old_texts = {norm(v) for v in old.values()}
print(f"Anthropic-scored task texts found in Anthropic's O*NET list: {sum(t in old_texts for t in pen)} of {len(pen)}\n")

# 2. The 157 missing joins
rows, status = [], Counter()
for o in d["occupations"]:
    for t in o["tasks"]:
        if t[9] is not None: continue
        tid = by_text.get((o["soc"], norm(t[0])))
        old_text = old.get((o["soc"], tid))
        if tid is None: s = "no Task ID found in 31.0 file"
        elif old_text is None: s = "Task ID not in Anthropic's list (new task)"
        elif norm(old_text) == norm(t[0]): s = "same ID, same text, but no score"
        elif norm(old_text) in pen: s = "same ID, reworded, scored"
        else: s = "same ID, reworded, no score"
        status[s] += 1
        sim = difflib.SequenceMatcher(None, norm(t[0]), norm(old_text)).ratio() if old_text else ""
        rows.append({"onet_soc": o["soc"], "occupation": o["title"], "task_id": tid, "onet_31_task": t[0],
                     "anthropic_list_task_same_id": old_text or "", "text_similarity": f"{sim:.3f}" if sim != "" else "",
                     "anthropic_penetration": pen.get(norm(old_text)) if old_text else "", "status": s})
for s, n in status.most_common(): print(f"{n:4d}  {s}")
with open(sys.argv[3], "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
