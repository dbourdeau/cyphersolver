#!/usr/bin/env python3
"""Caraveo to Calles, Durango no. 19, 27 January 1925, with the key word PALA. Run: python3 targets/caraveo1925/decrypt.py"""
import pathlib
A = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"          # A = 1 ... Z = 27 (0 also gives Z)
OFFSET = [A.index(c) + 2 for c in "PALA"]  # 18 2 13 2: rank of the key letter + 1
HERE = pathlib.Path(__file__).resolve().parent

def decrypt():
    # one line per run of figures; the key starts again at P with each run
    return [''.join(A[(OFFSET[i % 4] - int(n) - 1) % 27] for i, n in enumerate(line.split()))
            for line in (HERE / "transcription.txt").read_text().splitlines()]

if __name__ == "__main__":
    print("\n".join(decrypt()))
