#!/usr/bin/env python3
"""Validate that every skills/<name>/ is a well-formed greenfield-kit skill.

Rules: SKILL.md exists; frontmatter has `name` (equal to the directory name,
`using-greenfield` or `greenfield-<word>`) and a non-empty `description`;
every skills/<name>/templates/*.md has `version` and `status` frontmatter.
Zero dependencies; emits GitHub annotations.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "using-greenfield" / "scripts"))
from frontmatter import parse_frontmatter  # noqa: E402

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ALLOWED_RE = re.compile(r"^(using-greenfield|greenfield(-[a-z0-9]+)+)$")




def validate(skills_dir):
    errors = []
    for d in sorted(p for p in Path(skills_dir).iterdir() if p.is_dir()):
        md = d / "SKILL.md"
        if not md.is_file():
            errors.append((d, "missing SKILL.md"))
            continue
        fm = parse_frontmatter(md.read_text(encoding="utf-8"))
        if fm is None:
            errors.append((md, "missing or unterminated frontmatter"))
            continue
        name = fm.get("name", "")
        if not name:
            errors.append((md, "frontmatter `name` is missing"))
        elif not NAME_RE.match(name):
            errors.append((md, f"`name` {name!r} must be lowercase-hyphenated"))
        elif name != d.name:
            errors.append((md, f"`name` {name!r} does not match directory {d.name!r}"))
        elif not ALLOWED_RE.match(name):
            errors.append((md, f"`name` {name!r} is not allowed: use using-greenfield or greenfield-<words>"))
        if not fm.get("description"):
            errors.append((md, "frontmatter `description` is missing or empty"))
        for tpl in sorted((d / "templates").glob("*.md")) if (d / "templates").is_dir() else []:
            tfm = parse_frontmatter(tpl.read_text(encoding="utf-8"))
            if tfm is None:
                errors.append((tpl, "template is missing frontmatter"))
                continue
            for key in ("version", "status"):
                if not tfm.get(key):
                    errors.append((tpl, f"template frontmatter `{key}` is missing"))
    return errors


def main(argv):
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1] / "skills"
    errors = validate(root)
    for path, msg in errors:
        print(f"::error file={path}::{msg}")
    print(f"{len(errors)} problem(s) found")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
