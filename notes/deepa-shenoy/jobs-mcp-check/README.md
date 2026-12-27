# Jobs MCP cross-check of the 129 unknown AI scores

After #9, 129 rated tasks across 97 occupations have no linked AI score. They are shown as unknown, not zero. This check asks whether any of them are unknown because of a plumbing problem: a missing record, a changed identifier, or a failed join. It uses the public [Jobs MCP dataset](https://github.com/nikbearbrown/jobs-mcp-dataset) pinned at commit `4412bfb4694273214ab051a91f009b411b48b33c` (December 21, 2026). Both projects use O*NET 31.0, so matching IDs check the plumbing only. They say nothing about the phase labels or the AI scores.

## Result

| Problem type | Tasks |
|---|---|
| Missing record in Jobs MCP | 0 |
| Identifier or join problem (same Task ID, different statement) | 0 |
| None: same occupation, Task ID and statement in both projects | 129 |

None of the 129 is unknown because of a join failure. All three systems agree on the task, and the score simply does not exist in the release the paper uses:

- **127 tasks**: the occupation and Task ID pair is not in the O*NET task list Anthropic published with its release, so no score can join. 126 of the 129 tasks are dated 2023 or later in O*NET 31.0, which fits tasks added or revised after that list was made.
- **1 task** (Clinical Nurse Specialists, 18000) is in Anthropic's list with the same wording, but the release has no score for it.
- **1 task** (Flight Attendants, 9643) is in Anthropic's list with older wording, and that wording has no score either.

Jobs MCP has no exact March 2025 Claude observation for any of the 129. That release is a different measure from the paper's August/November 2025 overlay, so it is reported here only and never used to fill a score.

**Unknown stays unknown.** Nothing in this check changes a score, and no score is filled from the crosswalk.

## Files

| File | What it holds |
|---|---|
| [unknown-tasks-jobs-mcp.csv](unknown-tasks-jobs-mcp.csv) | One row per unknown task: task ID, occupation code and title, O*NET task date, O*NET release, Jobs MCP revision, join result, problem type, whether Jobs MCP has a March 2025 Claude observation, the paper's score (unknown), and the reason it remains unknown |
| [check_unknown_tasks.py](check_unknown_tasks.py) | Recreates the table. It stops unless the Jobs MCP checkout is at the pinned commit. |

## How to rerun

```bash
git clone https://github.com/nikbearbrown/jobs-mcp-dataset ../jobs-mcp-dataset
git -C ../jobs-mcp-dataset checkout 4412bfb4694273214ab051a91f009b411b48b33c
python3 -I scripts/build_profiles.py
python3 -I notes/deepa-shenoy/jobs-mcp-check/check_unknown_tasks.py ../jobs-mcp-dataset
```

Inputs: O*NET 31.0 (`Task Statements.txt`) and the Anthropic files pinned in [SOURCE-MANIFEST.json](../../../research-data/SOURCE-MANIFEST.json), both checked by `build_profiles.py`.
