"""Redraw the 100-item phase-label pilot sample and its blank reviewer sheet.

Population: every detailed work activity (DWA) linked to at least one task in
O*NET 31.0 "Tasks to DWAs.txt" (2,085 DWAs), sorted by DWA ID.
Sample: random.Random(20261217).sample(population, 100), in draw order.

Usage (from the repository root, with O*NET 31.0 text files in source/onet-31.0):
    python3 notes/deepa-shenoy/phase-label-pilot/make_sample.py [--check]

--check compares the result with reviewer-sheet-blank.csv and exits 1 on any difference.
"""
import csv
import io
import random
import sys
from pathlib import Path

SEED = 20261217
N = 100
ONET = Path("source/onet-31.0")
HERE = Path(__file__).resolve().parent


def read_tsv(name):
    with open(ONET / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def build():
    linked = sorted({r["DWA Element ID"] for r in read_tsv("Tasks to DWAs.txt")})
    dwa_name, dwa_iwa = {}, {}
    for r in read_tsv("GWAs to IWAs to DWAs.txt"):
        dwa_name[r["DWA Element ID"]] = r["DWA Element Name"]
        dwa_iwa[r["DWA Element ID"]] = r["IWA Element ID"]
    iwa_name = {r["IWA Element ID"]: r["IWA Element Name"] for r in read_tsv("GWAs to IWAs.txt")}
    sample = random.Random(SEED).sample(linked, N)
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["item", "dwa_id", "activity", "context_iwa", "phase",
                "alternative_phase", "uncertainty", "reason"])
    for i, d in enumerate(sample, 1):
        w.writerow([i, d, dwa_name[d], iwa_name[dwa_iwa[d]], "", "", "", ""])
    return len(linked), out.getvalue()


if __name__ == "__main__":
    n_pop, text = build()
    print(f"population: {n_pop} task-linked DWAs; sample: {N}; seed: {SEED}")
    target = HERE / "reviewer-sheet-blank.csv"
    if "--check" in sys.argv:
        same = target.read_text(encoding="utf-8") == text
        print("matches reviewer-sheet-blank.csv:", same)
        sys.exit(0 if same else 1)
    target.write_text(text, encoding="utf-8")
    print("wrote", target)
