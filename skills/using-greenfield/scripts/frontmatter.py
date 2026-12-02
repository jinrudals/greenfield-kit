"""Shared frontmatter parser (zero dependencies)."""
import re

BLOCK_SCALARS = (">", "|", ">-", "|-", ">+", "|+")


def parse_frontmatter(text):
    """Return top-level key -> value, supporting plain and folded/literal scalars."""
    lines = text.lstrip("\ufeff").splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None
    fields, key, buf = {}, None, []

    def flush():
        if key is not None:
            fields[key] = " ".join(p.strip() for p in buf if p.strip())

    for line in lines[1:end]:
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m and not line.startswith((" ", "\t")):
            flush()
            key, val = m.group(1), m.group(2).strip()
            buf = [] if val in BLOCK_SCALARS else [val.strip("\"'")]
        elif key is not None:
            buf.append(line)
    flush()
    return fields
