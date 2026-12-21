---
name: ai4math-auto-research
description: Route AI4Math automated mathematical research tasks to normalized skill packages in this repository.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# AI4Math Auto Research

Use this repository as a routing layer for AI4Math automated research workflows.

Concrete skills belong under `skills/<skill-name>/`. Before running a concrete
workflow, open that package and follow its package-local `SKILL.md`, README,
scripts, and references.

## Packages

- [experiment-design](skills/experiment-design/SKILL.md) for matched controls, ablations and uncertainty.
- [research-evaluation](skills/research-evaluation/SKILL.md) for an independent verdict on a finished claim and its evidence.

- `skills/agent-laboratory-workflow/`: deploy, configure, validate, and launch
  bounded Agent Laboratory auto-research runs.
- `skills/discover-math-problems/`: convert fuzzy mathematical background into
  ranked problems, conjecture lattices, proof obligations, and work orders,
  including extremal graph problem variants.
- `skills/proof-blueprint-review/`: coordinate agent-mediated proof
  generation, verifier-style review, repair hints, and proof acceptance reports.
- `skills/rethlas-helper/`: install Rethlas for OpenCode, remember its local
  path, resolve it from new projects and conversations, and guide natural-
  language proof generation and verification.
- `skills/archon-helper/`: install Archon for OpenCode, remember its local
  path, resolve it from new projects and conversations, and guide
  formalization workflows.
- `skills/danus-helper/`: install the OpenCode adaptation of Danus, remember
  its local path, and guide multi-agent mathematics research, monitoring,
  recovery, progress summaries, and paper writing.
- `skills/danus-helper-dsh/`: install the DeepSeek Harness adaptation of Danus,
  remember its local path, and guide research, verification, monitoring,
  recovery, progress summaries, and paper writing.
- `skills/graph-theory-researcher/`: stage graph-theory reading, question
  selection, bounded research, verification, and LaTeX/PDF delivery.
- `skills/open-problem-research-pipeline/`: route a literature-search,
  method-analysis, candidate proof-framework, and report workflow.

## Repository Boundary

- Keep root documentation concise and focused on routing.
- Add new skill packages under `skills/` using kebab-case names.
- Keep related public references in the root README.
- Keep generated outputs, private notes, and local staging material out of
  release content.
