#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mechanical decoder for pereyaslavy1945.

Reads key.tsv and transcription.txt, decrypts all 48 enciphered letter words
mechanically using the period-7 Gronsfeld date key [1, 2, 8, 1, 9, 4, 5],
marks the 4 disguised numbers in doc 28248 as proposed (not covered by the
letter key), and writes (or with --check verifies) decryption.txt.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_key():
    shifts = []
    alph33 = None
    alph32 = None
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("pos_mod_7\t"):
                continue
            parts = s.split("\t")
            shifts.append(int(parts[2]))
            alph33 = parts[4]
            alph32 = parts[5]
    return shifts, alph33, alph32


def decode_token(ct, off, mode, shifts, alph33, alph32):
    if mode == "num":
        return f"[proposed:{ct[2:-3]}]"
    alph = alph33 if mode == "33" else alph32
    n = len(alph)
    out = []
    for i, ch in enumerate(ct.lower()):
        if ch == "?":
            out.append("?")
        else:
            idx = alph.index(ch)
            out.append(alph[(idx - shifts[(i + off) % len(shifts)]) % n])
    return "".join(out)


def render_decryption():
    shifts, alph33, alph32 = load_key()
    lines = [
        "# Mechanical decryption of all 48 letter words in transcription.txt using key.tsv",
        "# (4 disguised numbers in doc 28248 are marked as proposed raw[2:-3] readings, not an established key rule)",
        "# Columns: span_id\tdoc_loc\tmode\tciphertext\tmechanical_plaintext",
    ]
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            sid, loc, off, mode, ct = s.split("\t")
            pt = decode_token(ct, int(off), mode, shifts, alph33, alph32)
            lines.append(f"{sid}\t{loc}\t{mode}\t{ct}\t{pt}")
    return "\n".join(lines) + "\n"


def main():
    text = render_decryption()
    out_path = os.path.join(HERE, "decryption.txt")
    if "--check" in sys.argv:
        with open(out_path, encoding="utf-8") as fh:
            existing = fh.read()
        if existing != text:
            sys.exit("MISMATCH: decryption.txt differs from decode.py output")
        print("OK: decryption.txt matches mechanical key.tsv decode (48 letter words + 4 proposed numbers).")
    else:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"Wrote {out_path} (52 tokens).")


if __name__ == "__main__":
    main()
