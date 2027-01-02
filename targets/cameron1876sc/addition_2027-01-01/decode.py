#!/usr/bin/env python3
"""Apply the existing key (../addition_2026-12-31/key.tsv, forward direction) to transcription.txt.

    python3 decode.py           prints the key output
    python3 decode.py --check   compares it with decryption.txt and the letter count with the "76 Paid" on the blank
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
KEY = HERE.parent / "addition_2026-12-31" / "key.tsv"
DOC = "chamberlain-1876-12-05-patterson"
PAID = 76


def load_key():
    rows = [l.split("\t") for l in KEY.read_text(encoding="utf-8").splitlines() if l and not l.startswith(("#", "cipher\t"))]
    return {r[0]: r[1] for r in rows}


def body(name):
    return [l.strip() for l in (HERE / name).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def decode(line, table):
    return "".join(table.get(ch, "?") if ch.isalpha() else ch for ch in line)


def main():
    lines = body("transcription.txt")
    out = [decode(l, load_key()) for l in lines]
    if "--check" in sys.argv:
        letters = sum(c.isalpha() for l in lines for c in l)
        words = sum(len(l.split()) for l in lines)
        assert out == body("decryption.txt"), out
        assert letters == PAID, letters
        print(f"PASS: {words} cipher words, {letters} cipher letters reproduced; letter count equals the operator's {PAID} Paid")
    else:
        print("\n".join(out))


if __name__ == "__main__":
    main()
