---
name: greenfield-harness
description: >
  Use to set up the guardrails that let coding agents work safely in a
  greenfield project: AGENTS.md, automated verification (tests, lint, CI),
  hooks, and project-level skills, derived from the approved scaffold and
  architecture. Triggers: "AGENTS.md", "agent guardrails", "harness", "set up
  CI for agents", "verification". Sixth stage of greenfield-kit. Produces
  docs/greenfield/harness.md.
---

# greenfield-harness

Produce `docs/greenfield/harness.md` and, after approval, the files it
describes. Follow the shared interview rules in `using-greenfield`.

## Inputs

`architecture.md` and `scaffold.md`, both with `status: approved`. If either is
missing or `draft`, offer to run the earlier stage first; do not proceed
without them. The `check` command from `scaffold.md` is the verification
baseline.

## Interview

1. Ask which agent products will work in the repo (so instructions go in the
   right files); do not assume one.
2. Propose the contents of `AGENTS.md`: the three commands from the scaffold,
   architecture boundaries from the ADRs, conventions, and what an agent must
   never do (for example commit to the default branch, edit generated files,
   skip `check`). The user edits and approves each rule.
3. Propose automated verification, 2-3 options where real choices exist:
   CI running `check`, secret scanning, required status checks, pre-commit
   hooks. Every rule that matters must be enforced by a command, not only
   written down.
4. Ask which repeatable procedures deserve a project skill (for example "add
   an ADR", "run a release"); list them, do not write them yet.

Read the result back (stated vs assumed) and ask for corrections.

## Output

- `docs/greenfield/harness.md` from `templates/harness.md` with
  `inputs: [architecture, scaffold]`. Keep `status: draft` until explicit
  approval, then `status: approved`.
- Only after approval, write `AGENTS.md`, CI/hook configuration and any agreed
  project skills. Show the file list first; run `check` afterwards and confirm
  CI configuration is valid for the chosen CI product.

## Checklist

- [ ] `AGENTS.md` rules each map to an enforcing command, or are marked advisory.
- [ ] `AGENTS.md` repeats no scaffold command differently; it points at the same `setup`/`check`/`run`.
- [ ] No secrets or credentials appear in any generated file.
- [ ] Approval was explicit before `status: approved` and before writing files.
- [ ] `python3 ../using-greenfield/scripts/check_artifacts.py docs/greenfield` reports 0 problems (script path is relative to this skill's directory; run it against the project's artifacts).
