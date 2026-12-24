#!/usr/bin/env python3
"""PALA against the typed decipherment (PDF p. 12), with 200 random four-letter keys. Run: python3 targets/caraveo1925/verification/check_clear.py"""
import difflib, pathlib, random
HERE = pathlib.Path(__file__).resolve().parent
A = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
runs = [l.split() for l in (HERE.parent / "transcription.txt").read_text().splitlines()]
# the enciphered stretches, in order, as the decipherment of the time types them
clear = ("OPERAGALINDO CLERICALES REACCIONARIOS PRISIONEROS GALINDO DOSSACERDOTES RELIGIOSOS "
         "DETENIDOS AVERIGUARON NOMBRES CONFERENCIAS CELEBRADO NOCHE").split()

def accuracy(key):
    off = [A.index(c) + 2 for c in key]
    out = ["".join(A[(off[i % 4] - int(n) - 1) % 27] for i, n in enumerate(r)) for r in runs]
    same = sum(b.size for x, y in zip(out, clear) for b in difflib.SequenceMatcher(None, x, y, False).get_matching_blocks())
    return same / sum(map(len, clear))

rnd = random.Random(2412)
best = max(accuracy("".join(rnd.choice(A) for _ in range(4))) for _ in range(200))
print("letters %d, PALA %.4f, best of 200 random keys %.4f" % (sum(map(len, clear)), accuracy("PALA"), best))
