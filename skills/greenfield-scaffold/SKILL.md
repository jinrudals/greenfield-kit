---
name: greenfield-scaffold
description: >
  Use to decide the repository layout and toolchain of a greenfield project
  from its approved architecture, and to create the minimal skeleton: source
  and test layout, package manager, formatter/linter/test runner, one runnable
  command. Triggers: "scaffold", "project layout", "repo structure", "set up
  the toolchain", "init the project". Fifth stage of greenfield-kit. Produces
  docs/greenfield/scaffold.md.
---

# greenfield-scaffold

Produce `docs/greenfield/scaffold.md` and, after approval, the skeleton it
describes. Follow the shared interview rules in `using-greenfield`.

## Inputs

`architecture.md` with `status: approved` (and the ADRs it lists). If it is
missing or `draft`, offer to run `greenfield-architecture` first; do not
proceed without it. Read `todo/M1.md` if present to size the skeleton for M1.

## Interview

1. Confirm the language/runtime and deployment target from the ADRs; ask only
   about what the ADRs leave open.
2. Propose a directory layout (source, tests, docs, scripts) and a toolchain:
   package/dependency manager, formatter, linter, type checker, test runner.
   Give 2-3 options for each real choice with a recommendation; the user
   chooses.
3. Agree the three commands that every later stage relies on: `setup`,
   `check` (format + lint + tests) and `run`. Each has an expected result.
4. Ask which version-control conventions apply (branch naming, commit style).

Read the result back (stated vs assumed) and ask for corrections.

## Output

- `docs/greenfield/scaffold.md` from `templates/scaffold.md` with
  `inputs: [architecture]`. Keep `status: draft` until explicit approval, then
  `status: approved`.
- Only after approval, create the skeleton: directories, tool configuration,
  one trivial passing test and the three commands. Create no feature code.
  Show the user the file list before writing and run `check` once to confirm
  it passes on the empty skeleton.

## Checklist

- [ ] Every toolchain choice shows 2-3 options and a stated reason, or cites an ADR.
- [ ] `setup`, `check` and `run` are defined and `check` passes on the skeleton.
- [ ] No feature code was added; the skeleton matches the approved layout.
- [ ] Approval was explicit before `status: approved` and before creating files.
- [ ] `python3 ../using-greenfield/scripts/check_artifacts.py docs/greenfield` reports 0 problems (script path is relative to this skill's directory; run it against the project's artifacts).
