#!/usr/bin/env python3
"""Mechanical decoder for asfalt1946: strip 1 leading and 1 trailing dummy digit (raw[1:-1]).

Usage:
    python3 decode.py          # print decoded table
    python3 decode.py --check  # verify decryption.txt matches mechanical decode verbatim
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def decode_cell(raw):
    if "?" in raw or len(raw) < 3:
        return "[...]"
    return raw[1:-1]


def build_lines():
    out = [
        "# Mechanical decode of transcription.txt under key.tsv rule strip_1_1: true_value = raw_figure[1:-1]",
        "cell_id\traw\tdecoded",
    ]
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            cid, raw = s.split("\t")
            out.append(f"{cid}\t{raw}\t{decode_cell(raw)}")
    return "\n".join(out) + "\n"


def main():
    produced = build_lines()
    if "--check" in sys.argv:
        expected_path = os.path.join(HERE, "decryption.txt")
        with open(expected_path, encoding="utf-8") as fh:
            expected = fh.read()
        if produced != expected:
            sys.exit("MISMATCH: decryption.txt does not match mechanical decode of transcription.txt")
        n_total = sum(1 for l in produced.splitlines() if l and not l.startswith("#") and not l.startswith("cell_id\t"))
        n_open = sum(1 for l in produced.splitlines() if l.endswith("\t[...]"))
        print(f"OK: decryption.txt matches mechanical strip(1,1) verbatim ({n_total - n_open}/{n_total} decoded, {n_open} illegible).")
        return
    sys.stdout.write(produced)


if __name__ == "__main__":
    main()
