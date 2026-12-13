#!/usr/bin/env python3
"""Finalize new run evidence without overwriting an existing manifest."""
import hashlib
import json
import os
from pathlib import Path
import re
import sys

MANIFEST = "SHA256SUMS.txt"
OUTCOME = "finalization.json"
REQUIRED = {
    "build": ["build.log", "build.metrics", "build-artifacts.sha256"],
    "tests": ["initial.log", "initial.metrics", "outcome.txt", "regression.log",
              "regression.metrics", "regression.xml"],
    "sitl": ["console.log", "summary.json", "telemetry.ulg"],
}

def inventory(root):
    files = {}
    for p in sorted(root.rglob("*")):
        if p.is_symlink():
            raise ValueError("Symlink in evidence")
        if p.is_dir():
            continue
        name = p.relative_to(root).as_posix()
        if not p.is_file() or not re.fullmatch(r"[A-Za-z0-9_./-]+", name):
            raise ValueError("Unsupported evidence entry")
        if name == MANIFEST:
            continue
        with p.open("rb") as f:
            files[name] = hashlib.file_digest(f, "sha256").hexdigest()
    return files

def verify(root):
    p = root / MANIFEST
    if p.is_symlink() or not p.is_file():
        raise ValueError("Missing or invalid manifest")
    expected = {}
    for line in p.read_text().splitlines():
        m = re.fullmatch(r"([a-f0-9]{64})  ([A-Za-z0-9_./-]+)", line)
        if not m or m[2] in expected:
            raise ValueError("Invalid manifest entry")
        expected[m[2]] = m[1]
    if not expected or expected != inventory(root):
        raise ValueError("Evidence inventory or digest mismatch")
    return len(expected)

def create(path, content):
    with path.open("x") as f:
        f.write(content)

def finalize(root, kind, rc):
    if root.is_symlink() or not root.is_dir() or kind not in REQUIRED:
        raise ValueError("Invalid run")
    for name in (MANIFEST, OUTCOME):
        if os.path.lexists(root / name):
            raise ValueError("Refusing to overwrite existing finalization")
    files = inventory(root)
    required = ["source-commit.txt", "submodules.txt"] + REQUIRED[kind]
    missing = [p for p in required if p not in files or not (root/p).stat().st_size]
    result = rc if rc else (1 if missing else 0)
    create(root / OUTCOME, json.dumps({
        "kind": kind, "execution_exit_code": rc,
        "effective_exit_code": result, "missing_or_empty_required": missing
    }, indent=2) + "\n")
    files = inventory(root)
    create(root / MANIFEST, "".join(f"{h}  {n}\n" for n,h in sorted(files.items())))
    print(f"Evidence verified: {verify(root)} files; effective exit {result}")
    return result

if __name__ == "__main__":
    os.umask(0o077)
    try:
        if len(sys.argv) == 3 and sys.argv[1] == "verify":
            print(f"PASS: {verify(Path(sys.argv[2]))} evidence records")
        elif len(sys.argv) == 4:
            sys.exit(finalize(Path(sys.argv[1]), sys.argv[2], int(sys.argv[3])))
        else:
            raise ValueError("Usage: finalize_evidence.py RUN KIND EXIT_CODE | verify RUN")
    except (OSError, ValueError) as exc:
        print(f"Evidence finalization failed: {exc}", file=sys.stderr)
        sys.exit(1)
