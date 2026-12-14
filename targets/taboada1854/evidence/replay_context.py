#!/usr/bin/env python3
"""Reproduce the previous study’s separate tests and unchanged calendar check."""
import csv
from datetime import date
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent.parent
COLD = HERE / "frozen" / "cold"
EVIDENCE = HERE / "evidence"

def tsv(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def decode(line, key, unresolved="[?]"):
    return "".join(key.get(c, unresolved if c.isalnum() or c == "?" else c)
                   for c in line)


def check(expected, actual):
    assert actual == (EVIDENCE / expected).read_text(encoding="utf-8"), expected


def run_script(path, *args):
    return subprocess.check_output([sys.executable, "-IB", str(path), *args], text=True)


def main():
    key = {r["glyph"]: r["plain"] for r in tsv(HERE / "key.tsv")}
    reviewed = tsv(EVIDENCE / "reviewed_windows.tsv")
    check("V2_REPLAY.txt", "".join(
        f"{r['row']:>2} {r['window']:<18} {decode(r['cipher'], key)}\n"
        for r in reviewed
    ))
    lower = tsv(EVIDENCE / "LOWER_SPOT_CHECK.tsv")
    check("LOWER_REPLAY.tsv", "".join(
        "\t".join((r["row"], r["window"], decode(r["cipher"], key))) + "\n"
        for r in lower
    ))
    comparison = tsv(EVIDENCE / "COMPARISON_INPUT.tsv")
    reverse = {value: sign for sign, value in key.items()}
    assert len(reverse) == len(key)
    header = "trial\tsource\tinput\tf152 prediction\tcomparison\n"
    check("PRINTED_COMPARISON.tsv", header + "".join(
        "\t".join((r["trial"], r["source"], r["input"],
                   decode(r["input"], key if r["trial"] == "decipher" else reverse),
                   r["comparison"])) + "\n"
        for r in comparison
    ))
    check("INDEPENDENT_REPLAY.txt", run_script(COLD / "replay_independent.py"))
    check("V1_SCORE.txt", run_script(EVIDENCE / "score_v1.py"))
    check("V1_OUTSIDE_CRIB.txt", run_script(EVIDENCE / "score_v1.py", "--exclude-crib-tokens"))

    assert [date(1854, 7, day).weekday() for day in (15, 17, 18)] == [5, 0, 1]
    print(f"Both 9,999-permutation controls reproduced. {len(reviewed)} earlier windows, "
          f"{len(lower)} lower windows and {len(comparison)} printed comparisons reproduced.")
    print("July 15, 17 and 18 calendar check passes.")


if __name__ == "__main__":
    main()
