#!/usr/bin/env python3
"""Control: 20,000 random injective letter assignments against the 27-letter Byzantine 9+9+9 key
for Sinai gr. 817 f. 210r, scored with the shared el-phonetic model (lang/lm.py)."""
import math, pathlib, random, sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1]))
from lang import lm

M = lm.load("el-phonetic")
LINES = [l.split()[1:] for l in (H / "cipher.txt").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#"))
PLAIN_ALPHA = list("αβγδεζηθικλμνξοπρστυφχψω")

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    syms = sorted({c for l in LINES for c in l if c != "/"})

    def score(k):
        text = " ".join("".join(" " if c == "/" else k[c] for c in l) for l in LINES)
        return M.per_char(lm.norm(text, "greek", spaces=True))

    base = score(KEY)
    rng = random.Random(817)
    seen = []
    better = 0
    for _ in range(n):
        p = PLAIN_ALPHA[:]
        rng.shuffle(p)
        rk = dict(zip(syms, p[: len(syms)]))
        s = score(rk)
        better += s >= base
        seen.append(s)
    mean = sum(seen) / n
    sd = math.sqrt(sum((x - mean) ** 2 for x in seen) / n)
    z = (base - mean) / sd
    seen.sort()
    print(
        f"key: {base:.3f}/char; random injections: mean {mean:.3f} (sd {sd:.3f}), "
        f"median {seen[n // 2]:.3f}, best {seen[-1]:.3f}; z = {z:+.2f}; as good or better: {better} of {n}"
    )
