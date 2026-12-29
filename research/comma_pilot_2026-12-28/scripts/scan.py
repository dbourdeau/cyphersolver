"""Same search as scan.py, same output, less work: each word is looked up once instead of once per key, and lines with no unknown word are
left at once (they could never give a row). usage as scan.py."""
import sys, os, json, re, time
import numpy as np
from numba import njit
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core
from core import wdf, NL, OTHER

NAMES, DEC, REAL = core.systems()
HIGH = int(os.environ.get('HIGHDF', '40'))   # manuscripts a deciphered word must occur in
# words that announce secret writing; spelled loosely for the machine text (v/u, abbreviations)
KW = [('cifra', r'\b(?:de|des|mis)?(?:cifr|cyfr|ciffr|zifr|zifer|ziffer|cyphr|ciphr)[a-z̃᷑ꝰͣ]*'),
      ('chiffre', r'\b(?:de|des)?chi[fſ]+r[a-zé]*'),
      ('notae', r'\bnot(?:e|ę|ae|is|as|ar[uũ]m?|aꝝ|aꝵ)\s+(?:secret|occult|furtiu|furtiv|bonifac)\w*'),
      ('occulte scribere', r'\b(?:occult|secret|furtiu|furtiv)\w*\s+(?:scrib|script|litter|liter|caract|charact|alphabet)\w*'),
      ('scribere occulte', r'\b(?:scrib|script|litter|liter|caract|charact|alphabet)\w*\s+(?:occult|secret|furtiu|furtiv|incognit|ignot)\w*'),
      ('per vocales', r'\bpro\s+uocalib\w*|\bloco\s+uocali\w*'),
      ('lettres secretes', r'\b(?:lettres?|escript\w*|caracteres?)\s+(?:secret\w*|incogneu\w*|inconn\w*|occult\w*)')]
KW = [(n, re.compile(p, re.I)) for n, p in KW]


@njit(cache=True)
def scan(x, df, lp, DEC, lowdf, highdf, out, maxout):
    n = len(x); s = 0; m = 0; ns = len(DEC); y = np.zeros(64, np.uint8)
    W = np.zeros((4096, 3), np.int64)
    while s < n:
        e = s; tot = 0
        while e < n and x[e] != NL:
            if 0 < x[e] < OTHER: tot += 1
            e += 1
        if tot >= 5:
            # unknown words of the line, found once
            nw = 0; ul = 0; i = s
            while i < e:
                if x[i] == 0:
                    i += 1; continue
                j = i
                while j < e and x[j] != 0: j += 1
                if 4 <= j - i <= 24:
                    f0 = wdf(x, i, j, df)
                    if f0 <= lowdf:
                        if nw == len(W):
                            W2 = np.zeros((2 * len(W), 3), np.int64); W2[:nw] = W; W = W2
                        W[nw, 0] = i; W[nw, 1] = j; W[nw, 2] = f0; nw += 1; ul += j - i
                i = j
            for k in range(ns if nw else 0):
                D = DEC[k]; hw = 0; hl = 0; wt = 0.0; g = 0.0; d = 0.0; nt = 0
                for w in range(nw):
                    i = W[w, 0]; L = W[w, 1] - i; f0 = W[w, 2]; ch = 0; di = 0; seen = 0
                    for q in range(L):
                        c = x[i + q]; y[q] = D[c]
                        if y[q] != c: ch += 1
                        bit = 1 << int(c)
                        if not seen & bit:
                            seen |= bit; di += 1
                    if ch >= 2 and di >= 3:
                        f1 = wdf(y, 0, L, df)
                        if f1 >= highdf and f1 > 20 * f0:
                            hw += 1; hl += L; wt += (L - 3) * np.log10(f1 / (f0 + 1.0))
                a = 0; b = 0
                for i in range(s, e if hw or 2 * ul > tot else s):
                    c = x[i]
                    dc = D[c] if c < 24 else c
                    da = D[a] if a < 24 else a
                    db = D[b] if b < 24 else b
                    if c != 0 or b != 0:
                        g -= lp[(a * 25 + b) * 25 + c]
                        dd = lp[(da * 25 + db) * 25 + dc]
                        g += dd; d += dd; nt += 1
                    a, b = b, c
                if nt and (hw >= 1 or (tot >= 14 and g / nt > 0.45)):
                    if m < maxout:
                        o = out[m]
                        o[0] = s; o[1] = e; o[2] = k; o[3] = hw; o[4] = hl; o[5] = ul; o[6] = tot
                        o[7] = int(1000 * g / nt); o[8] = int(1000 * d / nt); o[9] = int(1000 * wt)
                    m += 1
        s = e + 1
    return m


# a keyword pattern can only match near one of these letter groups, so the patterns are run on those lines alone
STEMS = 'cif cyf zif phr hif hiss hisr hisf occult secret furti bonifac incogn ignot uocali inconn'.split()
ST = np.zeros((len(STEMS), 8), np.uint8)
for _i, _w in enumerate(STEMS): ST[_i, :len(_w)] = core.enc(_w)


@njit(cache=True)
def near(x, ST, out):
    first = np.zeros(256, np.bool_); m = 0; n = len(x)
    for r in ST: first[r[0]] = True
    for i in range(n - 2):
        if not first[x[i]]: continue
        for r in ST:
            q = 0
            while q < 8 and r[q] != 0 and i + q < n and x[i + q] == r[q]: q += 1
            if q == 8 or r[q] == 0:
                if m < len(out): out[m] = i
                m += 1
                break
    return m


def keywords(t, x, nl, KW):
    """same matches as rx.finditer over the whole text, in the same order"""
    c = np.zeros(200000, np.int64); m = near(x, ST, c)
    if m > len(c): c = np.zeros(m, np.int64); near(x, ST, c)
    L = np.unique(np.searchsorted(nl, c[:m])); W = []
    for l in L.tolist():                       # three lines either side, overlapping windows joined
        a = int(nl[l - 4]) + 1 if l >= 4 else 0; b = int(nl[l + 3]) if l + 3 < len(nl) else len(t)
        if W and a <= W[-1][1] + 1: W[-1][1] = b
        else: W.append([a, b])
    for n, rx in KW:
        for a, b in W:
            for h in rx.finditer(t, a, b): yield n, h


def work(a):
    path, vd, lo, hi, last = a
    df = np.load(os.path.join(vd, 'df.npy'), mmap_mode='r'); lp = np.load(os.path.join(vd, 'lp.npy'))
    out = np.zeros((400000, 10), np.int64); P1 = []; P2 = []; lines = 0; T = [0.0] * 4
    with open(path, 'rb') as f:
        if lo:
            f.seek(lo - 1); f.readline()
        while f.tell() < hi:
            o = f.tell(); b = f.readline(); z = time.perf_counter()
            try:
                j = json.loads(b)
            except ValueError:
                continue
            T[0] += time.perf_counter() - z
            for part in ('text', 'margins'):
                t = j.get(part) or ''
                if not t:
                    continue
                z = time.perf_counter()
                x = core.enc(t); nl = np.flatnonzero(x == NL); lines += len(nl) + 1
                ln = lambda p: int(np.searchsorted(nl, p))
                z1 = time.perf_counter(); T[1] += z1 - z
                m = min(scan(x, df, lp, DEC, 2, HIGH, out, len(out)), len(out))
                R = out[:m]; R = R[~((R[:, 3] < 2) & (R[:, 9] < 6000) & ~((R[:, 7] > 450) & (R[:, 6] >= 14)))]
                for r in R.tolist():
                    P1.append((o, part, r[0], ln(r[0]), NAMES[r[2]], int(r[2] < REAL), *r[3:], t[r[0]:r[1]]))
                z = time.perf_counter(); T[2] += z - z1
                for n, h in keywords(t, x, nl, KW):
                    s = max(t.rfind('\n', 0, max(h.start() - 60, 0)), 0); e = t.find('\n', h.end() + 60); e = len(t) if e < 0 else e
                    P2.append((o, part, h.start(), ln(h.start()), n, h.group(0), t[s:e].replace('\n', ' / ')))
                T[3] += time.perf_counter() - z
    return lines, P1, P2, T


if __name__ == '__main__':
    path, vd, od = sys.argv[1:4]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    share = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0   # for tests: only the first share of the file
    os.makedirs(od, exist_ok=True); t0 = time.time(); size = int(os.path.getsize(path) * share)
    N = n * 6; cut = [size * i // N for i in range(N + 1)]
    with Pool(n) as p:
        R = p.map(work, [(path, vd, cut[i], cut[i + 1], i == N - 1) for i in range(N)], chunksize=1)
    cl = lambda v: str(v).replace('\t', ' ').replace('\n', ' ')
    for k, fn in ((1, 'pass1.tsv'), (2, 'pass2.tsv')):
        with open(os.path.join(od, fn), 'w', encoding='utf8') as f:
            for r in R:
                for row in r[k]:
                    f.write('\t'.join(map(cl, row)) + '\n')
    print(sum(r[0] for r in R), 'lines', sum(len(r[1]) for r in R), 'pass1 rows', sum(len(r[2]) for r in R), 'pass2 rows', round(time.time() - t0), 's',
          'cpu json/encode/scan/keywords', [round(sum(r[3][q] for r in R)) for q in range(4)])
