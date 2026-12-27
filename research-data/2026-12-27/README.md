# Research data: dated version, December 27, 2026

This folder is a second, dated version of the research-data deposit. The November 21, 2026 deposit in [research-data/](../) is unchanged and stays the baseline. This version applies two merged corrections and adds two checks, so readers can compare both.

| Change | Pull request | What it does |
|---|---|---|
| Clearance requirements become neutral | [#7](https://github.com/nikbearbrown/a-new-shape-for-work/pull/7) | "Security clearance" phrases no longer count as Sustain in job ads |
| Missing AI scores shown as unknown | [#9](https://github.com/nikbearbrown/a-new-shape-for-work/pull/9), via [#10](https://github.com/nikbearbrown/a-new-shape-for-work/pull/10) | Tasks with no linked score are reported as unknown, not as zero |
| Flagged O*NET ratings check | new | Activity shares recomputed without tasks that have a suppression-flagged rating |
| Required vs attained education | new | O*NET required education next to BLS attainment, kept as separate measures |

## Files

| File | Unit and use |
|---|---|
| [activity-profiles.csv](activity-profiles.csv) | One row per rated occupation, weighting model and phase. Same columns as the November 21 table, plus `unknown_ai_share`: the share of the modeled activity index from tasks with no linked AI score. Unknown does not mean zero AI use. |
| [posting-emphasis.csv](posting-emphasis.csv) | One row per mapped occupation and phase, after the clearance fix. Same columns as the November 21 table. |
| [clearance-before-after.csv](clearance-before-after.csv) | The 85 of 429 charted occupations whose job-ad phase shares changed with #7, before and after, sorted by the change in Sustain. |
| [flagged-ratings-check.csv](flagged-ratings-check.csv) | Activity shares for every rated occupation, weighting model and phase, with all tasks and with flagged tasks excluded. |
| [education-required-vs-attained.csv](education-required-vs-attained.csv) | Software Developers: O*NET required education and BLS educational attainment, with source, population and year on every row. |
| [make_dated_version.py](make_dated_version.py) | Recreates the first four tables from a rebuilt checkout. |
| [SHA256SUMS](SHA256SUMS) | Checksums for the files above. |

## Denominators

Each share in this folder has a different denominator. None of them is time spent at work.

- **Activity shares** (`activity-profiles.csv`, `flagged-ratings-check.csv`): fractions of each occupation's modeled activity index, under three weighting models (`ordinal`, `occurrence`, `flat`). They are not working hours.
- **AI-weighted shares**: the modeled index weighted by Anthropic's published task penetration. `unknown_ai_share` is the part of the index from tasks with no linked score. It is reported separately and is never counted as zero. 129 tasks have no linked score; 97 occupations have a nonzero unknown share.
- **Job-ad shares** (`posting-emphasis.csv`, `clearance-before-after.csv`): each phase's share of *diagnostic* mentions among the skill phrases the cluster kept, which are each occupation's 400 most common phrases (about half of all mentions). They are not shares of all ad text, of ads, or of hours. `diagnostic_mentions_before` and `_after` give the denominator for each occupation.
- **Education**: percent of O*NET survey respondents (required education) and percent of workers 25 and older (attained education). These are different questions about different populations.

## Results

**Clearance fix.** 85 of the 429 charted occupations change. The median drop in job-ad Sustain among them is 0.7 points. The largest changes are Interpreters and Translators (18.5% to 0.0%), Photonics Engineers (13.3% to 5.8%) and Intelligence Analysts (12.8% to 6.7%). The headline gaps barely move: Software Developers' coordination in ads goes from 8.0% to 8.1%, QA checking from 62.8% to 62.9%, and electricians' Sustain stays at 48.7%.

**Flagged ratings.** 1,903 of 165,780 task-rating cells are marked *Recommend Suppress*. 285 occupations have at least one task with such a cell. Excluding those tasks entirely:

| Occupation and phase | All tasks (three weights) | Flagged tasks excluded | Job-ad share |
|---|---|---|---|
| Software Developers, Coordinate | 30.7% to 36.4% | 29.4% to 35.0% | 8.1% |
| Software QA Analysts and Testers, Check | 26.9% to 34.1% | 26.9% to 34.1% (no flagged tasks) | 62.9% |
| Electricians, Sustain | 12.4% to 18.5% | 13.2% to 18.6% | 48.7% |

All three gaps hold. Neither check tests the phase labels themselves; the phase-label audit does that.

**Education.** For Software Developers, O*NET required education is 84.8% bachelor's, 4.5% master's and 0% doctoral (N=22, 08/2025). BLS attainment for 2023–24 is 51.7% bachelor's, 30.2% master's and 4.0% doctoral or professional. The difference is required versus attained education, not an error. Charts label the O*NET measure "Education required" and show the BLS measure beside it as "Education workers actually hold."

## What was not rebuilt

`page/data/postings.json` (the eight featured occupations and the dated data-analyst series) is kept as the November 21 version. Rebuilding it needs per-posting extracts that stay on the cluster, and cluster transfers are on hold. The every-occupation job-ad layer (`page/data/by-occupation.json`), which the tables above use, is rebuilt from the downloaded occupation-level counts.

## How this was built

From the repository at revision `a37290d` plus this folder:

```bash
# O*NET 31.0 text files in source/onet-31.0/; Anthropic files as pinned in SOURCE-MANIFEST.json
python3 -I scripts/export_lexicon_forms.py ../skills-lexicon        # lexicon at 0ba8e0c2
python3 -I scripts/build_profiles.py
python3 -I scripts/build_postings_by_occupation.py                  # data/postings/by-occupation.json.gz from the Nov 21 cluster run
python3 -I scripts/build_page_data.py                               # data/postings-summary.json = Nov 21 page/data/postings.json
python3 -I research-data/2026-12-27/make_dated_version.py
```

The rebuild reproduces the published figures before the corrections: Software Developers' modeled coordination share of 36.1% (ordinal), 30.7% (occurrence) and 36.4% (flat), and the November 21 job-ad shares before #7. Regenerating `tags/` from the O*NET files produces no changes.

The November 21 exporter (`research-data/export-profiles.py`) verifies the November 21 dashboard files, so it now runs only at the earlier revision (`git checkout a37290d`).

## Sources

- O*NET 31.0 Database, USDOL/ETA, CC BY 4.0. Education: `Education.txt`, element 2.D.1, scale RL.
- Anthropic Economic Index task penetration, pinned as in [SOURCE-MANIFEST.json](../SOURCE-MANIFEST.json).
- U.S. Bureau of Labor Statistics, Employment Projections, [Table 5.3, Educational attainment for workers 25 years and older by detailed occupation, 2023–24](https://www.bls.gov/emp/tables/educational-attainment.htm).
- Job-ad counts: the November 21, 2026 cluster run over 1.3M LinkedIn Jobs & Skills (2024), occupation-level counts only.
