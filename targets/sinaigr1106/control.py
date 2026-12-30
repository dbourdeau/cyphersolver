#!/usr/bin/env python3
"""Control: 20,000 random injective letter assignments against the 27-letter Byzantine 9+9+9 key
for Sinai gr. 1106 f. 189v, scored with the shared el-phonetic model (lang/lm.py)."""
import math, pathlib, random, sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1]))
from lang import lm

M = lm.load("el-phonetic")
LINES = [l.split()[1:] for l in (H / "cipher.txt").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#"))
PLAIN_ALPHA = list("αβγδεζηθικλμνξοπρστυφχψω")
SYMS = sorted({c for l in LINES for c in l if c not in ("/", "?")})


def score(k):
    if True:
        text = " ".join("".join(" " if c == "/" else k.get(c, "") for c in l if c != "?") for l in LINES)
    else:
        text = "".join("".join(k.get(c, "") for c in l if c not in ("/", "?")) for l in LINES)
    return M.per_char(lm.norm(text, "greek", spaces=True))


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    base = score(KEY)
    rng = random.Random(1106)
    seen = []
    better = 0
    for _ in range(n):
        p = PLAIN_ALPHA[:]
        rng.shuffle(p)
        rk = dict(zip(SYMS, p[: len(SYMS)]))
        s = score(rk)
        better += s >= base
        seen.append(s)
    mean = sum(seen) / n
    sd = math.sqrt(sum((x - mean) ** 2 for x in seen) / n)
    z = (base - mean) / sd
    seen.sort()
    print(
        f"sinaigr1106: key {base:.3f}/char; random injections: mean {mean:.3f} (sd {sd:.3f}), "
        f"median {seen[n // 2]:.3f}, best {seen[-1]:.3f}; z = {z:+.2f}; as good or better: {better} of {n}"
    )
