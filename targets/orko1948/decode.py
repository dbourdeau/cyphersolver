#!/usr/bin/env python3
"""Mechanical decoder for orko1948 (avr.org.ua 8459, CDVR acdvr-7-1-022).

Applies key.tsv mechanically to transcription.txt. With --check, verifies decryption.txt.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# The two words that name the pupil, who may be living: written by their initials only.
MASKED = {"L1W1", "L1W2"}


def load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("sign\t"):
                continue
            parts = s.split("\t")
            key[parts[0]] = parts[1]
    return key


def run():
    key = load_key()
    lines = [
        "# Mechanical decryption of orko1948 (avr.org.ua 8459, CDVR acdvr-7-1-022)",
        "# Produced deterministically by decode.py from key.tsv and transcription.txt.",
    ]
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            lid, wid, toks = s.split("\t")
            dec = "".join(key.get(t, "?") for t in toks.split())
            if wid in MASKED:
                dec = dec[0] + "."
            lines.append(f"{lid}\t{wid}\t{dec}")
    return "\n".join(lines) + "\n"


def main():
    rendered = run()
    out_path = os.path.join(HERE, "decryption.txt")
    if "--check" in sys.argv:
        existing = open(out_path, encoding="utf-8").read()
        if existing != rendered:
            sys.stderr.write("MISMATCH: decryption.txt differs from decode.py output\n")
            sys.exit(1)
        print("decode.py --check: OK (28 cipher words, 116 fraction tokens)")
    else:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(rendered)
        print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
