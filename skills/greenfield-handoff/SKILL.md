---
name: greenfield-handoff
description: >
  Use when the greenfield planning documents are approved and the user wants to
  continue building in another toolchain such as superpowers or gstack: writes
  a ready-to-paste prompt as Markdown that carries the decisions, the
  milestone's tasks and the rules for the next tool. Triggers: "hand off",
  "continue with superpowers", "continue with gstack", "start building",
  "next step after planning". Eighth stage of greenfield-kit. Produces
  docs/greenfield/handoff/<target>-M<n>.md.
---

# greenfield-handoff

Write one prompt file per target tool for the current milestone. This skill
only writes prompts; it does not start the next tool. Follow the shared
interview rules in `using-greenfield`.

## Inputs

`vision.md`, `roadmap.md`, `architecture.md` and the current
`todo/M<n>.md`, all with `status: approved`. If any is missing or `draft`,
offer to run the earlier stage first; do not proceed without them. Read
`scaffold.md`, `harness.md` and `loop.md` too when they exist and are approved.

## Interview

1. Ask which target(s): superpowers, gstack, or both. Ask which milestone if
   it is not obvious.
2. Show the outline of the prompt (sections below) and ask what to add or
   remove, for example extra files to read or tool-specific preferences.
3. For each target confirm the starting point the user wants (see Output).

Read the result back (stated vs assumed) and ask for corrections.

## Output

`docs/greenfield/handoff/<target>-M<n>.md` from `templates/handoff.md`, with
`inputs: [architecture, todo/M<n>]`; `<target>` is `superpowers` or `gstack`.
The whole file is the prompt: the user pastes it into a new session. Sections:

1. Files to read first: paths to the greenfield documents and ADRs.
2. Settled decisions and non-goals: the next tool must not re-ask them.
3. Tasks: the milestone's `T-M<m>-<n>` items with their `done-when:`, written
   as `- T-M1-1: <task>; ...` (not the bold item-line format, which the
   checker reserves for the source documents).
4. Starting point:
   - superpowers: design is approved, so begin at `writing-plans` using the
     tasks above; do not repeat brainstorming.
   - gstack: the plan is approved, so begin at `/autoplan`; then build and use
     `/review`, `/qa` and `/gstack-ship`.
5. Rules: never edit `vision.md`, `roadmap.md` or `architecture.md`; scope
   changes go through `greenfield-change`; a task is `done` only when its
   `done-when:` passes; run the `check` command from `scaffold.md` if present.

Keep `status: draft` until explicit approval, then `status: approved`. When
the plan changes (`greenfield-change`) or the milestone advances, write a new
version of the file (`version` +1, Changelog entry); never leave a stale prompt
marked approved.

## Checklist

- [ ] The prompt names every document it depends on by path and lists every non-dropped task of the milestone.
- [ ] Dropped items and non-goals are stated as out of scope.
- [ ] The starting point matches the target and does not repeat approved stages.
- [ ] No secrets, credentials or local absolute paths appear in the prompt.
- [ ] Approval was explicit before `status: approved`.
- [ ] `python3 ../using-greenfield/scripts/check_artifacts.py docs/greenfield` reports 0 problems (script path is relative to this skill's directory; run it against the project's artifacts).
