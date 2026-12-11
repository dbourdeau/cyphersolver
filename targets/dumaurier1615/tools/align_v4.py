"""Clé A v4 (09/12 soir) : alignement MOT PAR MOT + dictionnaire des nombres appris à part.
Différences avec align_v2/v3 :
 - entraînement sur TOUS les jetons de la rangée (pas seulement ceux sous la fenêtre de couverture) ; un jeton peut rester sans lettre
   (glose lacunaire) avec pénalité SKIPT ; une lettre de glose peut rester sans jeton (SKIPL) ;
 - frontières de mots : un jeton-lettre ne chevauche pas deux mots ; un nombre peut couvrir un mot entier ou une syllabe (1-12 lettres) ;
 - position x : décalage propre à chaque rangée (médiane), puis pénalité douce XPEN ;
 - clé lettre par lettre (signes, 1-2 lettres) et dictionnaire des nombres (nombre -> syllabe/mot) extraits séparément
   (MINATT_SIG / MINATT_NUM attestations, part >= RATIO).
Score de validation = tools/mesure_v2.py inchangé (règle fixée avant la v2). usage : python3 -I tools/align_v4.py [--cv] [--out KEY.tsv] [--pairs PAIRS.tsv]"""
import sys, os, re, glob, math, collections, statistics
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); import mesure_v2 as M
ALIAS = {'pbar': 'rho', 'k': 'R'}
LETTERS = {'L1': ['v409', 'v410'], 'L2': ['v411', 'v412'], 'L3': ['v415', 'v416'], 'L5': ['v421', 'v422', 'v423'], 'L6': ['v424', 'v425']}
GD = os.environ.get('GLOSE_DIR') or os.path.join(ROOT, 'cle/v4/glose')  # = Fable 0912 sans la ligne doublée v411 D-2L1
NUM = re.compile(r'^~?\d+$')
XPEN, SKIPL, SKIPT, NULLC = 1 / 80.0, -3.5, -4.5, -3.0
MINATT_SIG, MINATT_NUM, RATIO = 3, 2, 0.6  # retenus par balayage CV (09/12 soir)
RATIO_NUM = 0.5  # si fixé : seuil de part propre aux nombres
ITERS = 8


def files():
    return sorted(glob.glob(ROOT + '/cle/v2/chiffre/*.tsv')), sorted(glob.glob(GD + '/*.tsv'))


def build(pages):
    C, G = files()
    B = M.build(pages, C, G, ALIAS)
    ps = set(pages)
    rows = [R for R in B['rows'] if R['page'] in ps]; words = [w for w in B['words'] if w['page'] in ps]
    B.update(rows=rows, words=words, toks=[t[2] for R in rows for t in M.covered(R)], gl=''.join(w['w'] for w in words),
             n_tok_all=sum(len(R['toks']) for R in rows), n_tok_cov=sum(len(M.covered(R)) for R in rows))
    return B


def rows_of(pages):
    """[(page, id, toks[(lab,x)], letters[(ch,x,word_index,pos_in_word,len_word)], words)]"""
    B = build(pages); out = []
    for R in B['rows']:
        if not R['words']: continue
        ws = sorted(R['words'], key=lambda w: w['x0'])
        letters = []
        for wi, w in enumerate(ws):
            n = len(w['w'])
            for i, ch in enumerate(w['w']):
                letters.append((ch, w['x0'] + (w['x1'] - w['x0']) * (i + .5) / n, wi, i, n))
        toks = [(t[2], t[0]) for t in R['toks']]
        if toks and letters: out.append((R['page'], R['id'], toks, letters, [w['w'] for w in ws]))
    return out


def seed():
    import csv
    S = collections.defaultdict(collections.Counter)
    for r in csv.reader(open(ROOT + '/cle/KEY-A-FABLE-0912-NON-GELEE.tsv'), delimiter='\t'):
        if not r or r[0].startswith('#') or len(r) < 3: continue
        if r[2] in ('sûr', 'probable') and r[1]: S[ALIAS.get(r[0], r[0])][r[1]] += 2
    return S


PLN = [0.0, 0.10, 0.25, 0.22, 0.15, 0.10, 0.07, 0.04, 0.03, 0.02, 0.01, 0.005, 0.005]


def logp(c, t, s):
    if s == '': return NULLC
    N = sum(c[t].values()); L = len(s)
    if NUM.match(t): pl = PLN[L] if L < len(PLN) else 0
    else: pl = [0, 0.92, 0.07, 0.01][L] if L < 4 else 0
    if pl == 0: return -1e9
    return math.log((c[t][s] + 0.3 * pl * (1 / 22) ** L) / (N + 0.3))


def align(c, toks, letters, shift=0.0):
    n, m = len(toks), len(letters); NEG = -1e18
    S = [[NEG] * (m + 1) for _ in range(n + 1)]; Bk = [[None] * (m + 1) for _ in range(n + 1)]
    S[0][0] = 0
    for j in range(1, m + 1): S[0][j] = SKIPL * j; Bk[0][j] = ('L',)
    for i in range(1, n + 1):
        t, xt = toks[i - 1]; xt -= shift; num = bool(NUM.match(t)); K = 12 if num else 3
        for j in range(m + 1):
            best, arg = S[i - 1][j] + SKIPT, ('S',)
            for k in range(1, min(K, j) + 1):
                pv = S[i - 1][j - k]
                if pv <= NEG / 2: continue
                seg = letters[j - k:j]
                if seg[0][2] != seg[-1][2]: break  # pas à cheval sur deux mots
                s = ''.join(l[0] for l in seg)
                sc = pv + logp(c, t, s) - XPEN * abs(xt - sum(l[1] for l in seg) / k)
                if sc > best: best, arg = sc, ('T', k)
            if j and S[i][j - 1] + SKIPL > best: best, arg = S[i][j - 1] + SKIPL, ('L',)
            S[i][j], Bk[i][j] = best, arg
    i, j, out = n, m, []
    while i > 0 or j > 0:
        a = Bk[i][j]
        if a[0] == 'T':
            k = a[1]; out.append((toks[i - 1][0], letters[j - k:j], toks[i - 1][1])); i -= 1; j -= k
        elif a[0] == 'S': out.append((toks[i - 1][0], [], toks[i - 1][1])); i -= 1
        else: j -= 1
    return out[::-1]


def row_shift(al):
    d = [x - sum(l[1] for l in seg) / len(seg) for t, seg, x in al if seg]
    return statistics.median(d) if d else 0.0


def train(rows, iters=ITERS, ret_align=False):
    c = seed(); shifts = {}
    for it in range(iters):
        new = collections.defaultdict(collections.Counter); A = []
        for r in rows:
            p, k, toks, letters, ws = r
            al = align(c, toks, letters, shifts.get((p, k), 0.0))
            if it >= 1: shifts[(p, k)] = row_shift(al) if it == 1 else shifts.get((p, k), 0.0)
            for t, seg, x in al:
                new[t][''.join(l[0] for l in seg)] += 1
            A.append((r, al))
        c = new
    return (c, A) if ret_align else c


def key_of(c):
    K = {}
    for t, cc in c.items():
        cc = collections.Counter({v: n for v, n in cc.items() if v != ''})  # non-alignés ignorés (glose lacunaire)
        if not cc: continue
        tot = sum(cc.values()); (v, n), = cc.most_common(1)
        isn = bool(NUM.match(t)); rr = RATIO_NUM if (isn and RATIO_NUM is not None) else RATIO
        if n >= (MINATT_NUM if isn else MINATT_SIG) and n / tot >= rr: K[t] = v
    return K


def cv(out=sys.stdout, nwit=M.NWIT):
    tl = td = 0; res = {}
    for L, pages in LETTERS.items():
        tr = [r for L2, p2 in LETTERS.items() if L2 != L for r in rows_of(p2)]
        K = key_of(train(tr))
        B = build(pages)
        s, rec, nd = M.score(K, B['toks'], B['gl'])
        W = M.witnesses(K, B['toks'], B['gl'], n=nwit)
        tl += s * nd; td += nd; res[L] = (s, max(W))
        print(f'CV {L}: jetons_gloses={B["n_tok_cov"]}/{B["n_tok_all"]} car_dec={nd} car_glose={len(B["gl"])} S={s:.3f} rappel={rec:.3f} '
              f'temoins max={max(W):.3f} moy={sum(W)/len(W):.3f} marge={s-max(W):.3f} cle={len(K)}', file=out)
    print(f'CV poolée (pondérée) S={tl/max(td,1):.3f}', file=out)
    return res


def write_key(f, c):
    K = key_of(c)
    with open(f, 'w') as o:
        o.write('#label\tvaleur\tattestations (v4, mot par mot ; ∅ = jeton laissé sans lettre)\n')
        for t in sorted(K, key=lambda x: (not NUM.match(x), x)):
            o.write(f"{t}\t{K[t]}\t{' '.join(f'{v or chr(8709)}:{n}' for v, n in c[t].most_common(6))}\n")
    return K


if __name__ == '__main__':
    if '--cv' in sys.argv: cv()
    if '--out' in sys.argv or '--pairs' in sys.argv:
        rows = [r for p in LETTERS.values() for r in rows_of(p)]
        c, A = train(rows, ret_align=True)
        if '--out' in sys.argv: print(len(write_key(sys.argv[sys.argv.index('--out') + 1], c)), 'labels')
        if '--pairs' in sys.argv:
            with open(sys.argv[sys.argv.index('--pairs') + 1], 'w') as o:
                o.write('page\trangee\tmot\tjetons_alignes\n')
                for (p, k, toks, letters, ws), al in A:
                    per = collections.defaultdict(list)
                    for t, seg, x in al:
                        if seg: per[seg[0][2]].append(f"{t}={''.join(l[0] for l in seg)}")
                    for wi, w in enumerate(ws):
                        o.write(f"{p}\t{k}\t{w}\t{' '.join(per[wi])}\n")
