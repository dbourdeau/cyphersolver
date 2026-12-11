"""d1_wordclass.py -- the language-side tests: word-class induction and word-level mutual information at distance.

Run: PYTHONUTF8=1 python d1_wordclass.py        (about 3 minutes; the b5 generators take ~1 minute)
Writes results/d1.json and results/d1.md.  All output is unvalidated until reviewed.

Question: does the text carry the distributional word-class structure (function words, POS-like classes,
syntactic dependency at short range) that every natural-language text carries, at manuscript length?

Test 1, class-bigram MI.  Split the stream in halves.  On the first half take the V most frequent types, build
left and right context count vectors over those types (+ an OTHER column), PPMI, SVD to 20 dims, spherical-ish
k-means into k classes (types outside the vocabulary form one extra class).  On the SECOND half compute
I(C_i ; C_i+1) in bits and subtract the mean over 200 shuffles of that half (same class marginals, order
destroyed).  The excess is syntax-like structure the classes capture on held-out text; it is not inflated by
fitting because the classes never saw the test half.
Test 2, word-level MI at lag d = 1..50 over the top-V types + OTHER, minus the shuffle null, in bits and as a
fraction of H(word).
Positive controls: the same test on Latin, English, Italian books (34,774 tokens each), and on a word-bigram
Markov chain trained on the Voynich text itself (class structure present by construction: shows the test can see
a structure of that size).  Nulls: Voynich tokens shuffled globally and within pages.  Generators: the b5
meaningless candidate G (drifting autocopist), the b5 meaningful candidate C (verbose slot cipher of Latin), the
a4 autocopist, and an order-3 character chain trained on Voynichese.
"""
import os, sys, re, json, math, random, time, collections
import numpy as np
from sklearn.cluster import KMeans

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import b2_longrange as b2
import a4_selfcitation as a4
import b5_generators as g5

RES = os.path.join(_HERE, 'results')
V = 300; KS = (6, 12, 24); N_SHUF = 200; LAGS = (1, 2, 3, 4, 5, 8, 12, 20, 35, 50)
T0 = time.time()
def log(*a): print('[%6.1fs]' % (time.time() - T0), *a, flush=True)


def mi_bits(x, y, nx, ny):
    """plug-in mutual information (bits) of two aligned int arrays."""
    joint = np.bincount(x * ny + y, minlength=nx * ny).reshape(nx, ny).astype(float)
    n = joint.sum()
    if n == 0: return 0.0
    p = joint / n; px = p.sum(1, keepdims=True); py = p.sum(0, keepdims=True)
    nz = p > 0
    return float((p[nz] * np.log2(p[nz] / (px @ py)[nz])).sum())


def ent_bits(x, n):
    c = np.bincount(x, minlength=n).astype(float); p = c[c > 0] / c.sum()
    return float(-(p * np.log2(p)).sum())


def shuffle_null(seq, nsym, pairs_fn, n_shuf, rng):
    vals = []
    for _ in range(n_shuf):
        s = seq.copy(); rng.shuffle(s); vals.append(pairs_fn(s))
    return float(np.mean(vals)), float(np.std(vals))


def build_vocab(tokens, v):
    c = collections.Counter(tokens)
    return {w: i for i, (w, _) in enumerate(c.most_common(v))}


def class_test(tokens, k, rng_seed=0):
    n = len(tokens); h = n // 2
    train, test = tokens[:h], tokens[h:]
    voc = build_vocab(train, V); nv = len(voc); O = nv       # OTHER index
    tr = np.array([voc.get(w, O) for w in train]); te = np.array([voc.get(w, O) for w in test])
    # context counts over the training half
    L = np.zeros((nv, nv + 1)); R = np.zeros((nv, nv + 1))
    for a, b in zip(tr[:-1], tr[1:]):
        if a < nv: R[a, b] += 1
        if b < nv: L[b, a] += 1
    def ppmi(M):
        tot = M.sum(); r = M.sum(1, keepdims=True); c = M.sum(0, keepdims=True)
        with np.errstate(divide='ignore', invalid='ignore'):
            P = np.log2(M * tot / (r @ c)); P[~np.isfinite(P)] = 0
        return np.maximum(P, 0)
    X = np.hstack([ppmi(L), ppmi(R)])
    u, s, vt = np.linalg.svd(X, full_matrices=False)
    Z = u[:, :20] * s[:20]; Z /= (np.linalg.norm(Z, axis=1, keepdims=True) + 1e-9)
    out = []
    rng = random.Random(rng_seed)
    for seed in range(5):
        km = KMeans(n_clusters=k, n_init=5, random_state=seed).fit(Z)
        lab = np.append(km.labels_, k)                      # OTHER class = k
        c = lab[te]; nc = k + 1
        f = lambda s: mi_bits(s[:-1], s[1:], nc, nc)
        real = f(c); nm, ns = shuffle_null(c, nc, f, N_SHUF // 4, np.random.default_rng(seed))
        out.append({'mi': real, 'null': nm, 'sd': ns, 'excess': real - nm, 'z': (real - nm) / ns if ns else 0.0,
                    'H_class': ent_bits(c, nc)})
    cov = float(np.mean(te < nv))
    ex = float(np.mean([o['excess'] for o in out])); z = float(np.mean([o['z'] for o in out]))
    hc = float(np.mean([o['H_class'] for o in out]))
    return {'k': k, 'excess_bits': ex, 'z': z, 'excess_over_Hclass': ex / hc if hc else 0.0, 'coverage': cov}


def lag_test(tokens, rng_seed=1):
    voc = build_vocab(tokens, V); nv = len(voc)
    x = np.array([voc.get(w, nv) for w in tokens]); nc = nv + 1
    Hw = ent_bits(x, nc)
    res = {}
    rng = np.random.default_rng(rng_seed)
    shufs = []
    for _ in range(40):
        s = x.copy(); rng.shuffle(s); shufs.append(s)
    for d in LAGS:
        real = mi_bits(x[:-d], x[d:], nc, nc)
        nulls = [mi_bits(s[:-d], s[d:], nc, nc) for s in shufs]
        res[d] = {'excess': real - float(np.mean(nulls)), 'z': (real - float(np.mean(nulls))) / (float(np.std(nulls)) or 1.0)}
    return {'H_word': Hw, 'lags': res}


def bigram_chain(tokens, n, rng):
    """word-bigram Markov chain trained on `tokens`: class/syntax structure of exactly the training text's
    first-order kind, none beyond."""
    nxt = collections.defaultdict(list)
    for a, b in zip(tokens[:-1], tokens[1:]): nxt[a].append(b)
    w = rng.choice(tokens); out = []
    for _ in range(n):
        out.append(w); w = rng.choice(nxt[w]) if nxt.get(w) else rng.choice(tokens)
    return out


def char_chain(tokens, n, rng, order=3):
    tab = collections.defaultdict(list)
    for w in tokens:
        s = '^' * order + w + '$'
        for i in range(order, len(s)): tab[s[i - order:i]].append(s[i])
    out = []
    while len(out) < n:
        ctx = '^' * order; w = ''
        while True:
            ch = rng.choice(tab[ctx]);
            if ch == '$' or len(w) > 15: break
            w += ch; ctx = (ctx + ch)[-order:]
        if w: out.append(w)
    return out


def flatten(pages):
    return [w for p in pages for ln in p['lines'] for w in (ln['words'] if isinstance(ln, dict) else ln)]


def main():
    rng = random.Random(20261129)
    folios, _, _ = b2.load_voynich()
    voy = [w for d in folios for w in d['tokens']]; N = len(voy)
    A = [w for d in folios if d['lang'] == 'A' for w in d['tokens']]
    B = [w for d in folios if d['lang'] == 'B' for w in d['tokens']]
    streams = collections.OrderedDict()
    streams['voynich'] = voy
    streams['voynich_A'] = A; streams['voynich_B'] = B
    for nm in ('latin', 'english', 'italian'): streams[nm] = b2.load_corpus(nm, N)
    sh = voy[:]; rng.shuffle(sh); streams['voynich_global_shuffle'] = sh
    ps = []
    for d in folios:
        t = d['tokens'][:]; rng.shuffle(t); ps += t
    streams['voynich_page_shuffle'] = ps
    streams['char_chain3_on_voynich'] = char_chain(voy, N, rng)
    streams['word_bigram_chain_on_voynich'] = bigram_chain(voy, N, rng)
    streams['word_bigram_chain_on_english'] = bigram_chain(streams['english'], N, rng)
    log('building generators')
    P = json.load(open(os.path.join(_HERE, 'b5_params.json')))
    skel = a4.skeleton(a4.load_zl() if False else g5.real_pages())
    streams['autocopist_a4'] = flatten(a4.Autocopist(19).generate(skel))
    streams['G_drift_autocopist'] = flatten(g5.make_G(1, **P['G']['params']))
    streams['C_slot_cipher_latin'] = flatten(g5.make_C(1, **P['C']['params']))
    out = collections.OrderedDict()
    for name, toks in streams.items():
        toks = [t for t in toks if t]
        r = {'tokens': len(toks), 'types': len(set(toks)), 'class': [class_test(toks, k) for k in KS],
             'lag': lag_test(toks)}
        out[name] = r
        log(name, len(toks), 'k=12 excess %.4f z %.1f' % (r['class'][1]['excess_bits'], r['class'][1]['z']),
            'lag1 %.4f lag5 %.4f lag20 %.4f' % tuple(r['lag']['lags'][d]['excess'] for d in (1, 5, 20)))
    json.dump(out, open(os.path.join(RES, 'd1.json'), 'w'), indent=1)
    write_md(out)


def write_md(out):
    L = ['# d1: word-class induction and word-level MI at distance', '',
         'Script `d1_wordclass.py`. Classes are fitted on the first half of each stream and scored on the second; '
         'excess = held-out I(C_i;C_i+1) minus the shuffled-order null, in bits. V=%d. All output unvalidated until review.' % V, '',
         '## 1. Class-bigram MI on held-out text', '',
         '| stream | tokens | types | coverage | excess k=6 | k=12 | k=24 | z (k=12) | excess/H(class), k=12 |', '|---|---|---|---|---|---|---|---|---|']
    for n, r in out.items():
        c = r['class']
        L.append('| %s | %d | %d | %.2f | %.4f | %.4f | %.4f | %.1f | %.3f |' % (n, r['tokens'], r['types'], c[1]['coverage'],
                 c[0]['excess_bits'], c[1]['excess_bits'], c[2]['excess_bits'], c[1]['z'], c[1]['excess_over_Hclass']))
    L += ['', '## 2. Word-level MI at lag d (excess over shuffle null, bits; z in brackets)', '',
          '| stream | H(word) | ' + ' | '.join('d=%d' % d for d in LAGS) + ' |', '|---|---|' + '---|' * len(LAGS)]
    for n, r in out.items():
        lg = r['lag']['lags']
        L.append('| %s | %.2f | ' % (n, r['lag']['H_word']) + ' | '.join('%.4f (%.0f)' % (lg[d]['excess'], lg[d]['z']) for d in LAGS) + ' |')
    open(os.path.join(RES, 'd1.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
