#!/usr/bin/env python3
"""Replay of Navojoa no. 47 and no. 11 with the key word LINA. Run: python3 targets/gaxiola1925/decrypt.py"""
import pathlib
A = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"          # A = 1 ... Z = 27
KEY = [A.index(c) + 1 for c in "LINA"]    # 12 9 14 1
HERE = pathlib.Path(__file__).resolve().parent

def groups(name):
    return [[int(x) for x in l.split()] for l in (HERE / name).read_text().splitlines()]

def usual(c, k):      # published by D. Bourdeau, 8 Dec 2026: offset (rank + 1) minus the group
    return A[(k + 1 - c - 1) % 27]

def turned(c, k):     # no. 47: the group plus (rank - 1)
    return A[(c + k - 1 - 1) % 27]

no11 = "".join(usual(c, KEY[i % 4]) for run in groups("no11_transcription.txt") for i, c in enumerate(run))
ct = sum(groups("transcription.txt"), [])
raw = "".join(turned(c, KEY[i % 4]) for i, c in enumerate(ct))
# a letter equal to the key letter of its column was left as its own number
fix = "".join("LINA"[i % 4] if c == KEY[i % 4] else r for i, (c, r) in enumerate(zip(ct, raw)))
if __name__ == "__main__":
    print("no. 47, usual direction :", "".join(usual(c, KEY[i % 4]) for i, c in enumerate(ct)))
    print("no. 47, turned direction:", raw)
    print("  key-letter rule       :", fix)
    print("no. 11, usual direction :", no11)
    print("agreement of no. 47 with no. 11, letters: raw %d/%d, with rule %d/%d" % (
        sum(a == b for a, b in zip(raw, no11)), len(ct), sum(a == b for a, b in zip(fix, no11)), len(ct)))
