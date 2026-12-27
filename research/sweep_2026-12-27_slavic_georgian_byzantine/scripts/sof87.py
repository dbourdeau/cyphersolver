"""NLR Sof. 87, f. 387 (Butskikh 2024, V.29): what about 25 signs can and cannot show.

Usage: python scripts/sof87.py CORPUS_DIR   (corpus as in tolerant.py)
1. Free solving is pointless at this length: count the passages of ordinary Slavonic with the same pattern of repeated signs.
2. Signs read by shape with the alphabet of the Vatican Psalter (Butskikh p. 78); chance of the ending of the scribe's name.
"""
import random
import sys

import tolerant as T

sys.stdout.reconfigure(encoding="utf8")
# Sign names describe the redrawing. "c", "bar" and so on are single strokes; "s-hook" is the long s-shaped stroke.
G1 = "c Y-long bar c backslash bar p h-hook lambda-rev B-open H y-feet loop loop".split()
G2 = "w-dots w s-hook > triangle-bar q-bar spiral-n half-H bar c alpha h-hook w s-hook spiral-n".split()
VAT = {"c": "с", "bar": "и", "backslash": "я", "p": "п", "w": "о", "s-hook": "в", ">": "ь", "triangle-bar": "ф", "half-H": "ю", "lambda-rev": "х"}


def pat(x):
    d = {}
    return tuple(d.setdefault(a, len(d)) for a in x)


t, held = T.corpus(sys.argv[1])
t = t[: len(t) - 25 * len(T.norm(T.FORM))]
for name, g in (("group 1", G1), ("group 2", G2), ("both, run together", G1 + G2)):
    p, n = pat(g), len(g)
    hits = [t[i:i + n] for i in range(len(t) - n) if pat(t[i:i + n]) == p]
    print(f"{name}: {n} signs, {len(set(g))} kinds, passages with exactly this pattern in {len(t)} letters: {len(hits)}", hits[:4])
print("shape reading:", " ".join(VAT.get(a, "?") for a in G1), "/", " ".join(VAT.get(a, "?") for a in G2))
rng = random.Random(2)
v = [VAT.get(a, "?") for a in G1 + G2]
for label, unit in (("w and s-hook as two signs", None), ("w and s-hook as one joined sign", 1)):
    base = [VAT.get(a, "?") for a in G2]
    if unit:
        base = "|".join(base).replace("о|в", "ов").split("|")
    m = 0
    for _ in range(200000):
        rng.shuffle(base)
        m += "овь" in "".join(base)
    print(f"group 2 shuffled, {label}: 'овъ' appears in {m / 2000:.1f}% of orders")

# 3. Names test. Only signs that look like ordinary or Vatican-Psalter letters are fixed: alpha = а, w = о (omega), s-hook = в, p = п.
# Every other sign may be any letter, but always the same one, and two signs may not share a letter with a fixed one.
# A name "fits" when it agrees at some place where at least three fixed signs fall. How many of all names do that?
import glob
import os
FIX = {"alpha": "а", "w": "о", "s-hook": "в", "p": "п"}
# The two strokes before alpha are taken as one letter (И without its crossbar) in the second form of group 2.
G2b = "w-dots w s-hook > triangle-bar q-bar spiral-n half-H two-bars alpha h-hook w s-hook spiral-n".split()


def fits(name, g, need=3):
    for i in range(len(g) - len(name) + 1):
        d, k = dict(FIX), 0
        for a, b in zip(g[i:], name):
            if a in FIX:
                k += 1
            if d.setdefault(a, b) != b:
                break
        else:
            if k >= need:
                yield i


names = set()
for f in glob.glob(os.path.join(sys.argv[1], "*.conll")):
    for l in open(f, encoding="utf8", errors="ignore"):
        c = l.split("\t")
        if len(c) > 4 and "Ne" in (c[3], c[4]):
            names |= {T.norm(c[1]), T.norm(c[2])}
names = sorted(n for n in names if 5 <= len(n) <= 14)
for label, g in (("group 1", G1), ("group 2", G2), ("group 2, two strokes = one letter", G2b)):
    ok = [n for n in names if any(True for _ in fits(n, g))]
    print(f"{label}: {len(ok)} of {len(names)} name forms fit:", ok[:40])
    m, both = 0, 0
    for _ in range(20000):
        q = g[:]
        rng.shuffle(q)
        m += any(any(True for _ in fits(n, q)) for n in ("иаковь", "яковь", "иаков", "яковишко"))
    print(f"   shuffled orders where a form of the scribe's name fits: {m / 200:.2f}%")
CRIBS = "иаковь яковишко евфимии евфимию евфимьи архиепископь архиепископу новгородскии многогрешныи рабь божии господи помози аминь слава писаль писахь владыце грешныи".split()
for c in CRIBS:
    r = [(l, i) for l, g in (("G1", G1), ("G2", G2), ("G2b", G2b)) for i in fits(c, g, 0)]
    print("  crib", c, "places without contradiction (any overlap):", r)
