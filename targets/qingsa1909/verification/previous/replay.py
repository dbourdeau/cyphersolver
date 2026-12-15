"""Replay the strict Sa projection per four-digit body group."""

import csv
from hashlib import sha256
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
HISTORY = HERE / "verification" / "history"
LABEL = "2049"
# Each four-digit group carries one character. The replay tool's "cipher words"
# are code groups for this target, without any claim about lexical division.
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription_2049_body.txt", "reading": "reading_2049.txt"}


def mechanical():
    with (HERE / SOURCES["key"]).open(newline="", encoding="utf-8") as source:
        key = {row["code"]: row["char"] for row in csv.DictReader(source, delimiter="\t")}
    codes = [code for line in (HERE / SOURCES["transcription"]).read_text(encoding="utf-8").splitlines()
             if not line.startswith("#") for code in line.split()]
    return [(LABEL, [[(code, key.get(code))] for code in codes])]


def reading():
    return {LABEL: (HERE / SOURCES["reading"]).read_text(encoding="utf-8")}


def main():
    for layer in ("FREEZE", "VARIANT_FREEZE", "CONTEXT_FREEZE", "PARIS_FREEZE"):
        for line in (HISTORY / f"{layer}.sha256").read_text(encoding="utf-8").splitlines():
            expected, name = line.split(maxsplit=1)
            actual = sha256((HISTORY / name).read_bytes()).hexdigest()
            if actual != expected:
                raise ValueError(f"{layer}: digest differs for {name}")
    tests = {
        "replay.py": "REPLAY_RESULT.txt",
        "variant.py": "VARIANT_RESULT.txt",
        "context.py": "CONTEXT_RESULT.txt",
        "paris.py": "PARIS_RESULT.txt",
        "public_replay.py": "PUBLIC_RESULT.txt",
    }
    for script, expected in tests.items():
        output = subprocess.check_output([sys.executable, "-IB", str(HISTORY / script)])
        if output != (HISTORY / expected).read_bytes():
            raise ValueError(f"{expected} did not reproduce")
    subprocess.run([sys.executable, "-IB", str(HERE / "derive.py")], check=True)
    print("All four frozen prior tests and the public-table comparison reproduced.")


if __name__ == "__main__":
    main()
