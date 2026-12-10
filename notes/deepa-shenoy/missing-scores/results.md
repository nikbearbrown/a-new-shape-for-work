# Missing AI scores: results

Built by `scripts/build_profiles.py`; checked by `check_missing_scores.py` (passes on this branch, fails on `main`).

## How each rated task gets its score

| Status | Tasks | Meaning |
|---|---|---|
| Scored by text | 18,263 | The task's O*NET 31.0 text has an Anthropic score |
| Verified zero | 28 | No text match; the same occupation and Task ID in Anthropic's task list has a wording scored 0 |
| Unknown | 129 | No score either way; not counted as zero |

Anthropic's score file has task text only (no occupation or Task ID), so the text match comes first; occupation and Task ID are used for the 157 tasks the text does not match. Matching every task through Anthropic's older ID list instead would drop about 5,600 tasks that are scored today.

## Headline (strict match)

- Headline AI coverage is unchanged in all 911 occupations (the 28 verified zeros add zero either way).
- 97 occupations have at least one unknown task; 27 have 10% or more of their task weight unknown; 1 has more than 25%.
- The paper's featured occupations (software developers, registered nurses, electricians) have no unknown tasks.

Occupations with the largest unknown share:

| Occupation | Unknown tasks | Unknown share of task weight | AI index (strict) |
|---|---|---|---|
| Models | 1 | 30.0% | 0.0% |
| Pesticide Handlers, Sprayers, and Applicators, Vegetation | 2 | 24.0% | 0.0% |
| Reinforcing Iron and Rebar Workers | 2 | 21.2% | 0.0% |
| Roustabouts, Oil and Gas | 2 | 20.5% | 0.0% |
| Paralegals and Legal Assistants | 1 | 16.6% | 11.3% |
| Zoologists and Wildlife Biologists | 2 | 15.5% | 5.7% |
| Bicycle Repairers | 2 | 14.3% | 0.0% |
| Actuaries | 1 | 13.6% | 8.1% |
| Graphic Designers | 3 | 13.6% | 19.1% |
| Park Naturalists | 2 | 13.3% | 0.0% |

## Sensitivity check: reviewed replacements

I reviewed 40 candidate pairs (new task, likely predecessor in Anthropic's list) and marked 16 as the same work (`tags/predecessor-review.csv`). Only those are used, and only here, never in the headline.
Unknown tasks fall from 129 to 113. Two predecessors had a score above zero, so two occupations change:

| Occupation | AI index, strict (headline) | AI index, with reviewed predecessors |
|---|---|---|
| Hydrologists | 0.0% | 5.0% |
| Paralegals and Legal Assistants | 11.3% | 23.5% |

The other 14 reviewed predecessors scored 0, so they turn unknown tasks into zeros without changing any AI index.

Full per-occupation table: `unknown-share-by-occupation.csv`.
