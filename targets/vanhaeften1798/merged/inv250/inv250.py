#!/usr/bin/env python3
"""PROTOCOL.md of this folder. Usage: python3 inv250.py test|open|extend|leaveout   (needs numpy; run in that order)"""
import sys, os, re
from collections import Counter
from multiprocessing import Pool
H = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, H + "../")
import merge as M
import sources as S
hae = S.hae; norm = S.norm; W = M.W
def letters():
    R = {}
    for n in ("10", "17", "19"):
        G = [S.fcode(g) for l in open(H + f"no{n}-cipher.txt", encoding="utf-8") if l[0] == "L" for g in l.split()[1:]]
        assert "?" not in G
        R["09:" + n] = (G, *S.text(H + f"no{n}-decipher.txt"))
    return R
if __name__ == "__main__":
    what = sys.argv[1]; full5 = hae.load(S.P98 + "TABLE-v5.tsv"); v5 = M.only(full5); N = letters(); old = {**S.training(), **S.held()}
    frozen = M.tab(W + "merged_key.tsv"); U = M.read(W + "union.tsv")
    if what == "test":
        for d, (G, C, B) in N.items(): print(d, "groups", len(G), "codes", len(set(G)), "clear letters", len(C), "words", len(B) - 1)
        for n, t in (("v4", M.only(hae.load(S.V + "key.tsv"))), ("v5", v5), ("merged", frozen)): M.show(n, M.stats(N, t))
        with Pool(8) as p:
            for nm, L in [("all three", N)] + [(d, {d: x}) for d, x in N.items()]:
                print("merged beyond v5,", nm); o = M.added(p, L, frozen, M.new(frozen, v5))
                if nm == "all three":
                    for x in o: print("   ", *x[:2], frozen[x[1]][0], x[2] or "-", x[3], sep="\t")
    if what == "open":
        D = {c: x for c, x in S.compare().items() if len(x) > 1}; op = [c for c, r in U.items() if r[2] == "open"]
        T = {c: (norm(r[1]), r[2]) for c, r in U.items() if c not in op and r[2] in ("sure", "null")}
        vals = sorted({v for v, s in T.values() if s == "sure"})
        met = {g for G, _, _ in N.values() for g in G}; op = [c for c in op if c in met]
        with Pool(8, M.init, ({**old, **N}, T)) as p: R = p.map(M.decide1, [(c, list(D[c]), T, vals) for c in sorted(op, key=S.key)], chunksize=1)
        with open(H + "open.tsv", "x", encoding="utf-8") as f:
            print("code\tresult\tvalue\tplaces\teach value: places, score\t99th percentile of the witnesses", file=f)
            for c, w, n, X, t, why in R: print(c, why, D[c][w][0][1] if w else "", n, " | ".join(f"{v}: {a}/{n}, {s:.1f}" for v, (a, s, _) in sorted(X.items(), key=lambda y: -y[1][1])), "" if t is None else f"{t:.1f}", sep="\t", file=f)
        print("open codes met in the three letters", len(op), "| decided", sum(r[1] is not None for r in R))
    if what in ("extend", "leaveout"):
        dec = {r[0]: r[2] for r in S.rows(H + "open.tsv") if r[1] == "decided"}
        op = {c for c, r in U.items() if r[2] == "open"} - set(dec)
        T0 = {c: (norm(r[1]), r[2]) for c, r in U.items() if r[2] != "open"}; T0.update({c: (norm(v), "sure") for c, v in dec.items()})
        clean = lambda X: {c: x for c, x in X.items() if c not in op and re.match(r"\d+[\"°+-]?$", c)}
    if what == "extend":
        K = M.read(W + "merged_key.tsv"); X, log = M.ext(({**old, **N}, T0)); X = clean(X); n = Counter(); ch = []
        with open(H + "../merged_key_v2.tsv", "x", encoding="utf-8") as f:
            print("# The table of merged_key.tsv, with the three letters of 1809 (N° 10, 17, 19) and the four former test letters added to the letters aligned together. See inv250/NOTES.md.",
                  "# Same columns, codes, sources and status as merged_key.tsv. last column: new = not in merged_key.tsv or without a sure value there; changed = another sure value there; - = as there.",
                  "code\tvalue\tstatus\tprovenance\tagainst merged_key.tsv", sep="\n", file=f)
            for c in sorted(set(K) | set(X), key=S.key):
                k = K.get(c); a = (norm(k[1]), k[2]) if k else ("", ""); x = X.get(c)
                if c in op or x is None or x == a or not (x[0] or x[1] == "null"):
                    if k: print(*k[:4], "-", sep="\t", file=f); n[k[2]] += 1
                    continue
                tag = "new" if x[1] == "sure" and a[1] != "sure" else "changed" if x[1] == a[1] == "sure" else "lowered" if a[1] == "sure" else "probable"
                pv = "decided with the letters of 1809 (inv250/open.tsv)" if c in dec else f"joint, with 1809: {log.get(c, chr(45))}"
                v = dec.get(c) or (U[c][1] if c in U and norm(U[c][1]) == x[0] else x[0])
                print(c, v, x[1], pv + (f"; before: {k[1]}, {k[2]}" if k else ""), tag, sep="\t", file=f); n[x[1]] += 1; ch.append((tag, c, a, x))
        print("rows", sum(n.values()), dict(n), "|", dict(Counter(t for t, *_ in ch)))
        for t, c, a, x in ch:
            if t in ("changed", "lowered"): print("  ", t, c, a, "->", x)
    if what == "leaveout":
        J = []; A = {}; B = {}
        for d in N: J.append(({e: x for e, x in {**old, **N}.items() if e != d}, T0))
        with Pool(8) as p:
            for d, (X, _) in zip(N, p.map(M.ext, J, chunksize=1)):
                t = M.only(clean(X)); A.update(M.stats({d: N[d]}, frozen)); B.update(M.stats({d: N[d]}, t))
                print("left out", d); M.added(p, {d: N[d]}, t, M.new(t, frozen))
        M.show("frozen table", A); M.show("with the other new letters", B)
