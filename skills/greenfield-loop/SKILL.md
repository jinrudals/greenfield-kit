---
name: greenfield-loop
description: >
  Use to define how an agent works through a milestone's todo list
  autonomously and safely: loop steps, exit conditions, budgets, checkpoints
  and escalation rules, derived from the approved todo list and harness.
  Triggers: "agent loop", "autonomous run", "work through the todo list",
  "exit conditions", "budget", "checkpoints". Seventh stage of greenfield-kit.
  Produces docs/greenfield/loop.md.
---

# greenfield-loop

Produce `docs/greenfield/loop.md`, a run configuration an agent (or a loop
runner) follows. This skill defines the loop; it does not execute it. Follow
the shared interview rules in `using-greenfield`.

## Inputs

`harness.md` with `status: approved`, and the current milestone's
`todo/M<n>.md` with `status: approved`. If either is missing or `draft`, offer
to run the earlier stage first; do not proceed without them.

## Interview

1. Confirm the milestone the loop runs on and the unit of work (one todo
   task per iteration unless the user says otherwise).
2. Agree the iteration steps: pick the next `pending` task whose `deps:` are
   `done`, implement it, run `check`, run the task's `done-when:` command,
   record the result, set the status.
3. Agree exit conditions, each verifiable: all tasks `done`/`dropped`
   (success); a task fails `check` or `done-when:` more than N times
   (escalate); budget exhausted; a task needs a decision not in the ADRs
   (escalate).
4. Agree budgets: maximum iterations, wall-clock time, and cost, with a number
   for each. Ask for the number; do not invent one.
5. Agree checkpoints: when the loop stops for human review (for example after
   each task, each ADR-affecting change, or before touching shared
   infrastructure) and what it reports there.
6. Agree what the loop may never do on its own: change `vision.md`,
   `roadmap.md` or `architecture.md` (that is `greenfield-change`), skip
   failing checks, or mark a task `done` without its `done-when:` passing.

Read the result back (stated vs assumed) and ask for corrections.

## Output

`docs/greenfield/loop.md` from `templates/loop.md` with
`inputs: [harness]`. Keep `status: draft` until explicit approval, then
`status: approved`. A scope change reported during a run goes to
`greenfield-change`, after which the loop configuration is re-read.

## Checklist

- [ ] Every exit condition is checkable by a command or a recorded status, not a feeling.
- [ ] Budgets have concrete numbers supplied by the user.
- [ ] At least one checkpoint and one escalation rule exist.
- [ ] The "never" list includes planning-document changes and unverified `done`.
- [ ] Approval was explicit before `status: approved`.
- [ ] `python3 ../using-greenfield/scripts/check_artifacts.py docs/greenfield` reports 0 problems (script path is relative to this skill's directory; run it against the project's artifacts).
