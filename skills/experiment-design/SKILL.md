---
name: experiment-design
description: Plan matched experiments and ablations, predefine a decision rule, and quantify paired changes with unit-level uncertainty.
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

1. Before seeing outcomes record the estimand, practical margin, population, pairing and assignment unit. Separate tuning instances from untouched evaluation instances. Block on problem difficulty and hardware. Randomize run order within blocks.
2. Include the unchanged baseline, full method and a one-component ablation. For interactions cross the factors. Hold the solver tolerance, initialization, inputs and total resource budget fixed. Give the total runs as units × arms × repetitions. Count crashes and timeouts under a prespecified rule.
3. Choose sample size from a pilot variance of independent paired differences and a target interval width or power, documenting assumptions. Aggregate seeds within unit before inference. Specify one primary metric, direction, uncertainty method, multiplicity adjustment and stop rule.
4. Return the frozen design, tidy table, per-unit differences, uncertainty and deviations. [Paired analysis](scripts/paired.py) uses a two-sided exact sign test of equal win probability among non-ties under independent units. Magnitudes and direction must accompany it. Treat adaptive selection and shared tuning data as exploratory.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
