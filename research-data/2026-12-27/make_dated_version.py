"""Build the 2026-12-27 dated research-data version. Python 3 stdlib.

Run from the repository root after the rebuild steps in docs/GATHERING-DATA.md
(build_profiles.py, build_postings_by_occupation.py, build_page_data.py):

    python3 -I research-data/2026-12-27/make_dated_version.py

Writes, next to this script:
  activity-profiles.csv        modeled activity shares, now with unknown_ai_share
  posting-emphasis.csv         job-ad phase shares after the clearance fix (#7)
  clearance-before-after.csv   job-ad shares before and after #7, per charted occupation
  flagged-ratings-check.csv    activity shares with and without tasks that carry a
                               suppression-flagged O*NET rating
  SHA256SUMS

The November 21 deposit in research-data/ is left unchanged. "Before" values for the
clearance table are read from page/data/by-occupation.json at git revision a37290d.
"""
import csv
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = ROOT / "page" / "data"
BASELINE_REV = "a37290d"
PHASES = ("understand", "plan", "produce", "check", "sustain", "coordinate")
MODELS = ("ordinal", "occurrence", "flat")


def save(name, fields, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(fields)
        writer.writerows(rows)


def r4(x):
    return None if x is None else round(x, 4)


def activity_profiles(onet):
    save("activity-profiles.csv",
         ("onet_soc", "occupation", "weighting_model", "phase", "activity_share",
          "ai_penetration_weighted_share", "unknown_ai_share", "task_count", "unmatched_task_penetration_count"),
         ((o["soc"], o["title"], m, ph, o["p"][m][i], o["c"][m][i],
           (o.get("unknown_share") or {}).get(m), len(o["tasks"]), o["am"])
          for o in sorted(onet["occupations"], key=lambda o: o["soc"]) for m in MODELS for i, ph in enumerate(PHASES)))


def posting_emphasis(post):
    save("posting-emphasis.csv",
         ("onet_soc", "phase", "diagnostic_mention_share", "retained_ads", "ads_with_skills",
          "all_phrase_mentions", "top_phrase_mentions", "diagnostic_mentions", "first_seen", "last_seen",
          "passes_display_cutoff"),
         ((soc, ph, (o.get("profile") or {}).get(ph), o["n"], o.get("with_skills"),
           o.get("all_phrase_mentions"), o.get("phrase_mentions"), o.get("diagnostic_mentions"),
           *o["dates"], int(o["n"] >= post["summary"]["min_postings"]))
          for soc, o in sorted(post["occupations"].items()) for ph in PHASES))


def clearance_before_after(post, titles):
    old = json.loads(subprocess.check_output(
        ["git", "-C", str(ROOT), "show", f"{BASELINE_REV}:page/data/by-occupation.json"]))
    rows = []
    for soc, n in sorted(post["occupations"].items()):
        o = old["occupations"].get(soc)
        if not o or not o.get("profile") or not n.get("profile"):
            continue
        changes = {ph: n["profile"][ph] - o["profile"][ph] for ph in PHASES}
        if max(abs(v) for v in changes.values()) < 0.0005:
            continue
        rows.append((soc, titles.get(soc, ""), n["n"], o.get("diagnostic_mentions"), n.get("diagnostic_mentions"),
                     *[r4(o["profile"][ph]) for ph in PHASES], *[r4(n["profile"][ph]) for ph in PHASES],
                     r4(changes["sustain"])))
    rows.sort(key=lambda r: r[-1])
    save("clearance-before-after.csv",
         ("onet_soc", "occupation", "retained_ads", "diagnostic_mentions_before", "diagnostic_mentions_after",
          *[f"{ph}_before" for ph in PHASES], *[f"{ph}_after" for ph in PHASES], "sustain_change"),
         rows)
    return len(rows), sum(1 for o in post["occupations"].values() if o.get("profile"))


def flagged_ratings(onet_baseline):
    """Rerun build_profiles.py on a copy of the O*NET files with every task dropped that has
    at least one rating cell marked Recommend Suppress = Y."""
    src = ROOT / "source/onet-31.0"
    flagged, cells, total = set(), 0, 0
    with open(src / "Task Ratings.txt", encoding="utf-8", errors="replace") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            total += 1
            if r["Recommend Suppress"] == "Y":
                cells += 1
                flagged.add((r["O*NET-SOC Code"], r["Task ID"]))
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for p in src.iterdir():
            shutil.copy(p, tmp / p.name)
        with open(src / "Task Ratings.txt", encoding="utf-8", errors="replace") as fin, \
                open(tmp / "Task Ratings.txt", "w", encoding="utf-8", newline="") as fout:
            reader = csv.DictReader(fin, delimiter="\t")
            writer = csv.DictWriter(fout, reader.fieldnames, delimiter="\t", lineterminator="\n")
            writer.writeheader()
            for r in reader:
                if (r["O*NET-SOC Code"], r["Task ID"]) not in flagged:
                    writer.writerow(r)
        out_dir = tmp / "out"
        (out_dir / "data").mkdir(parents=True)
        spec = importlib.util.spec_from_file_location("bp", ROOT / "scripts/build_profiles.py")
        bp = importlib.util.module_from_spec(spec)
        sys.modules["bp"] = bp
        spec.loader.exec_module(bp)
        bp.SRC = tmp
        real_root = bp.ROOT
        bp.ROOT = out_dir
        for name in ("AEI", "AEI_TASKS", "PREDECESSORS"):
            setattr(bp, name, getattr(bp, name))  # absolute paths into the real checkout
        shutil.copytree(real_root / "tags", out_dir / "tags")
        bp.main()
        excl = json.loads((out_dir / "data/onet-profiles.json").read_text())
    occ_flagged = {soc for soc, _ in flagged}
    rows = []
    for soc, o in sorted(onet_baseline.items()):
        e = excl.get(soc)
        for m in MODELS:
            for ph in PHASES:
                rows.append((soc, o["title"], int(soc in occ_flagged), m, ph, r4(o["profiles"][m][ph]),
                             r4(e["profiles"][m][ph]) if e else None))
    save("flagged-ratings-check.csv",
         ("onet_soc", "occupation", "has_flagged_task", "weighting_model", "phase",
          "activity_share_all_tasks", "activity_share_flagged_tasks_excluded"), rows)
    return cells, total, len(occ_flagged)


def main():
    onet = json.loads((DATA / "onet.json").read_text(encoding="utf-8"))
    post = json.loads((DATA / "by-occupation.json").read_text(encoding="utf-8"))
    titles = {o["soc"]: o["title"] for o in onet["occupations"]}
    activity_profiles(onet)
    posting_emphasis(post)
    changed, charted = clearance_before_after(post, titles)
    prof = json.loads((ROOT / "data/onet-profiles.json").read_text(encoding="utf-8"))
    cells, total, occs = flagged_ratings(prof)
    names = sorted(p.name for p in HERE.iterdir() if p.suffix in (".csv", ".py", ".md"))
    (HERE / "SHA256SUMS").write_text("".join(
        f"{hashlib.sha256((HERE / n).read_bytes()).hexdigest()}  {n}\n" for n in names))
    print(f"clearance fix changed {changed} of {charted} charted occupations")
    print(f"flagged rating cells: {cells} of {total}; occupations with a flagged task: {occs}")


if __name__ == "__main__":
    main()
