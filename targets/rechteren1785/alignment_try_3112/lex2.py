"""Prior value lists: other Dutch codes of the period, word counts, and R1038 (left out for tuning on R1036)."""
import csv, sys
from collections import Counter
from align_c import norm, lexicon, HERE, LMAX

def add(c, v, w=1.0):
    for x in v.split("/"):
        if any(ch in x for ch in "<>?[]*("):
            continue
        x = norm(x)
        if 0 < len(x) <= LMAX:
            c[x] += w

def lex_all(with1038):
    c = Counter()
    for f, col in (("lx_petersburg.tsv", 2), ("lx_spaen.tsv", 1), ("lx_reede.tsv", 1)):
        for l in (HERE / f).open(encoding="utf-8"):
            r = l.rstrip("\n").split("\t")
            if l.startswith("#") or len(r) <= col:
                continue
            add(c, r[col])
    if with1038:
        for v, n in lexicon().items():
            c[v] += n
    t = sum(c.values())
    w = Counter()
    for l in (HERE / "lx_words.txt").open(encoding="utf-8"):
        r = l.rstrip("\n").split("\t")
        if len(r) == 2 and r[1].isdigit():
            add(w, r[0], float(r[1]) ** 0.5)
    tw = sum(w.values())
    return Counter({k: 0.7 * c[k] / t + 0.3 * w[k] / tw for k in set(c) | set(w)})

