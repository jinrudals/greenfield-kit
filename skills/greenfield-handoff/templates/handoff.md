---
version: 1
status: draft
inputs: [architecture, todo/M1]
---

# Handoff — <target> — M1

You are continuing a project whose planning is finished and approved. Do not
redo planning.

## Read first
- `docs/greenfield/vision.md`
- `docs/greenfield/roadmap.md`
- `docs/greenfield/architecture.md` and `docs/greenfield/adr/`
- `docs/greenfield/todo/M1.md`

## Settled
- <decision or non-goal that must not be re-asked>

## Tasks (M1)
- T-M1-1: <task>; done-when: <verifiable condition>
- T-M1-2: <task>; deps: T-M1-1; done-when: <verifiable condition>

## Start
<superpowers: begin at `writing-plans` with the tasks above; skip brainstorming.>
<gstack: begin at `/autoplan`, then build, then `/review`, `/qa`, `/gstack-ship`.>

## Rules
- Never edit `vision.md`, `roadmap.md` or `architecture.md`; scope changes go through `greenfield-change`.
- A task is done only when its `done-when:` passes.
- Run the project's `check` command before reporting a task done.

## Changelog
- v1: initial handoff.
