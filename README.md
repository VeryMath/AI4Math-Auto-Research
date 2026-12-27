<div align="center">

# AI4Math · Auto Research

Agentic workflows for mathematical problem discovery, research-loop
orchestration, and proof-blueprint review.

[中文说明](README.zh-CN.md) · [Contributors](CONTRIBUTORS.md) · [Skill packages](#skill-packages) · [Installation](#installation) · [Quick start](#quick-start) · [References](#related-public-references) · [Security model](#security-and-scope)

![version](https://img.shields.io/badge/version-0.1.0-blue)
![skills](https://img.shields.io/badge/skills-11-2ea44f)
![license](https://img.shields.io/badge/license-MIT-green)

</div>

<p align="center">
  If this project helps your work, please consider giving the repository a Star ⭐
  <a href="https://github.com/VeryMath/AI4Math-Auto-Research"><img alt="GitHub stars" src="https://img.shields.io/github/stars/VeryMath/AI4Math-Auto-Research?style=social"></a>
</p>

## Changelog
- **2026-12-27** — Add bilingual task discovery, individual preview versions, dependency-aware change reports and offline checks. See the [task catalog](scripts/skill-catalog.json) and [method versions](scripts/skill-version.json).
- **2026-12-21** — Add independent claim review and paired experimental design.

- **2026-12-10** — Add a host-independent Skill Version Check Protocol with Git Tree SHA update checks, local-change protection, research task version records, and CI validation.

## What This Repository Is

This repository is the AI4Math home for auto-research skills. It collects
focused Skill-as-adapter packages for turning broad mathematical intent into
structured problems, bounded research runs, and reviewed proof plans.

Use this page as the public map. For real work, open the package that matches
the task and follow its package-local instructions.

## Skill Packages

| Package | Use it for | Start here |
| --- | --- | --- |
| [research-evaluation](skills/research-evaluation/) | Check a completed claim against raw evidence | [Lasso audit](skills/research-evaluation/README.md) |
| [experiment-design](skills/experiment-design/) | Specify controls and compare paired outcomes | [Six cases](skills/experiment-design/README.md) |
| [`agent-laboratory-workflow`](skills/agent-laboratory-workflow/) | Deploy, validate, and launch bounded Agent Laboratory auto-research runs. | [`README`](skills/agent-laboratory-workflow/README.md) · [`SKILL`](skills/agent-laboratory-workflow/SKILL.md) |
| [`discover-math-problems`](skills/discover-math-problems/) | Convert fuzzy background into ranked problems, conjecture lattices, evidence ledgers, and work orders, including extremal graph variants. | [`README`](skills/discover-math-problems/README.md) · [`SKILL`](skills/discover-math-problems/SKILL.md) |
| [`proof-blueprint-review`](skills/proof-blueprint-review/) | Build proof blueprints, run verifier-style reviews, record repair hints, and issue strict proof-status reports. | [`README`](skills/proof-blueprint-review/README.md) · [`SKILL`](skills/proof-blueprint-review/SKILL.md) |
| [`rethlas-helper`](skills/rethlas-helper/) | Install Rethlas for OpenCode, remember its local path, and run natural-language proof generation from any OpenCode project. | [`SKILL`](skills/rethlas-helper/SKILL.md) |
| [`archon-helper`](skills/archon-helper/) | Install Archon for OpenCode, remember its local path, and run formalization workflows from any OpenCode project. | [`SKILL`](skills/archon-helper/SKILL.md) |
| [`danus-helper`](skills/danus-helper/) | Install the OpenCode adaptation of Danus, remember its local path, and run multi-agent mathematics research, monitoring, summaries, and paper writing. | [`SKILL`](skills/danus-helper/SKILL.md) · [`中文安装`](docs/danus-helper-setup.md) · [`中文示例`](docs/danus-closed-graph-example.md) |
| [`danus-helper-dsh`](skills/danus-helper-dsh/) | Install the DeepSeek Harness adaptation of Danus, remember its local path, and run the same research, verification, summary, and paper workflows. | [`SKILL`](skills/danus-helper-dsh/SKILL.md) · [`中文安装`](docs/danus-helper-setup.md) · [`中文示例`](docs/danus-closed-graph-example.md) |
| [`graph-theory-researcher`](skills/graph-theory-researcher/) | Read graph-theory papers, select questions through user gates, run bounded research, and prepare verified LaTeX/PDF artifacts. | [`README`](skills/graph-theory-researcher/README.md) · [`SKILL`](skills/graph-theory-researcher/SKILL.md) |
| [`open-problem-research-pipeline`](skills/open-problem-research-pipeline/) | Run a staged literature-search, method-analysis, proof-framework, and report workflow for open mathematical problems. | [`README`](skills/open-problem-research-pipeline/README.md) · [`SKILL`](skills/open-problem-research-pipeline/SKILL.md) |

## Installation

The recommended path is AI-assisted installation: ask your coding agent to clone or update this repository, read the Skill instructions, install the entrypoints, and verify discovery.

```text
Please install these AI4Math Skills for me.

Repository: https://github.com/VeryMath/AI4Math-Auto-Research.git
Branch: main
Skill paths:
- skills/research-evaluation
- skills/experiment-design
- skills/agent-laboratory-workflow
- skills/discover-math-problems
- skills/proof-blueprint-review
- skills/rethlas-helper
- skills/archon-helper
- skills/danus-helper
- skills/danus-helper-dsh
- skills/graph-theory-researcher
- skills/open-problem-research-pipeline

Steps:
1. Clone or update the repository locally.
2. Read README.md, SKILL.md, AGENTS.md if present, and each target Skill entrypoint.
3. If this environment supports local Skill discovery, link each directory that contains SKILL.md into the local skills directory.
4. Keep shared sibling support directories in place when a Skill depends on them.
5. Verify that the installed Skills are discoverable.
6. Tell me the installed paths, whether a restart is needed, and give me one test prompt.
```

Manual fallback for Codex-style local discovery:

```bash
git clone https://github.com/VeryMath/AI4Math-Auto-Research.git
cd AI4Math-Auto-Research
mkdir -p ~/.codex/skills
ln -s "$PWD/skills/research-evaluation" ~/.codex/skills/research-evaluation
ln -s "$PWD/skills/experiment-design" ~/.codex/skills/experiment-design
ln -s "$PWD/skills/agent-laboratory-workflow" ~/.codex/skills/agent-laboratory-workflow
ln -s "$PWD/skills/discover-math-problems" ~/.codex/skills/discover-math-problems
ln -s "$PWD/skills/proof-blueprint-review" ~/.codex/skills/proof-blueprint-review
ln -s "$PWD/skills/rethlas-helper" ~/.codex/skills/rethlas-helper
ln -s "$PWD/skills/archon-helper" ~/.codex/skills/archon-helper
ln -s "$PWD/skills/danus-helper" ~/.codex/skills/danus-helper
ln -s "$PWD/skills/danus-helper-dsh" ~/.codex/skills/danus-helper-dsh
ln -s "$PWD/skills/graph-theory-researcher" ~/.codex/skills/graph-theory-researcher
ln -s "$PWD/skills/open-problem-research-pipeline" ~/.codex/skills/open-problem-research-pipeline
```

If your agent uses a different local Skill directory, replace `~/.codex/skills` with that configured path.

OpenCode Desktop discovers global Skills from `~/.config/opencode/skills`.
Install the Rethlas, Archon, and Danus helpers globally with:

```bash
mkdir -p ~/.config/opencode/skills
ln -s "$PWD/skills/rethlas-helper" ~/.config/opencode/skills/rethlas-helper
ln -s "$PWD/skills/archon-helper" ~/.config/opencode/skills/archon-helper
ln -s "$PWD/skills/danus-helper" ~/.config/opencode/skills/danus-helper
```

DeepSeek Harness uses `danus-helper-dsh`. See the
[Danus installation guide](docs/danus-helper-setup.md) for the agent prompt,
deployment flow, and saved-path check.

## Quick Start

Clone the repository and choose a package:

```bash
git clone https://github.com/VeryMath/AI4Math-Auto-Research.git
cd AI4Math-Auto-Research
```

For problem discovery, start with:

```text
skills/discover-math-problems/SKILL.md
```

For proof-plan review, start with:

```text
skills/proof-blueprint-review/SKILL.md
```

For Agent Laboratory runs, start with:

```text
skills/agent-laboratory-workflow/SKILL.md
```

For a persistent Rethlas installation available from OpenCode projects and
conversations, start with:

```text
skills/rethlas-helper/SKILL.md
```

For a persistent Archon installation available from OpenCode projects and
conversations, start with:

```text
skills/archon-helper/SKILL.md
```

For a persistent Danus installation with multi-agent research, scheduled
monitoring, progress reports, and paper writing in OpenCode or DeepSeek
Harness, start with:

```text
skills/danus-helper/SKILL.md
skills/danus-helper-dsh/SKILL.md
```

Both environments share the [Chinese installation guide](docs/danus-helper-setup.md)
and [closed graph theorem example](docs/danus-closed-graph-example.md).

For the course-contributed graph-theory and open-problem workflows, start with:

```text
skills/graph-theory-researcher/SKILL.md
skills/open-problem-research-pipeline/SKILL.md
```

For extremal graph problem variants, use `discover-math-problems` and its
[variation checklist](skills/discover-math-problems/references/extremal-graph-variants.md).
The [complete original package is archived](archives/README.md), with its
contributor record and license.

## Repository Layout

The [router](SKILL.md) selects a package under [skills](skills/). Keep the full checkout when linking an entrypoint. The [version manifest](scripts/skill-version.json) lists source paths and shared dependencies.

Keep package-owned examples, prompts, scripts, references, and benchmark notes
inside the package that owns them.

## Validation

Run:

```bash
python3 -m unittest discover -s tests -v
bash skills/graph-theory-researcher/scripts/validate-skill.sh
```

If you use Codex's local skill validator, run it against every changed package
directory.

## Related Public References

Related public reference materials:

- [Agent Laboratory](https://github.com/SamuelSchmidgall/AgentLaboratory)
- [Rethlas](https://github.com/frenzymath/Rethlas)
- [Automated Conjecture Resolution with Formal Verification](https://arxiv.org/abs/2604.03789)
- [Archon](https://github.com/frenzymath/Archon)
- [Danus](https://github.com/frenzymath/Danus)
- [Danus: Orchestrating Mathematical Reasoning Agents with Fact-Graph Memory](https://arxiv.org/abs/2607.06447)
- [LeanSearch](https://github.com/frenzymath/LeanSearch)

## Security and Scope

Do not commit API keys, model credentials, private research notes, generated
auto-research outputs, `.env` files, or local staging material. Public examples
should be small, source-attributed, and safe to redistribute.


## Skill Version Check Protocol

Run `python3 scripts/check_skill_version.py --batch --offline` for a local inventory. Omit
`--offline` to compare with the configured upstream once per repository. To compare two
commits locally, use `python3 scripts/check_skill_version.py --report --base HEAD^1`.
Catalog changes alone keep the selected method. Verify protocol, method and dependency
changes separately. The [project version tool](https://github.com/VeryMath/AI4Math-MathTool)
supports isolated trials, exact project selections and task-specific restoration. Preview
entries require explicit selection. Each check lists its command. The trial record stores execution evidence.

For Co-Math, run `co-math skill-source add --repo /path/to/this/checkout` in the research
project and then `co-math suggest-skills --query "your research question"`. Direct use of a
package remains independent of Co-Math.

Codex, OpenCode, and other coding agents follow the version-check instructions in `SKILL.md` and run the shared checker on first use of a Skill in each research task. No Skillshare installation, agent plugin, or native hook configuration is required. This instruction-based protocol does not guarantee host-enforced invocation; report a version check only when the checker returns a result.

Keep the full Git checkout and existing linked installation. Run `scripts/check_skill_version.py` with Python 3.10+ and Git, passing `--skill` with the absolute SKILL.md path and `--task-dir` with a task record directory outside the installed repository. Checks only fetch Git objects; updates require approval and the selected version remains fixed during a task. Copies without Git history cannot establish a source version. Add one dated changelog sentence to every root README when changing Skills; CI verifies coverage and changelog entries.
