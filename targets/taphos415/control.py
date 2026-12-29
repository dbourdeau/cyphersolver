#!/usr/bin/env python3
"""Control: 20,000 random 24-letter involutions (12 disjoint letter swaps) against 24-letter Greek Atbash.
Scored with the repository's shared letter model el-phonetic (lang/lm.py)."""
import pathlib, random, sys
sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1]))
from lang import lm
M = lm.load("el-phonetic")
LINES = [l.split()[1:] for l in (H / "cipher.txt").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#"))
UNITS = "αβγδεζηθικλμνξοπρστυφχψω"

def score(k):
    text = " ".join("".join(" " if c == "/" else k[c] for c in l) for l in LINES)
    n = lm.norm(text, "greek", spaces=True)
    return M.per_char(n)

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    r = random.Random(415)
    base = score(KEY)
    better = 0
    seen = []
    for _ in range(n):
        p = list(UNITS)
        r.shuffle(p)
        k = {}
        for a, b in zip(p[:12], p[12:24]):
            k[a], k[b] = b, a
        s = score(k)
        better += s >= base
        seen.append(s)
    seen.sort()
    print("key: %.3f per letter; random involutions: median %.3f, best %.3f; as good or better: %d of %d" % (
        base, seen[n // 2], seen[-1], better, n))
