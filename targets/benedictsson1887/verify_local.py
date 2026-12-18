"""Run the DB comparison from a read-only DB snapshot against this local candidate."""
import argparse
import hashlib
import importlib.util
import subprocess
import sys
from pathlib import Path

TARGET = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("db_tree", type=Path)
    args = parser.parse_args()
    replay = args.db_tree.resolve() / "docs/_replay.py"
    spec = importlib.util.spec_from_file_location("db_replay", replay)
    db = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(db)
    db.ROOT = str(TARGET.parent.parent)

    for entry in (TARGET / "INITIAL_SHA256SUMS").read_text().splitlines():
        checksum, name = entry.split(maxsplit=1)
        assert digest(TARGET / name) == checksum, name

    mechanical = subprocess.check_output([sys.executable, "-I", "-B", str(TARGET / "replay.py")])
    assert mechanical == (TARGET / "machine-reading.tsv").read_bytes()
    initial = db.run(TARGET.name, write=False)
    written = db.run(TARGET.name, write=True)
    assert initial == written
    summary, _ = written
    words = summary["words"]
    assert words["counted"] == 96 and words["exact"] == 91 and words["marked"] == 4 and words["unread"] == 1
    assert words["silent"] == words["dropped"] == words["added"] == 0
    assert summary["lines_without_reading"] == summary["reading_lines_without_transcription"] == []
    print("91 of 96 cipher word groups replay exactly. Four are bracketed and one is unread.")


if __name__ == "__main__":
    main()
