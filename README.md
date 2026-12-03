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
| `greenfield-handoff` | Approved plan → a ready-to-paste prompt (Markdown) for continuing in superpowers or gstack. |
| `greenfield-change` | Mid-project goal/scope change → impact table (keep/rework/discard), then versioned updates with `[dropped]`/superseded markers. |

## Install

Claude Code:

```
/plugin marketplace add jinrudals/greenfield-kit
/plugin install greenfield-kit@greenfield-kit-dev
```

Copilot CLI: add the same repository as a plugin marketplace, then install
`greenfield-kit` from it (the manifests live in `.claude-plugin/`).

## Usage

Say what you want in your project; `using-greenfield` detects the stage from
`docs/greenfield/` and routes to the right skill. Each skill interviews you one
question at a time and never approves a document without your explicit OK.

```
you   > I want to build a CLI notes app.
agent > (greenfield-vision) Who is the primary user?  1) developers 2) ...
...   > approved -> docs/greenfield/vision.md
you   > Now the roadmap.
agent > (greenfield-roadmap) What is the smallest flow that proves the idea?
...   > approved -> roadmap.md, then architecture.md + adr/, then todo/M1.md
you   > Nobody asked for tags, drop them.
agent > (greenfield-change) impact table: R-M1-3, T-M1-3 -> discard. Approve?
```

Produced layout:

```
docs/greenfield/
  vision.md  roadmap.md  architecture.md
  adr/ADR-<nnn>-<slug>.md
  todo/M<n>.md
```

A complete walk-through (before and after a scope change) is in
[`examples/cli-notes/`](examples/cli-notes/change-scenario.md). Validate your
own artifacts with:

```
python3 skills/using-greenfield/scripts/check_artifacts.py docs/greenfield
```

## Checks

```
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
```
