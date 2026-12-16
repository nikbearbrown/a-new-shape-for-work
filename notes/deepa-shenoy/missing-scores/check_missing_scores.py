"""Check that missing AI scores are kept apart from real zeros.

    bash scripts/fetch_sources.sh && python3 -I scripts/build_profiles.py
    python3 -I notes/deepa-shenoy/missing-scores/check_missing_scores.py

Recomputes, straight from the source files, how every rated task gets its score and checks data/onet-profiles.json:
  1. every task is "text" (its O*NET 31.0 text has a score), "id" (no text match, but the same occupation and Task ID in
     Anthropic's task list has a scored wording) or "unknown"; the counts are 18,263 / 28 / 129;
  2. all 28 "id" tasks score 0, so they are verified zeros;
  3. the headline coverage is unchanged from the published page data (page/data/onet.json) in every occupation;
  4. each occupation's unknown share equals the weight of its unknown tasks over its total weight;
  5. the sensitivity coverage uses only predecessors a reviewer marked yes; with none marked it equals the headline.
Prints OK, else the failures, and exits 1.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
k = lambda t: re.sub(r"\s+", " ", t.strip().lower())
fail = []

pen = {k(r["task"]): float(r["penetration"]) for r in csv.DictReader(
    open(ROOT / "source/anthropic-economic-index/labor-market-impacts/task_penetration.csv", encoding="utf-8"))}
ids = {(r["O*NET-SOC Code"], r["Task ID"]): r["Task"] for r in csv.DictReader(
    open(ROOT / "source/anthropic-economic-index/onet_task_statements.csv", encoding="utf-8-sig"))}
rev = ROOT / "tags/predecessor-review.csv"
yes = {(r["onet_soc"], r["task_id"]) for r in csv.DictReader(open(rev, encoding="utf-8-sig"))
       if r["decision"].strip().lower() == "yes"} if rev.exists() else set()
prof = json.load(open(ROOT / "data/onet-profiles.json"))
page = {o["soc"]: o for o in json.load(open(ROOT / "page/data/onet.json"))["occupations"]}

counts = {"text": 0, "id": 0, "unknown": 0}
for soc, o in prof.items():
    unknown_ids = set()
    for t in o["tasks"]:
        s = pen.get(k(t["x"]))
        want = "text" if s is not None else ("id" if ids.get((soc, t["id"])) and k(ids[(soc, t["id"])]) in pen else "unknown")
        counts[want] += 1
        if want == "unknown":
            unknown_ids.add(t["id"])
        if t.get("ps") != want:
            fail.append(f"{soc} task {t['id']}: status {t.get('ps')}, expected {want}")
        if want == "id" and t["pen"] != 0.0:
            fail.append(f"{soc} task {t['id']}: matched by Task ID with score {t['pen']}, expected a verified zero")
        if want == "unknown" and t["pen"] is not None:
            fail.append(f"{soc} task {t['id']}: unknown task carries a score")
    for m, ph in o["covered"].items():
        if any(abs(a - b) > 1e-9 for a, b in zip(ph.values(), page[soc]["c"][m])):
            fail.append(f"{soc}: headline coverage ({m}) differs from the published page data")
    w = {t["id"]: t["mc"] * t["im"] * t["rt"] / 100 for t in o["tasks"]}
    u = sum(w[t["id"]] for t in o["tasks"] if t["id"] in unknown_ids) / sum(w.values())
    if abs(u - o.get("unknown_share", {}).get("ordinal", -1)) > 2e-3:   # task weights in the file are rounded
        fail.append(f"{soc}: unknown share missing or wrong, recomputed {u:.4f}")
    if not any((soc, t["id"]) in yes for t in o["tasks"]) and o.get("covered_sensitivity") != o["covered"]:
        fail.append(f"{soc}: sensitivity differs from headline with no reviewed predecessor")

if counts != {"text": 18263, "id": 28, "unknown": 129}:
    fail.append(f"status counts {counts}, expected text 18263, id 28, unknown 129")
print("\n".join(fail) if fail else f"OK  {counts}; headline unchanged in {len(prof)} occupations; reviewed predecessors used: {len(yes)}")
sys.exit(1 if fail else 0)
