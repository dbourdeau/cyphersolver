"""Hard-EM (Viterbi) alignment glose <-> groupes, sur la lettre entière mais avec fenêtre par ligne :
les groupes de la ligne k ne peuvent émettre que des lettres situées dans la glose de la ligne k +/- SPILL lettres
(la glose déborde souvent d'une ligne sur l'autre). Un groupe émet 1..LMAX lettres (syllabe, mot) ou rien ;
des lettres de glose peuvent être sautées (pénalité). Graines = a priori fort (pas verrou).
usage: em_win.py OUTPREFIX G1.txt ...   (env ITERS, SPILL)"""
import sys, re, unicodedata, math, collections, os
LMAX = 12
SPILL = int(os.environ.get('SPILL', 14))
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()).replace('œ', 'oe')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', s)
def load(p):
    text = ''; toks = []; win = []; bounds = set()
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or '|' not in l: continue
        a, b = l.split('|', 1)
        s0 = len(text)
        for w in re.split(r"[\s'’\-]+", a):
            w = norm(w)
            if w: text += w; bounds.add(len(text))
        s1 = len(text)
        for t in re.findall(r'"[^"]*"|\d+', b):
            if t.startswith('"'): toks.append(('A', norm(t[1:-1])))
            else: toks.append(('G', t))
            win.append((max(0, s0 - SPILL), s1 + SPILL))
    return text, toks, win, bounds
SEEDS = {}
sp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'seeds.tsv')
if os.path.exists(sp):
    for l in open(sp, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        g, v = l.rstrip('\n').split('\t')[:2]; SEEDS[g] = set(v.split('/'))
def prior(g, s):
    if g in SEEDS: return -0.2 if s in SEEDS[g] else -6.0
    return -0.9 * abs(len(s) - 2) - 2.0
def align(text, toks, win, bounds, logp, lognull=-5.0, logskip=float(os.environ.get("LOGSKIP",-5.5)), logcross=-1.5):
    M, N = len(text), len(toks); NEG = -1e18
    D = [dict() for _ in range(N + 1)]; B = [dict() for _ in range(N + 1)]
    D[0][0] = 0.0
    for i in range(N + 1):
        lo, hi = (win[i] if i < N else (win[N - 1][0], M))
        hi = min(hi, M) if i < N else M
        Di = D[i]
        if not Di: continue
        for j in range(min(Di), M + 1):
            d = Di.get(j)
            if d is None: continue
            # skip gloss letter (staying on group i), only up to window end
            if j < M and (i == N or j < hi):
                v = d + logskip
                if v > Di.get(j + 1, NEG): Di[j + 1] = v; B[i][j + 1] = (i, j, None)
            if i == N: continue
            if j < lo:
                continue
            t = toks[i]; Dn = D[i + 1]; Bn = B[i + 1]
            if t[0] == 'A':
                L = len(t[1])
                if text[j:j + L] == t[1] and d > Dn.get(j + L, NEG): Dn[j + L] = d; Bn[j + L] = (i, j, t[1])
                if d - 3 > Dn.get(j, NEG): Dn[j] = d - 3; Bn[j] = (i, j, '')
                continue
            g = t[1]
            if d + lognull > Dn.get(j, NEG): Dn[j] = d + lognull; Bn[j] = (i, j, '')
            cross = 0.0
            for L in range(1, LMAX + 1):
                if j + L > min(M, hi): break
                v = d + logp(g, text[j:j + L]) + cross
                if v > Dn.get(j + L, NEG): Dn[j + L] = v; Bn[j + L] = (i, j, text[j:j + L])
                if (j + L) in bounds: cross += logcross
    # the loop over sorted(Di) misses keys added during iteration (skips); redo properly
    i, j = N, M
    if j not in D[N]: j = max(D[N], key=D[N].get)
    sc = D[N][j]; out = []
    while (i, j) != (0, 0):
        pi, pj, s = B[i][j]
        if pi != i: out.append((toks[pi], s))
        i, j = pi, pj
    out.reverse(); return sc, out
def train(letters, iters):
    counts = None
    for it in range(iters):
        if counts is None: logp = prior
        else:
            tot = {g: sum(c.values()) for g, c in counts.items()}
            def logp(g, s, counts=counts, tot=tot):
                c = counts.get(g); pr = prior(g, s)
                if not c: return pr - 2
                return math.log((c.get(s, 0) + 0.5 * math.exp(pr)) / (tot[g] + 0.5))
        newc = collections.defaultdict(collections.Counter); score = 0; aligns = []
        for L in letters:
            sc, al = align(*L, logp); score += sc; aligns.append(al)
            for t, s in al:
                if t[0] == 'G' and s: newc[t[1]][s] += 1
        tot_ = sum(sum(c.values()) for c in newc.values())
        agree = sum(c.most_common(1)[0][1] for c in newc.values()) / max(1, tot_)
        print(f'iter {it} score {score:.0f} aligned {tot_} top-share {agree:.3f}', file=sys.stderr, flush=True)
        stable = counts is not None and all(newc[g] == counts.get(g) for g in set(newc) | set(counts))
        counts = newc
        if stable: break
    return counts, aligns
if __name__ == '__main__':
    letters = [load(p) for p in sys.argv[2:]]
    counts, aligns = train(letters, int(os.environ.get('ITERS', 15)))
    with open(sys.argv[1] + '_align.txt', 'w') as f:
        for al in aligns:
            f.write(' '.join(f'{t[1]}={s or "∅"}' if t[0] == 'G' else f'"{t[1]}"' for t, s in al) + '\n\n')
    with open(sys.argv[1] + '_key.tsv', 'w') as f:
        f.write('group\tvalue\tn\tshare\talternatives\n')
        for g in sorted(counts, key=int):
            c = counts[g]; v, n = c.most_common(1)[0]; t = sum(c.values())
            f.write(f"{g}\t{v}\t{t}\t{n/t:.2f}\t{' '.join(f'{k}:{m}' for k, m in c.most_common(5)[1:])}\n")
