# greenfield-kit

An agent plugin (a group of skills, in the style of superpowers) that takes a
greenfield project from "final goal" to an executable plan, and keeps that plan
consistent when goals change mid-project.

Design: [`docs/superpowers/specs/2026-11-11-greenfield-kit-design.md`](docs/superpowers/specs/2026-11-11-greenfield-kit-design.md)

## Skills

| Skill | What it does |
|---|---|
| `using-greenfield` | Entry point. Shared interview rules, stage detection, routing. |
| `greenfield-vision` | Interview → approved vision (problem, users, measurable success, constraints, non-goals). |
| `greenfield-roadmap` | Approved vision → milestones; M1 is the MVP; exclusions with reasons. |
| `greenfield-architecture` | Vision + roadmap → ADRs (2-3 options each) and Mermaid C4 views. |
| `greenfield-todo` | One milestone → tasks with IDs, dependencies and verifiable done-when. |
| `greenfield-scaffold` | Approved architecture → repo layout, toolchain and the `setup`/`check`/`run` commands; then a minimal skeleton. |
| `greenfield-harness` | Approved scaffold → AGENTS.md, enforced verification (CI, hooks, secret scan) and a list of project skills. |
| `greenfield-loop` | Approved harness + todo → loop steps, verifiable exit conditions, budgets, checkpoints and escalation rules. |
| `greenfield-change` | Mid-project goal/scope change → impact table (keep/rework/discard), then versioned updates with `[dropped]`/superseded markers. |

## Install

Add this repository as a plugin marketplace in Claude Code or Copilot CLI and
install `greenfield-kit` from it (the manifests live in `.claude-plugin/`).

## Checks

```
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
```
