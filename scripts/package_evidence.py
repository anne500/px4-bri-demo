"""Package six frozen December 12 runs privately, without editing originals."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tarfile
import tempfile

RUNS = {
    "build-20261212T234310Z-Tv2b55": 5,
    "tests-20261212T234551Z-k8aW3h": 16,
    "concurrency-20261213T004508Z-fGv2lJ": 35,
    "partitioned-20261213T040401Z-Ax03WO": 23,
    "sitl-20261213T045742Z-ihcOOz": 5,
    "sitl-20261213T050736Z-djNrIg": 5,
}
PIN = "935addf1d6bec6e955b155494a52e7eb4b750eb3"

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def inventory(directory, expected):
    entries = {}
    for line in (directory / "SHA256SUMS.txt").read_text().splitlines():
        match = re.fullmatch(r"([0-9a-f]{64}) [ *](.+)", line)
        if not match:
            raise ValueError("Malformed checksum entry")
        h, name = match.groups()
        rel = PurePosixPath(name)
        if rel.is_absolute() or ".." in rel.parts or str(rel) == ".":
            raise ValueError("Unsafe manifest path")
        name = str(rel)
        if name in entries or name == "SHA256SUMS.txt":
            raise ValueError("Duplicate or recursive manifest entry")
        entries[name] = h
    actual = set()
    for p in directory.rglob("*"):
        if p.is_symlink() or not (p.is_file() or p.is_dir()):
            raise ValueError("Unexpected filesystem object")
        if p.is_file():
            actual.add(p.relative_to(directory).as_posix())
    if actual != set(entries) | {"SHA256SUMS.txt"} or len(entries) != expected:
        raise ValueError("Manifest coverage/count mismatch: " + directory.name)
    for name, h in entries.items():
        if digest(directory / name) != h:
            raise ValueError("Checksum mismatch: " + name)
    if (directory / "source-commit.txt").read_text().strip() != PIN:
        raise ValueError("Source revision mismatch")
    entries["SHA256SUMS.txt"] = digest(directory / "SHA256SUMS.txt")
    return entries

def main():
    root = Path(__file__).resolve().parents[1]
    out = Path(sys.argv[1]).expanduser().resolve()
    if out == root or root in out.parents:
        raise ValueError("Private archive must be outside repository")
    out.mkdir(parents=True, exist_ok=True)
    archive = out / "px4-automation-evidence-20261212-private.tar.gz"
    checksum = archive.with_name(archive.name + ".sha256")
    if archive.exists() or checksum.exists():
        raise FileExistsError("Refusing to overwrite an existing package")
    entries = {}
    for name, count in RUNS.items():
        directory = root / "runs" / name
        if directory.is_symlink():
            raise ValueError("Symlinked run directory")
        for rel, h in inventory(directory, count).items():
            entries["runs/" + name + "/" + rel] = h
        print(f"PASS {name}: {count} files")
    meta = {"classification": "PRIVATE; publication review required",
            "source_commit": PIN,
            "packaging_repository_commit": subprocess.check_output(
                ["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip(),
            "run_counts": RUNS, "payload_count": sum(RUNS.values()),
            "manifest_count": len(RUNS), "sha256": entries}
    import io
    fd, tmp = tempfile.mkstemp(prefix=".px4-package-", dir=out)
    os.close(fd)
    tmp = Path(tmp)
    try:
        with tarfile.open(tmp, "w:gz") as tar:
            for name in sorted(entries):
                tar.add(root / name, arcname=name, recursive=False)
            payload = (json.dumps(meta, indent=2, sort_keys=True) + "\n").encode()
            info = tarfile.TarInfo("PACKAGE_MANIFEST.json")
            info.size = len(payload)
            info.mode = 0o600
            tar.addfile(info, io.BytesIO(payload))
        with tarfile.open(tmp, "r:gz") as tar:
            names = tar.getnames()
            if len(names) != len(set(names)) or set(names) != set(entries) | {"PACKAGE_MANIFEST.json"}:
                raise ValueError("Archive membership mismatch")
            for member in tar:
                if not member.isfile():
                    raise ValueError("Nonregular archive member")
                with tar.extractfile(member) as f:
                    if member.name == "PACKAGE_MANIFEST.json":
                        if json.load(f) != meta:
                            raise ValueError("Archived metadata mismatch")
                    elif hashlib.file_digest(f, "sha256").hexdigest() != entries[member.name]:
                        raise ValueError("Archived checksum mismatch")
        h = digest(tmp)
        os.link(tmp, archive)
        with checksum.open("x") as f:
            f.write(h + "  " + archive.name + "\n")
        print(json.dumps({"status":"PASS", "payload_files":89, "run_manifests":6,
                          "archive_members":96, "bytes":archive.stat().st_size,
                          "sha256":h, "archive":str(archive)}, indent=2))
    finally:
        tmp.unlink(missing_ok=True)

if __name__ == "__main__":
    main()
