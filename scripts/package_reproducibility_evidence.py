"""Package eight reproducibility and finalization runs privately, without editing originals."""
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
    "clean-build-20261213T060837Z-HJAhFL": 11,
    "clean-build-20261213T062645Z-7V62ns": 19,
    "tests-20261213T063442Z-11gmfr": 12,
    "sitl-20261213T065355Z-NYDtAn": 5,
    "build-20261213T070716Z-Qw5cjg": 6,
    "tests-20261213T070947Z-XNzYjM": 14,
    "tests-20261213T071542Z-x6a5rh": 14,
    "sitl-20261213T072304Z-6WBt0l": 6,
}
PIN = "935addf1d6bec6e955b155494a52e7eb4b750eb3"

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def inventory(directory, expected):
    entries = {}
    manifest = directory / "SHA256SUMS.txt"
    if manifest.is_symlink() or not manifest.is_file():
        raise ValueError("Missing or unsafe manifest")
    for line in manifest.read_text().splitlines():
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
    os.umask(0o077)
    root = Path(__file__).resolve().parents[1]
    out = Path(sys.argv[1]).expanduser().resolve()
    if out == root or root in out.parents:
        raise ValueError("Private archive must be outside repository")
    out.mkdir(parents=True, exist_ok=True, mode=0o700)
    archive = out / "px4-reproducibility-evidence-20261212-private.tar.gz"
    checksum = archive.with_name(archive.name + ".sha256")
    if os.path.lexists(archive) or os.path.lexists(checksum):
        raise FileExistsError("Refusing to overwrite an existing package")
    entries = {}
    for name, count in RUNS.items():
        directory = root / "runs" / name
        if directory.is_symlink() or directory.parent.is_symlink():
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
        print(json.dumps({"status":"PASS", "payload_files":sum(RUNS.values()), "run_manifests":len(RUNS),
                          "archive_members":len(entries)+1, "bytes":archive.stat().st_size,
                          "sha256":h, "archive":str(archive)}, indent=2))
    finally:
        tmp.unlink(missing_ok=True)

if __name__ == "__main__":
    main()
