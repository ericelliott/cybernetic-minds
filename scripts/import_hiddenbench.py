#!/usr/bin/env python3
"""Recover original analysis files verbatim from the archived supplements."""
import hashlib
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
ARCHIVES = [
    ("5cd43eca4935612856d2ece5a913732d4887c8fc1f03bf58e545f9bafa679cf4", "coverage", ""),
    ("9e0ec9cc203470b6ed4e0c75ec2ffead06f38b8fe8d950942d3337a2cdd32591", "vote-information", "hiddenbench_information/"),
]

def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: import_hiddenbench.py COVERAGE.zip VOTES.zip")
    planned = []
    for filename, (expected, folder, prefix) in zip(sys.argv[1:], ARCHIVES):
        archive = Path(filename)
        if hashlib.sha256(archive.read_bytes()).hexdigest() != expected:
            raise SystemExit(f"Unexpected archive hash: {archive}")
        with zipfile.ZipFile(archive) as z:
            for entry in z.infolist():
                if entry.is_dir():
                    continue
                if not entry.filename.startswith(prefix):
                    raise ValueError(entry.filename)
                relative = PurePosixPath(entry.filename[len(prefix):])
                if relative.is_absolute() or ".." in relative.parts or not relative.name:
                    raise ValueError(entry.filename)
                destination = ROOT / "research" / "hiddenbench" / folder / relative
                if destination.exists() and destination.read_bytes() != z.read(entry):
                    raise FileExistsError(destination)
                planned.append((destination, z.read(entry)))
    for destination, content in planned:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(content)
    print(f"Recovered {len(planned)} original files.")

if __name__ == "__main__":
    main()
