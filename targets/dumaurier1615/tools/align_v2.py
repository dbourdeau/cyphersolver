"""Clé A v2 : EM dur (Viterbi) chiffre/glose transcrits séparément, contrainte de position x (méthode #1441).
Données : cle/v2/chiffre/*.tsv, cle/v2/glose/*.tsv ; rattachement et couverture = tools/mesure_v2.py (mêmes règles que la mesure).
Initialisation : KEY-A-FABLE-0912-NON-GELEE.tsv (statuts sûr/probable), pseudo-comptes à l'itération 0 seulement.
usage : python3 -I tools/align_v2.py [--cv] [--out KEY.tsv]"""
import sys, os, re, csv, glob, math, collections, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); import mesure_v2 as M

ALIAS = {}
LETTERS = {'L1': ['v409', 'v410'], 'L2': ['v411', 'v412'], 'L3': ['v415', 'v416'], 'L5': ['v421', 'v422', 'v423'], 'L6': ['v424', 'v425']}
NUM = re.compile(r'^~?\d+$')
XPEN, SKIPL, NULLC, MINATT = 1 / 45.0, -4.0, -3.0, 2


def files():
    return sorted(glob.glob(ROOT + '/cle/v2/chiffre/*.tsv')), sorted(glob.glob(ROOT + '/cle/v2/glose/*.tsv'))


def build(pages):
    C, G = files()
    B = M.build(pages, C, G, ALIAS)
    ps = set(pages)
    rows = [R for R in B['rows'] if R['page'] in ps]; words = [w for w in B['words'] if w['page'] in ps]
    B.update(rows=rows, words=words, toks=[t[2] for R in rows for t in M.covered(R)], gl=''.join(w['w'] for w in words),
             n_tok_all=sum(len(R['toks']) for R in rows), n_tok_cov=sum(len(M.covered(R)) for R in rows))
    return B


def rows_of(pages):
    B = build(pages)
    out = []
    for R in B['rows']:
        if not R['words']: continue
        toks = [(t[2], t[0]) for t in M.covered(R)]
        letters = []
        for w in sorted(R['words'], key=lambda w: w['x0']):
            n = len(w['w'])
            for i, ch in enumerate(w['w']):
                letters.append((ch, w['x0'] + (w['x1'] - w['x0']) * (i + .5) / n))
        if toks and letters: out.append((R['page'], R['id'], toks, letters))
    return out, B


def seed():
    S = collections.defaultdict(collections.Counter)
    for r in csv.reader(open(ROOT + '/cle/KEY-A-FABLE-0912-NON-GELEE.tsv'), delimiter='\t'):
        if not r or r[0].startswith('#') or len(r) < 3: continue
        if r[2] in ('sûr', 'probable') and r[1]: S[ALIAS.get(r[0], r[0])][r[1]] += 2
    S['pbar'] = S['rho']
    return S


def logp(c, t, s):
    if s == '': return NULLC
    N = sum(c[t].values()); L = len(s)
    pl = ([0.0, 0.3, 0.3, 0.2, 0.1, 0.05, 0.03, 0.02][L] if L < 8 else 0.0) if NUM.match(t) else ([0, 0.9, 0.08, 0.02][L] if L < 4 else 0)
    if pl == 0: return -1e9
    return math.log((c[t][s] + 0.3 * pl * (1 / 22) ** L) / (N + 0.3))


def align(c, toks, letters):
    n, m = len(toks), len(letters); NEG = -1e18
    S = [[NEG] * (m + 1) for _ in range(n + 1)]; B = [[None] * (m + 1) for _ in range(n + 1)]
    S[0][0] = 0
    for j in range(1, m + 1): S[0][j] = SKIPL * j; B[0][j] = ('L',)
    for i in range(1, n + 1):
        t, xt = toks[i - 1]; K = 7 if NUM.match(t) else 3
        for j in range(m + 1):
            best, arg = NEG, None
            for k in range(0, min(K, j) + 1):
                pv = S[i - 1][j - k]
                if pv <= NEG / 2: continue
                s = ''.join(ch for ch, _ in letters[j - k:j])
                sc = pv + logp(c, t, s)
                if k: sc -= XPEN * abs(xt - sum(x for _, x in letters[j - k:j]) / k)
                if sc > best: best, arg = sc, ('T', k)
            if j and S[i][j - 1] + SKIPL > best: best, arg = S[i][j - 1] + SKIPL, ('L',)
            S[i][j], B[i][j] = best, arg
    i, j, out = n, m, []
    while i > 0:
        a = B[i][j]
        if a[0] == 'T':
            k = a[1]; out.append((toks[i - 1][0], ''.join(ch for ch, _ in letters[j - k:j]))); i -= 1; j -= k
        else: j -= 1
    return out


def train(rows, iters=8):
    c = seed()
    for it in range(iters):
        new = collections.defaultdict(collections.Counter)
        for p, k, toks, letters in rows:
            for t, s in align(c, toks, letters): new[t][s] += 1
        c = new
    return c


def key_of(c):
    K = {}
    for t, cc in c.items():
        tot = sum(cc.values()); (v, n), = cc.most_common(1)
        if n >= MINATT and n / tot >= 0.34: K[t] = v
    return K


def cv(out=sys.stdout):
    C, G = files(); allS = []
    tl = td = 0
    for L, pages in LETTERS.items():
        tr = [r for L2, p2 in LETTERS.items() if L2 != L for r in rows_of(p2)[0]]
        K = key_of(train(tr))
        B = build(pages)
        s, rec, nd = M.score(K, B['toks'], B['gl'])
        W = M.witnesses(K, B['toks'], B['gl'])
        tl += s * nd; td += nd
        print(f'CV {L}: jetons_gloses={B["n_tok_cov"]}/{B["n_tok_all"]} car_dec={nd} car_glose={len(B["gl"])} S={s:.3f} rappel={rec:.3f} '
              f'temoins max={max(W):.3f} moy={sum(W)/len(W):.3f} cle={len(K)}', file=out)
    print(f'CV poolée (pondérée) S={tl/max(td,1):.3f}', file=out)


if __name__ == '__main__':
    ALIAS.update({'pbar': 'rho', 'k': 'R'})
    if '--cv' in sys.argv: cv()
    if '--out' in sys.argv:
        f = sys.argv[sys.argv.index('--out') + 1]
        rows = [r for p in LETTERS.values() for r in rows_of(p)[0]]
        c = train(rows); K = key_of(c)
        with open(f, 'w') as o:
            o.write('#label\tvaleur\tattestations\n')
            for t in sorted(K, key=lambda x: (not NUM.match(x), x)):
                o.write(f"{t}\t{K[t]}\t{' '.join(f'{v or chr(8709)}:{n}' for v, n in c[t].most_common(5))}\n")
        print(len(K), 'labels')
