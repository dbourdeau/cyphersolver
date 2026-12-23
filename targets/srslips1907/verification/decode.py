#!/usr/bin/env python3
"""Decode transcription.txt with the frozen key; one-time measure on the held-out slips; --show compares with the reading (amended key)."""
import json, re, sys, random, math, collections, pathlib
D = pathlib.Path(__file__).resolve().parent
K = json.load(open(D / "key-frozen.json"))["letters"]
AM = dict(K, **{"і": "ы", "N": "", "Z": "", ",": "ь", "'": "й"})   # amendments made after the measure
DEV = {"92", "93", "94", "96"}
rows = [l.rstrip("\n").split("|") for l in open(D.parent / "transcription.txt", encoding="utf8") if l[0].isdigit()]
def words(c):
    c = re.sub(r"\(c [^)]*\)", " ", c)
    return re.findall(r"[А-Яа-яіNZγβζω,']+", c)
def dec(w, k):
    w = w.strip(",") if w.endswith(",") else w
    out = ""
    for ch in w:
        if ch in "γβζω": continue
        out += k.get(ch, k.get(ch.lower(), "")) if ch in "NZ,'" or ch.lower() in k else ""
    return out
if "--show" in sys.argv:
    for r in rows: print(r[0], "|", " ".join(dec(w, AM) for w in words(r[1])), "|", r[2])
    sys.exit()
fold = lambda s: s.replace("ѣ", "е").replace("ё", "е").replace("і", "и").replace("ъ", "").replace("й", "и")
corpus = fold(" ".join(open(p, encoding="utf8", errors="ignore").read().lower() for p in sys.argv[1:]))
C = collections.Counter(); B = collections.Counter()
for w in re.findall(r"[а-я]{3,}", corpus):
    for i in range(len(w) - 2): C[w[i:i+3]] += 1; B[w[i:i+2]] += 1
held = [w for r in rows if r[0] not in DEV for w in words(r[1])]
def score(k):
    s = n = 0
    for w in held:
        t = fold(dec(w, k))
        if len(t) < 4: continue
        for i in range(len(t) - 2): s += math.log((C[t[i:i+3]] + .1) / (B[t[i:i+2]] + 3.2)); n += 1
    return s / n
real = score(K); random.seed(1907); ks = [c for c in K if c not in "'ьі"]; vals = [K[c] for c in ks]; ctl = []
for _ in range(2000):
    v = vals[:]; random.shuffle(v); k = dict(K); k.update(zip(ks, v)); ctl.append(score(k))
print("held-out words of 4+ letters:", sum(len(dec(w, K)) >= 4 for w in held))
print("frozen key %.3f | controls: best %.3f, mean %.3f, n=2000, at or above: %d" % (real, max(ctl), sum(ctl)/2000, sum(c >= real for c in ctl)))
