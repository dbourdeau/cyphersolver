"""Align a numerical code with its period decipherment (soft-consistency forward-backward).

The clear text is cut into as many consecutive pieces as there are groups. Prior of a piece: the value
list of the 1765 Croiset codebook (R1038, another code of the same family) plus a length-based fallback.
A repeated group is pulled towards the pieces its OTHER occurrences take. Deterministic.
"""
import csv, ctypes, hashlib, re, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
LMAX = 18
CORE = ctypes.CDLL(str(HERE / "core.so"))


def norm(s):
    s = s.lower().replace('ÿ', 'y').replace('ij', 'y')
    return re.sub(r'[^a-z]', '', s)


def lexicon():
    c = Counter()
    for r in csv.DictReader((HERE / 'R1038_key_parsed.tsv').open(encoding='utf-8'), delimiter='\t'):
        v = r['plaintext']
        if not v or '<' in v or '?' in v or '[' in v or '*' in v:
            continue
        v = norm(v)
        if 0 < len(v) <= LMAX:
            c[v] += 1
    return c


def words_to_text(raw):
    ws = [w for w in (norm(x) for x in re.split(r'[\s\-]+', raw)) if w]
    text = ''.join(ws)
    starts, p = set(), 0
    for w in ws:
        starts.add(p)
        p += len(w)
    starts.add(p)
    return text, starts


def prior(text, starts, lex, eps, wb):
    n, W = len(text), LMAX + 1
    tot = sum(lex.values())
    P = (ctypes.c_double * (n * W))()
    ids = (ctypes.c_int * (n * W))(*([-1] * (n * W)))
    table = {}
    for p in range(n):
        for L in range(1, min(LMAX, n - p) + 1):
            s = text[p:p + L]
            ids[p * W + L] = table.setdefault(s, len(table))
            v = lex.get(s, 0) / tot * (1 - eps) + eps * 0.15 * 0.85 ** (L - 1) * 12.0 ** (-min(L, 6))
            if p in starts and (p + L) in starts:
                v = v * wb + eps * 1e-4
            elif p in starts or (p + L) in starts:
                v *= wb ** 0.5
            P[p * W + L] = v
    return P, ids, len(table)


def run(tokens, text, starts, lex, eps=0.1, wb=4.0, alpha=0.5, iters=60):
    n, m = len(text), len(tokens)
    P, ids, S = prior(text, starts, lex, eps, wb)
    tid = {}
    ty = (ctypes.c_int * m)(*[tid.setdefault(t, len(tid)) for t in tokens])
    ends, conf, sc = (ctypes.c_int * m)(), (ctypes.c_double * m)(), ctypes.c_double()
    r = CORE.fbrun(m, n, LMAX, S, P, ids, ty, ctypes.c_double(alpha), iters, ends, conf, ctypes.byref(sc))
    if r < 0:
        raise SystemExit("no path")
    e = [0] + list(ends)
    path = [(e[i], e[i + 1]) for i in range(m)]
    return [text[a:b] for a, b in path], list(conf), path, sc.value


def holdout(tokens, text, starts, lex, folds=5, salt='rechteren1785', **kw):
    """Each repeated group has one occurrence, chosen by hash, relabelled as unseen; fold by fold."""
    occ = defaultdict(list)
    for i, t in enumerate(tokens):
        occ[t].append(i)
    h = lambda s: int(hashlib.sha256((salt + s).encode()).hexdigest(), 16)
    reps = sorted((t for t in occ if len(occ[t]) > 1), key=h)
    rows = []
    for f in range(folds):
        tk = list(tokens); sel = {}
        for t in reps[f::folds]:
            i = occ[t][h('occ' + t) % len(occ[t])]
            sel[t] = i; tk[i] = f'?{i}'
        seg, conf, _, _ = run(tk, text, starts, lex, **kw)
        for t, i in sel.items():
            rest = [j for j in occ[t] if j != i]
            w = Counter()
            for j in rest:
                w[seg[j]] += conf[j]
            rows.append((t, i, w.most_common(1)[0][0], seg[i], conf[i]))
    return rows
