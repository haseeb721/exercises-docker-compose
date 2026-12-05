#!/usr/bin/env python3
"""Toggle the CSB project fixes in a COPY of the project.

Uncomments every block between '# FIX-START <tag>' and '# FIX-END
<tag>' (the fix becomes live code) and comments out every block
between '# FLAW-START <tag>' and '# FLAW-END <tag>' (the vulnerable
code is disabled). Run it on a COPY of the project, never on the
repository source:

    python3 apply_fixes.py /data/dev/csb-project-fixed

The markers themselves are left in place.
"""
import re
import sys
from pathlib import Path

FIX_START = re.compile(r"^(\s*)# FIX-START (\S+)\s*$")
FIX_END = re.compile(r"^(\s*)# FIX-END (\S+)\s*$")
FLAW_START = re.compile(r"^(\s*)# FLAW-START (\S+)\s*$")
FLAW_END = re.compile(r"^(\s*)# FLAW-END (\S+)\s*$")
UNCOMMENT = re.compile(r"^(\s*)# ?(.*)$")
COMMENT = re.compile(r"^(\s*)([^#\s].*)$")


def process(path):
    lines = path.read_text().splitlines(keepends=True)
    out = []
    mode = None  # None | "fix" | "flaw"
    changed = 0
    for line in lines:
        stripped = line.rstrip("\n")
        if FIX_START.match(stripped):
            mode = "fix"
            out.append(line)
            continue
        if FIX_END.match(stripped):
            mode = None
            out.append(line)
            continue
        if FLAW_START.match(stripped):
            mode = "flaw"
            out.append(line)
            continue
        if FLAW_END.match(stripped):
            mode = None
            out.append(line)
            continue
        if mode == "fix":
            m = UNCOMMENT.match(stripped)
            if m and stripped.strip():
                out.append(f"{m.group(1)}{m.group(2)}\n")
                changed += 1
                continue
        elif mode == "flaw":
            m = COMMENT.match(stripped)
            if m:
                out.append(f"{m.group(1)}# {m.group(2)}\n")
                changed += 1
                continue
        out.append(line)
    path.write_text("".join(out))
    return changed


def main():
    root = Path(sys.argv[1])
    total = 0
    for path in sorted(root.rglob("*.py")):
        total += process(path)
    print(f"applied fixes in {root}: {total} lines changed")


if __name__ == "__main__":
    main()
