#!/usr/bin/env python3
"""Word count of K 255 by the rule of PROTOCOL.md. Usage: python3 count.py dev | heldout | all"""
import collections, gzip, json, random, sys
from build_key import *

ALT = {"183": ("en", "ett")}            # the numeral 1 (K1710, NOTES): "en" or "ett"
NULLS = 200


def lexicon(lang):
    d = json.load(gzip.open(ROOT / f"lang/lexicons/{lang}.json.gz", "rt", encoding="utf-8"))
    ws = d.get("words", d) if isinstance(d, dict) else d
    return {orth(w) for w in ws if len(orth(w)) >= 4}


def supported(code, value, src, V, page):
    """A value stands if a sibling key gives it, or if words on two other pages of this volume need it."""
    if src.get(code) in ("B1712", "K1710", "P1714"):
        return True
    pg = set()
    for v, c in V.get(code, {}).items():
        if orth(v) == orth(value):
            pg |= set(c)
    return len(pg - {page}) >= 2


def attested(pages, names, key):
    """Spellings the key and an undoubted word of the period text give alike -> pages."""
    A = collections.defaultdict(set)
    for n in names:
        g, w = pages[n]
        bw, _ = by_word(g, w, align(g, w, key))
        for wi, gs in enumerate(bw):
            d = "".join(key.get(g[x][1]) or "\0" for x in gs)
            if gs and not w[wi][2] and orth(d) == orth(w[wi][1]):
                A[orth(d)].add(n)
    return A


def grade(page, pages, key, src, V, A, LEX):
    """-> rows (word no, period word, groups, decode, grade), unaligned groups.
    A key and period text agree; K the key alone gives a known word; P near, or value not supported; H hole."""
    g, w = pages[page]
    bw, alone = by_word(g, w, align(g, w, key))
    rows = []
    for wi, gs in enumerate(bw):
        codes = [g[x][1] for x in gs]
        vals = [key.get(c) for c in codes]
        dec = "".join(v or f"[{c}]" for v, c in zip(vals, codes))
        full = bool(gs) and None not in vals
        sup = full and all(supported(c, v, src, V, page) for c, v in zip(codes, vals))
        opts = [dec]
        for c in codes:
            if c in ALT:
                opts = [("".join(a if x == c else (key.get(x) or "") for x in codes)) for a in ALT[c]]
        word = w[wi][1]
        o = orth(dec) if full else ""
        if full and any(orth(d) == orth(word) for d in opts):
            gr = "A" if sup else "P"
        elif sup and (len(A.get(o, set()) - {page}) >= 2 or (o in LEX and dist(dec, word) <= 0.5 * max(len(o), len(orth(word))))):
            gr = "K"
        elif full and dist(dec, word) <= max(1, 0.25 * len(orth(word))) and len(orth(word)) > 2:
            gr = "P"
        else:
            gr = "H"
        rows.append((wi + 1, w[wi][0], ".".join(codes), "·".join(v or f"[{c}]" for v, c in zip(vals, codes)), gr))
    return rows, [g[x][1] for x, _ in alone]


def shuffled(key, rng):
    """Values permuted inside the code bands 0-98, 99-182, 183-315 and above, so letters stay letters."""
    band = lambda c: (0 if int(c) < 99 else 1 if int(c) < 183 else 2 if int(c) < 316 else 3) if c.isdigit() else 3
    out = {}
    for b in range(4):
        cs = [c for c in key if band(c) == b]
        vs = [key[c] for c in cs]
        rng.shuffle(vs)
        out.update(zip(cs, vs))
    return out


def tally(names, *a):
    t = collections.Counter()
    for n in names:
        rows, alone = grade(n, *a)
        t.update(r[4] for r in rows)
        t["words"] += len(rows); t["alone"] += len(alone); t["groups"] += len(a[0][n][0])
    return t


def show(name, t):
    s = t["A"] + t["K"]
    print(f"{name}: {t['groups']} groups, {t['words']} words | key and period text agree {t['A']}, key alone {t['K']} "
          f"-> read {s} ({s / t['words']:.3f}); probable {t['P']}; holes {t['H']}; groups outside any word {t['alone']}", flush=True)


def main(mode):
    pages = load()
    sv = [n for n in pages if n not in FRENCH]
    train = [n for n in sv if n not in HELDOUT]
    LEX = lexicon("sv")
    if mode in ("dev", "heldout"):
        key, src, V = build(pages, train)
        A = attested(pages, train, key)
        names = ["189H", "190V", "191V"] if mode == "dev" else sorted(HELDOUT)
        for n in names:
            show(n, tally([n], pages, key, src, V, A, LEX))
        t = tally(names, pages, key, src, V, A, LEX); show("together", t)
        rng = random.Random(1714)
        nul = []
        for _ in range(20 if mode == "dev" else NULLS):
            x = tally(names, pages, shuffled(key, rng), src, V, A, LEX)
            nul.append((x["A"], x["K"], (x["A"] + x["K"]) / x["words"]))
        print(f"shuffled keys ({len(nul)}): read share max {max(n[2] for n in nul):.3f}, mean {sum(n[2] for n in nul) / len(nul):.3f}; "
              f"agree max {max(n[0] for n in nul)}, key alone max {max(n[1] for n in nul)}")
        if mode == "dev":
            for n in names:
                for r in grade(n, pages, key, src, V, A, LEX)[0]:
                    if r[4] != "A": print(n, *r, sep="\t")
        return
    key, src, V = build(pages, sv)
    A = attested(pages, sv, key)
    with open(HERE / "words.tsv", "w", encoding="utf-8") as f:
        f.write("# K 255, Swedish letters: each word of the period decipherment with the groups that spell it (PROTOCOL.md)\n"
                "# grade A key and period text agree, K the key alone gives a known word, P probable, H hole; ? is the transcriber's doubt\n"
                "page\tword\tperiod\tgroups\tkey\tgrade\n")
        for n in sv:
            for r in grade(n, pages, key, src, V, A, LEX)[0]:
                f.write("\t".join([n, *map(str, r)]) + "\n")
            show(n, tally([n], pages, key, src, V, A, LEX))
    show("all Swedish", tally(sv, pages, key, src, V, A, LEX))
    with open(HERE / "key_count.tsv", "w", encoding="utf-8") as f:
        f.write("# Key used by count.py. source: B1712 = targets/bender1712/key_bender1712.tsv, K1710 = targets/stade1710/key.tsv,\n"
                "# P1714 = targets/stenbock1713/petition_groups_v3.tsv (same key), Kvant = his key from the period decipherment of K 255 (Zenodo 10.5281/zenodo.24869566), K255 = voted here by the word alignment\n"
                "# pages = pages of K 255 with a word that needs the value (the period text gives the rest of the word)\ncode\tvalue\tsource\tpages\n")
        for c in sorted(key, key=lambda c: (not c.isdigit(), int(c) if c.isdigit() else 0, c)):
            pg = set().union(*[set(p) for v, p in V.get(c, {}).items() if orth(v) == orth(key[c])] or [set()])
            f.write(f"{c}\t{key[c]}{'/ett' if c == '183' else ''}\t{src[c]}\t{len(pg)}\n")


if __name__ == "__main__":
    main(sys.argv[1])
