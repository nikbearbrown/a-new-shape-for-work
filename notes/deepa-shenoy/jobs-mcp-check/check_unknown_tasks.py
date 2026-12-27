"""Check the paper's unknown-AI-score tasks against the public Jobs MCP dataset. Python 3 stdlib.

For every rated task whose AI score is "unknown" in data/onet-profiles.json (no score by text, and none by
occupation and Task ID), look the task up in a pinned commit of nikbearbrown/jobs-mcp-dataset and record:

  - whether the Jobs MCP O*NET 31.0 sidecar has the same occupation, Task ID and statement (a missing record
    vs an identifier or join problem);
  - whether the pair is in the O*NET task list Anthropic published with its release, and with what wording;
  - whether Jobs MCP has an exact March 2025 Claude observation for the pair (a different release from the
    paper's overlay; reported only, never used to fill a score).

Nothing here changes a score. Unknown stays unknown.

Run from the repository root after scripts/build_profiles.py:

    python3 -I notes/deepa-shenoy/jobs-mcp-check/check_unknown_tasks.py /path/to/jobs-mcp-dataset
"""
import csv
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PINNED = "4412bfb4694273214ab051a91f009b411b48b33c"
norm = lambda t: re.sub(r"\s+", " ", (t or "").strip().lower())


def main(jm_root):
    jm = Path(jm_root)
    rev = subprocess.check_output(["git", "-C", str(jm), "rev-parse", "HEAD"], text=True).strip()
    if rev != PINNED:
        raise SystemExit(f"Jobs MCP checkout is at {rev}; check out {PINNED} first.")
    ev = jm / "dataset/evidence"
    prof = json.loads((ROOT / "data/onet-profiles.json").read_text(encoding="utf-8"))
    dates = {(r["O*NET-SOC Code"], r["Task ID"]): r["Date"]
             for r in csv.DictReader(open(ROOT / "source/onet-31.0/Task Statements.txt", encoding="utf-8",
                                          errors="replace"), delimiter="\t")}
    aei_tasks = {(r["O*NET-SOC Code"], r["Task ID"]): r["Task"]
                 for r in csv.DictReader(open(ROOT / "source/anthropic-economic-index/onet_task_statements.csv",
                                              encoding="utf-8-sig"))}
    obs = {(r["onet_soc_code"], str(r["onet_task_id"]))
           for r in map(json.loads, open(ev / "ai-exposure/anthropic-task-observations.jsonl", encoding="utf-8"))}
    side = {}
    for f in (ev / "onet-31.0/occupations").glob("*.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        side[d["O*NET-SOC_code"]] = {str(t["task_id"]): t["statement"] for t in d["tasks"]}

    rows, counts = [], Counter()
    for soc, o in sorted(prof.items()):
        for t in o["tasks"]:
            if t["ps"] != "unknown":
                continue
            tid = t["id"]
            s = side.get(soc)
            if s is None:
                join, problem = "no Jobs MCP task sidecar for occupation", "missing record"
            elif tid not in s:
                join, problem = "occupation present, Task ID absent", "missing record"
            elif norm(s[tid]) != norm(t["x"]):
                join, problem = "Task ID present, statement differs", "identifier or join problem"
            else:
                join, problem = "matched: same occupation, Task ID and statement", "none"
            a = aei_tasks.get((soc, tid))
            if a is None:
                reason = "Task ID not in the O*NET task list Anthropic published, so no score can join"
            elif norm(a) == norm(t["x"]):
                reason = "in Anthropic's task list with the same wording, but the release has no score for it"
            else:
                reason = "in Anthropic's task list with older wording, and that wording has no score either"
            counts[(problem, reason)] += 1
            rows.append((tid, soc, o["title"], dates.get((soc, tid), ""), "O*NET 31.0", f"jobs-mcp-dataset@{PINNED[:7]}",
                         join, problem, int((soc, tid) in obs), "unknown", reason))
    with open(HERE / "unknown-tasks-jobs-mcp.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(("task_id", "onet_soc", "occupation", "onet_task_date", "onet_release", "jobs_mcp_revision",
                    "join_result", "problem_type", "jobs_mcp_march_2025_claude_observation",
                    "ai_score_in_paper", "reason_unknown"))
        w.writerows(rows)
    print(f"{len(rows)} unknown tasks across {len({r[1] for r in rows})} occupations")
    for (p, r), n in counts.most_common():
        print(f"  {n:4d}  problem={p}; {r}")
    print("Jobs MCP March 2025 observations among them:", sum(r[8] for r in rows))
    print("dated 2023 or later in O*NET 31.0:", sum(1 for r in rows if r[3][-4:] >= "2023"))


if __name__ == "__main__":
    main(sys.argv[1])
