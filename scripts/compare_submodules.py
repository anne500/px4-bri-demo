#!/usr/bin/env python3
"""Compare initialized submodule identities, not local git-describe labels."""
import re
import sys
from pathlib import Path

def parse(text):
    result = {}
    for line in text.splitlines():
        match = re.fullmatch(r" ([0-9a-f]{40}) (.+?)(?: \(.*\))?", line)
        if not match:
            raise ValueError("Invalid or uninitialized submodule record: " + line)
        commit, path = match.groups()
        if path in result:
            raise ValueError("Duplicate submodule: " + path)
        result[path] = commit
    if not result:
        raise ValueError("Empty submodule manifest")
    return result

def compare(a, b):
    left, right = parse(a), parse(b)
    if left != right:
        raise ValueError("Submodule identity mismatch: " + ", ".join(
            p for p in sorted(left.keys() | right.keys()) if left.get(p) != right.get(p)))
    return len(left)

if __name__ == "__main__":
    try:
        count = compare(*(Path(p).read_text() for p in sys.argv[1:]))
        print(f"PASS: {count}/{count} submodule paths and commits match")
    except (ValueError, OSError, TypeError) as exc:
        sys.exit(str(exc))
