"""Replay the deposited Sa projection per four-digit body group."""

import csv
from hashlib import sha256
import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
HISTORY = HERE / "verification" / "history-frozen"
CORRECTION = HERE / "verification" / "correction"
EXTENSION = HERE / "verification" / "extension"
PREVIOUS = HERE / "verification" / "previous"
ORIGINAL_CAPTURE = "inputs/pr1873_files.json"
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


def check_previous():
    for line in (PREVIOUS / "PACKAGE.sha256.txt").read_text(encoding="utf-8").splitlines():
        expected, name = line.split(maxsplit=1)
        # Preserve the old manifest verbatim and follow the new location of the frozen history.
        if name.startswith("verification/history/"):
            relative = name.removeprefix("verification/history/")
            if relative == ORIGINAL_CAPTURE:
                continue
            source = HISTORY / relative
        elif name.startswith("verification/"):
            source = HERE / name
        else:
            source = PREVIOUS / name
        if sha256(source.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Old stage digest differs for {name}")
    spec = importlib.util.spec_from_file_location("previous_derive", PREVIOUS / "derive.py")
    legacy = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(legacy)
    with TemporaryDirectory(prefix=".sa-previous-", dir=HERE) as temporary:
        legacy.HISTORY = Path(temporary) / "history"
        shutil.copytree(HISTORY, legacy.HISTORY)
        shutil.copyfile(CORRECTION / "pr1873_paris_extract.json", legacy.HISTORY / ORIGINAL_CAPTURE)
        for name, content in legacy.build_files().items():
            if content.encode("utf-8") != (PREVIOUS / name).read_bytes():
                raise ValueError(f"Old stage derivation differs for {name}")
    print("Previous stage derivation reproduces from the frozen inputs and scoped Paris extract.", flush=True)


def main():
    for layer in ("FREEZE", "VARIANT_FREEZE", "CONTEXT_FREEZE", "PARIS_FREEZE"):
        for line in (HISTORY / f"{layer}.sha256").read_text(encoding="utf-8").splitlines():
            expected, name = line.split(maxsplit=1)
            if layer == "PARIS_FREEZE" and name == ORIGINAL_CAPTURE:
                continue
            actual = sha256((HISTORY / name).read_bytes()).hexdigest()
            if actual != expected:
                raise ValueError(f"{layer}: digest differs for {name}")
    tests = {
        "replay.py": "REPLAY_RESULT.txt",
        "variant.py": "VARIANT_RESULT.txt",
        "context.py": "CONTEXT_RESULT.txt",
        "public_replay.py": "PUBLIC_RESULT.txt",
    }
    for script, expected in tests.items():
        output = subprocess.check_output([sys.executable, "-IB", str(HISTORY / script)])
        if output != (HISTORY / expected).read_bytes():
            raise ValueError(f"{expected} did not reproduce")
    check_previous()
    for line in (CORRECTION / "BLIND_ORIGINAL.sha256.txt").read_text(encoding="utf-8").splitlines():
        expected, name = line.split(maxsplit=1)
        if not name.startswith("../") and sha256((CORRECTION / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Blind transcript digest differs for {name}")
    sensitivity = subprocess.check_output([sys.executable, "-IB", str(HERE / "sensitivity.py")])
    if sensitivity != (CORRECTION / "SENSITIVITY_RESULT.txt").read_bytes():
        raise ValueError("Corrected 2199 sensitivity result did not reproduce")
    print("Hong sensitivity reproduces 3/22 on older digits and 4/22 on both corrected branches.", flush=True)
    subprocess.run([sys.executable, "-IB", str(HERE / "derive.py")], check=True)
    extension = subprocess.check_output([sys.executable, "-IB", str(HERE / "check_extension.py")])
    if extension != (EXTENSION / "RESULT.txt").read_bytes():
        raise ValueError("The Copenhagen and Shanghai offset results did not reproduce")
    print("Frozen historical tests, public-table comparison and both offset checks reproduce.")


if __name__ == "__main__":
    main()
