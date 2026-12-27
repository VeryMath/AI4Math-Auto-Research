---
name: research-evaluation
description: Independently audit a research result against its source data, numerical criteria, argument and stated scope. Use for a verdict on completed work.
---

## Skill Version Check

Resolve the package symlink. Use Python 3.10+ and Git from the full checkout.
Run `python3 ../../scripts/check_skill_version.py --skill "$PWD/SKILL.md" --task-dir "$TASK_DIR"`
from the physical package directory, with TASK_DIR set to an absolute directory outside the checkout for this task.
Keep pinned sources fixed. On task_version_changed stop and report the change.
If unpinned, show local edits and upstream status before asking which version to keep.
Rerun with --pin after selection. Never overwrite edits or update automatically.
If verification is unavailable, identify the missing evidence.

## Workflow

1. Freeze the submitted claim, version, raw artifacts, exclusions and success criteria before looking at existing labels. Identify missing inputs. For a proof list quantifiers and preconditions. For an experiment specify the comparator, unit of replication, budget and measurement.
2. Reconstruct the calculation from primitive fields. Keep status and mathematical acceptance separate. Check boundary values, discarded candidates and the denominator. Compare with reported labels only after the independent calculation. For proofs locate the first unsupported implication and give a counterexample when possible.
3. Produce one row per claim with verbatim claim ID, source location, independent check and result, verdict (supported, contradicted or insufficient evidence), permitted wording and next decisive check. A failed replication without matching inputs is inconclusive.
4. [Audit the Boyd table](scripts/audit.py) only for this Lasso schema. For other tasks adapt the predicates to the frozen protocol. Never select by the precomputed valid column. Report reviewer independence and any shared inputs.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.

## Transfer to writing

Run `python3 scripts/audit.py "$CSV" --tolerance 0.1 --ledger` for a `verymath-evidence-v1`
record. Share the original input separately if permitted. Each claim carries an ID, statement,
assumptions, judgment, evidence with location and SHA-256, and limits. Record the program hash and
revision. Retain earlier revisions for comparisons. This check covers table arithmetic only.
Send changed assumptions and untested programs back for review before adopting a stronger claim.
