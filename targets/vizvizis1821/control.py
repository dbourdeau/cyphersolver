#!/usr/bin/env python3
"""Control: 20,000 random monoalphabetic permutations of the 23 attested cipher sign values against the 1818 Philiki Etaireia key.
Scored with the repository's shared Greek phonetic letter model el-phonetic (lang/lm.py)."""
import pathlib
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1]))
from lang import lm

M = lm.load("el-phonetic")
LINES = [l.split()[1:] for l in (H / "cipher.txt").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#"))
SIGNS = sorted(KEY.keys())
VALS = [KEY[s] for s in SIGNS]


def score(k):
    text = " ".join("".join(" " if c == "/" else k.get(c, "") for c in l) for l in LINES)
    n = lm.norm(text, "greek", spaces=True)
    return M.per_char(n)


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    r = random.Random(1821)
    base = score(KEY)
    better = 0
    seen = []
    for _ in range(n):
        p = list(VALS)
        r.shuffle(p)
        k = dict(zip(SIGNS, p))
        s = score(k)
        better += s >= base
        seen.append(s)
    seen.sort()
    print("key: %.3f per letter; random permutations: median %.3f, best %.3f; as good or better: %d of %d" % (
        base, seen[n // 2], seen[-1], better, n))
