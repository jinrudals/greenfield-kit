# Contributing

## Workflow

- Branch from `main`; never commit directly to it. Use one small PR per concern.
- Before opening a PR run both checks (CI runs the same):

  ```
  python3 scripts/validate_skills.py
  python3 -m unittest discover -s tests
  ```

## Changing a skill

- Each skill lives in `skills/<name>/SKILL.md` with `name` and `description`
  frontmatter; templates go in `skills/<name>/templates/`.
- Keep the shared interview rules and artifact format in
  `skills/using-greenfield/SKILL.md`; other skills reference them instead of
  repeating them.
- After changing a skill, walk through the checklist at the bottom of
  `using-greenfield/SKILL.md` against `examples/cli-notes/`.
- If artifact formats change, update `check_artifacts.py`, the examples and
  the tests together.

## Releases

Update `CHANGELOG.md` and the `version` in `.claude-plugin/plugin.json` in the
same PR.
