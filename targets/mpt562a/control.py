#!/usr/bin/env python3
"""Control: 20,000 random 27-letter numeral-style involutions (12 disjoint swaps + 3 fixed points)
against Byzantine 9+9+9 numeral reversal. Scored with lang/lm.py (el-phonetic)."""
import pathlib, random, sys
sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1]))
from lang import lm
M = lm.load("el-phonetic")
LINES = [l.split()[1:] for l in (H / "cipher.txt").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#"))
UNITS = "αβγδεϛζηθικλμνξοπϙρστυφχψωϡ"
NUMS = set("ϛϙϡ")

def score(k):
    raw = " ".join("".join(" " if c == "/" else k[c] for c in l) for l in LINES)
    pen = 6.0 * sum(1 for c in raw if c in NUMS)
    n = lm.norm(raw, "greek", spaces=True)
    if not n:
        return -20.0
    return (M.per_char(n) * len(n) - pen) / (len(n) + sum(1 for c in raw if c in NUMS))

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    r = random.Random(562)
    base = score(KEY)
    better = 0
    seen = []
    for _ in range(n):
        p = list(UNITS)
        r.shuffle(p)
        k = {c: c for c in UNITS}
        for a, b in zip(p[:12], p[12:24]):
            k[a], k[b] = b, a
        s = score(k)
        better += s >= base
        seen.append(s)
    seen.sort()
    print("key: %.3f per letter; random involutions: median %.3f, best %.3f; as good or better: %d of %d" % (
        base, seen[n // 2], seen[-1], better, n))
