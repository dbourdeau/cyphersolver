#!/usr/bin/env python3
"""Key for the count: sibling keys first, then values voted by the alignment with the period decipherment of K 255."""
import collections, json, re, sys
from align import *

def tsv(path, code=0, val=1):
    for ln in open(path, encoding="utf-8"):
        if ln.startswith("#") or "\t" not in ln:
            continue
        p = ln.rstrip("\n").split("\t")
        if len(p) > val:
            yield p[code].strip(), p[val].strip()

def siblings():
    """code -> (value, source); values without a probable mark only. Bender 1712 before K1710."""
    k = {}
    for c, v in tsv(ROOT / "targets/stade1710/key.tsv"):
        if re.fullmatch(r"[A-Za-zåäöÅÄÖ]+", v):
            k[c] = (letters(v), "K1710")
        elif re.fullmatch(r"⟨[A-Za-zåäöÅÄÖ]+⟩", v):
            k[c] = (letters(v), "K1710")
    for ln in open(ROOT / "targets/bender1712/key_bender1712.tsv", encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if ln.startswith("#") or len(p) < 3 or "null" in p[1] or not letters(p[1]):
            continue
        if p[2].startswith("sibling") and "K1710" not in p[2]:      # value taken from this very volume: not a sibling witness
            continue
        k[p[0]] = (letters(p[1]), "B1712")
    # Stenbock's petition of [1 May] 1714, same key: a code standing alone for a word, marked sure (S), one value only
    P = collections.defaultdict(collections.Counter)
    for ln in open(ROOT / "targets/stenbock1713/petition_groups_v3.tsv", encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if ln.startswith("#") or len(p) < 4 or p[3] != "S" or len(p[1].split()) != 1 or p[1].endswith("!"):
            continue
        if re.fullmatch(r"-?[A-Za-zåäöÅÄÖ]+-?", p[2]):
            P[p[1]][letters(p[2])] += 1
    for c, vs in P.items():
        if c not in k and len(vs) == 1:
            k[c] = (next(iter(vs)), "P1714")
    return k

def seeds():
    k = {}
    dep = json.load(open(ROOT / "research/kvant_zenodo_2026-12-05/stenbock1714/resultat.json", encoding="utf-8"))["fasta_nyckel"]
    for c, v in dep.items():
        if not c.isdigit() or int(c) >= 200:
            k[c] = letters(v)
    for c, (v, _) in siblings().items():
        k[c] = v
    return k

def votes(pages, names, key):
    """(code, value) -> pages where the code took that stretch inside a word whose other groups fit exactly."""
    V = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for n in names:
        g, w = pages[n]
        if not w:
            continue
        sp = align(g, w, key)
        text = "".join(x for _, x, _ in w)
        bw, _ = by_word(g, w, sp)
        for wi, gs in enumerate(bw):
            if not gs or w[wi][2]:
                continue
            word = w[wi][1]
            for k in gs:
                pre = "".join(key.get(g[x][1]) or "\0" for x in gs if x < k)
                post = "".join(key.get(g[x][1]) or "\0" for x in gs if x > k)
                if "\0" in pre + post:
                    continue
                for a in range(len(word) + 1):
                    if orth(word[:a]) != orth(pre):
                        continue
                    for b in range(len(word), a, -1):
                        if orth(word[b:]) == orth(post) and (a == 0) == (pre == "") and (b == len(word)) == (post == ""):
                            V[g[k][1]][word[a:b]][n] += 1
                            break
                    break
    return V

def build(pages, names, rounds=5, log=None):
    sib, key = siblings(), seeds()
    src = {c: (sib[c][1] if c in sib else "Kvant") for c in key}
    V = None
    for r in range(rounds):
        V = votes(pages, names, key)
        ch = 0
        for c, vs in V.items():
            tot = collections.Counter()
            form = collections.defaultdict(collections.Counter)
            npages = collections.defaultdict(set)
            for v, pg in vs.items():
                tot[orth(v)] += sum(pg.values()); form[orth(v)][v] += sum(pg.values()); npages[orth(v)] |= set(pg)
            o, k = tot.most_common(1)[0]
            v = form[o].most_common(1)[0][0]
            cur = key.get(c)
            now = tot.get(orth(cur), 0) if cur else 0
            if cur is None or c not in sib:
                ok = k >= 2 and len(npages[o]) >= 2 and k > now and k >= 0.4 * sum(tot.values())
            else:                                   # a sibling's value gives way only to a clear majority
                ok = k >= 4 and len(npages[o]) >= 3 and k >= 3 * max(1, now) and k >= 0.6 * sum(tot.values())
            if ok and (cur is None or orth(cur) != o):
                key[c] = v; src[c] = "K255"; ch += 1
        if log: print("round", r + 1, "values changed", ch, "key", len(key), file=log)
        if not ch: break
    return key, src, V
