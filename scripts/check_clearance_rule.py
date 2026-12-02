"""Check the clearance rule in build_postings.py (issue #6).

Run from the top of the repo:  python3 scripts/check_clearance_rule.py
Reads only scripts/build_postings.py and the two files in tags/; writes nothing.

1. Clearance and polygraph requirements are neutral.
2. Other uses of "clearance", and work about clearances, keep the tag the phase rules give them.
3. Every phrase in tags/skill-phrase-phase-tags.tsv still gets its listed tag from the rules.
4. Every phrase in tags/clearance-rule-changes.tsv is now neutral and no longer in the tags file.
"""
import csv
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_postings", ROOT / "scripts/build_postings.py")
bp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bp)

# Clearance and polygraph requirements: should be neutral.
REQUIREMENTS = [
    "security clearance",
    "secret clearance",
    "ts/sci clearance",
    "top secret security clearance",
    "active secret security clearance",
    "ability to obtain a security clearance",
    "dod secret security clearance",
    "u.s. government security clearance",
    "public trust security clearance",
    "public trust clearance",
    "doe qlevel security clearance",
    "airport security clearance",
    "ts/sci with full scope polygraph",
    "full scope polygraph",
    "active ts/sci with full scope poly",
    "department of defense ts/sci w/poly security",
]

# Other uses of "clearance", work about clearances, and real security work: keep the phase rules' tag.
UNCHANGED = {
    "customs clearance": "neutral",
    "clearance testing": "check",
    "medical clearance assessment": "understand",
    "preoperative clearance coordination": "coordinate",
    "clearance analytics": "understand",
    "line clearance certification": "neutral",
    "tuberculosis clearance certification": "neutral",
    "security clearance management": "sustain",
    "dod security clearance investigation": "sustain",
    "online clearance monitoring": "sustain",
    "polygraph test": "check",
    "security": "sustain",
    "information security": "sustain",
    "medical secretary supervision": "coordinate",
}

fails = []
for p in REQUIREMENTS:
    if bp.phase_of(p) != "neutral":
        fails.append(f"requirement not neutral: {p!r} -> {bp.phase_of(p)}")
for p, want in UNCHANGED.items():
    if bp.phase_of(p) != want:
        fails.append(f"changed by mistake: {p!r} -> {bp.phase_of(p)} (expected {want})")

with open(ROOT / "tags/skill-phrase-phase-tags.tsv", newline="") as f:
    tags = {r["phrase"]: r["phase"] for r in csv.DictReader(f, delimiter="\t")}
wrong = [(p, t, bp.phase_of(p)) for p, t in tags.items() if bp.phase_of(p) != t]
fails += [f"tags file out of date: {p!r} listed {t}, rules give {g}" for p, t, g in wrong[:20]]

with open(ROOT / "tags/clearance-rule-changes.tsv", newline="") as f:
    changes = list(csv.DictReader(f, delimiter="\t"))
for r in changes:
    if bp.phase_of(r["phrase"]) != "neutral" or r["phrase"] in tags:
        fails.append(f"change list entry not applied: {r['phrase']!r}")

print(f"{len(REQUIREMENTS)} requirements neutral, {len(UNCHANGED)} other phrases unchanged")
print(f"{len(tags)} phrases in the tags file match the rules")
print(f"{len(changes)} phrases changed to neutral:",
      ", ".join(f"{sum(1 for r in changes if r['old_phase'] == p)} from {p}"
                for p in sorted({r['old_phase'] for r in changes})))
if fails:
    print("\nFAILED")
    print("\n".join(fails))
    sys.exit(1)
print("OK")
