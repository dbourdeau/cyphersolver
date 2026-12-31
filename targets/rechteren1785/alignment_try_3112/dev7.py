import sys, math
sys.path.insert(0, sys.argv[1])
import align_c, bsearch, ctypes
from align_c import *
from dev2 import windows
from lex2 import add

FIX = {"hot": "het", "chi": "che", "cerd": "eerd", "von": "van", "dor": "der"}

def lex3():
    c = Counter()
    for l in (HERE / "lx_petersburg.tsv").open(encoding="utf-8"):
        r = l.rstrip("\n").split("\t")
        if not l.startswith("#") and len(r) > 2: add(c, r[2])
    w = Counter()
    for l in (HERE / "lx_words.txt").open(encoding="utf-8"):
        r = l.rstrip("\n").split("\t")
        if len(r) == 2 and r[1].isdigit(): add(w, r[0], float(r[1]) ** 0.5)
    syl = Counter()
    for x, n in w.items():            # beginnings and ends of common words, as syllable candidates
        for k in (1, 2, 3, 4):
            if len(x) > k + 1:
                syl[x[:k]] += n; syl[x[-k:]] += n
    a, b, d = (sum(q.values()) for q in (c, w, syl))
    return c, w, syl, (a, b, d)

def mix(parts, l38, mw):
    c, w, syl, (a, b, d) = parts
    c = c + l38 if l38 else c; a = sum(c.values())
    return Counter({k: mw[0] * c[k] / a + mw[1] * w[k] / b + mw[2] * syl[k] / d for k in set(c) | set(w) | set(syl)})

def segment(text, w):
    t = sum(w.values()); best = [(0, 0)] + [(-1e9, 0)] * len(text)
    for i in range(1, len(text) + 1):
        for L in range(1, min(18, i) + 1):
            s = text[i - L:i]
            v = math.log(w[s] / t) if s in w else -9 - 2.2 * L
            if best[i - L][0] + v > best[i][0]: best[i] = (best[i - L][0] + v, L)
    st = set(); i = len(text)
    while i > 0: st.add(i); i -= best[i][1]
    return st | {0}

def make_prior(eps, wb, cross):
    def prior(text, starts, lex, _e, _w):
        n, W = len(text), LMAX + 1
        P = (ctypes.c_double * (n * W))(); ids = (ctypes.c_int * (n * W))(*([-1] * (n * W))); table = {}
        for p in range(n):
            inner = 0
            for L in range(1, min(LMAX, n - p) + 1):
                s = text[p:p + L]; ids[p * W + L] = table.setdefault(s, len(table))
                if L > 1 and p + L - 1 in starts: inner += 1
                v = lex.get(s, 0) * (1 - eps) + eps * 0.15 * 0.85 ** (L - 1) * 12.0 ** (-min(L, 6))
                a, b = p in starts, p + L in starts
                if a and b: v *= wb * (0.3 ** inner)
                elif inner: v *= cross
                P[p * W + L] = v
        return P, ids, len(table)
    return prior

if __name__ == "__main__":
    cap, eps, alpha, wb, cross, u38 = int(sys.argv[2]), *map(float, sys.argv[3:7]), sys.argv[7] == "1"
    mw = tuple(map(float, sys.argv[8].split(",")))
    parts = lex3(); lx = mix(parts, lexicon() if u38 else None, mw); bsearch.prior = make_prior(eps, wb, cross)
    out = []
    for tk, v in windows():
        v = [FIX.get(x, x) for x in v]
        tx = "".join(v); st = segment(tx, parts[1]); true = []; p = 0
        for x in v: true.append((p, p + len(x))); p += len(x)
        r = {rev: bsearch.search(tk, tx, st, lx, alpha=alpha, cap=cap, reverse=rev) for rev in (False, True)}
        F, Rv = r[False], r[True]
        b = max([x for x in (F, Rv) if x], key=lambda x: x[1])
        ok = [a == q for a, q in zip(b[0], true)]
        ag = [a == q for a, x, q in zip(F[0], Rv[0], true) if a == x] if F and Rv else []
        cr = sum(1 for a, q in true if (a not in st or q not in st) and any(z in st for z in range(a + 1, q)))
        out.append(f"{sum(ok)/len(ok):.2f} agree {sum(ag)}/{len(ag)} crossing-truth {cr}")
    print(sys.argv[2:], out, flush=True)

