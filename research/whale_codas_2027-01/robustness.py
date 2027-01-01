"""Stricter controls for analyze.py. Usage: python robustness.py <data dir> <english.txt> <test> ; test = asym | lag | unit"""
import sys, os, json, re, collections, numpy as np, pandas as pd
from sklearn.neighbors import KNeighborsClassifier
D, EN, T = sys.argv[1:4]; rng = np.random.default_rng(2)
a = pd.read_csv(os.path.join(D, 'DominicaCodas.csv'), encoding='utf-8-sig'); d = pd.read_csv(os.path.join(D, 'sperm-whale-dialogues.csv'))
I9 = ['ICI%d' % i for i in range(1, 10)]; clean = a[~a.CodaType.str.contains('NOISE')].copy()
m = {n: KNeighborsClassifier(min(7, len(g))).fit(g[I9].values, g.CodaType) for n, g in clean.groupby('nClicks')}
d['sym'] = [m[n].predict([r])[0] if n in m else 'n11' for n, r in zip(d.nClicks, d[I9].values)]
d = d.sort_values(['REC', 'TsTo'], kind='stable').reset_index(drop=True)
# coarse symbols: tempo/variant number dropped (5R1, 5R2, 5R3 -> 5R), so tempo jitter at a category edge cannot make a "transition"
d['coarse'] = d.sym.str.replace(r'^(\d+[RD])\d$', r'\1', regex=True).replace({'1+31': '1+3x', '1+32': '1+3x'})
if T == 'asym':
    """Direction. Drift, mixing and category jitter look the same played backwards; word order does not.
    Statistic: sum (Nxy-Nyx)^2/(Nxy+Nyx), null: each stream reversed or not at random."""
    def mats(st):
        V = {x: i for i, x in enumerate(sorted({x for s in st for x in s}))}; M = np.zeros((len(st), len(V), len(V)))
        for k, s in enumerate(st):
            for x, y in zip(s, s[1:]): M[k, V[x], V[y]] += 1
        return M - M.transpose(0, 2, 1), (M + M.transpose(0, 2, 1)).sum(0)
    def asym(st, n=5000):
        A, S = mats(st); q = lambda A: float((A**2/np.where(S > 0, S, 1)).sum()/2)
        o = q(A.sum(0)); fl = A.reshape(len(A), -1); N = np.array([q((rng.choice([-1, 1], len(A))@fl).reshape(S.shape)) for _ in range(n)])
        return dict(stat=o, null=N.mean(), ratio=o/N.mean(), p=(1+(N >= o).sum())/(n+1), streams=len(st), transitions=int(S.sum()/2))
    def show(st):
        A, S = mats(st); V = sorted({x for s in st for x in s}); B = A.sum(0); r = []
        for i in range(len(V)):
            for j in range(i):
                if S[i, j]: r.append((B[i, j]**2/S[i, j], V[i], V[j], int((S[i, j]+B[i, j])/2), int((S[i, j]-B[i, j])/2)))
        for x in sorted(r, reverse=True)[:8]: print('   %s>%s %d, reverse %d  (%.1f)' % (x[1], x[2], x[3], x[4], x[0]))
    def nr(s): return [x for i, x in enumerate(s) if i == 0 or x != s[i-1]]
    w = ''.join(re.findall('[a-z]+', open(EN, encoding='utf-8').read().lower()[150000:]))
    for c in ('sym', 'coarse'):
        st = [nr(list(g[c])) for _, g in d.groupby(['REC', 'Whale'])]; st = [s for s in st if len(s) > 2]
        # split long streams in pieces so the sign-flip null has units of comparable size
        st = [s[i:i+12] for s in st for i in range(0, len(s), 12) if len(s[i:i+12]) > 2]
        print('codas', c, json.dumps(asym(st))); show(st)
        for x in sorted({y for s in st for y in s}):
            z = [nr([y for y in s if y != x]) for s in st]; z = [s for s in z if len(s) > 2]; r = asym(z, 1000)
            if r['p'] > .02: print('   without', x, 'p', round(r['p'], 3), 'ratio', round(r['ratio'], 2), 'transitions', r['transitions'])
        for day, _ in d.groupby(d.REC.str[:6]):
            z = [nr(list(g[c])) for _, g in d[d.REC.str[:6] != day].groupby(['REC', 'Whale'])]; z = [s[i:i+12] for s in z for i in range(0, len(s), 12) if len(s[i:i+12]) > 2]; r = asym(z, 1000)
            if r['p'] > .02: print('   without day', day, 'p', round(r['p'], 3), 'transitions', r['transitions'])
        h = []; i = 0
        for s in st: h.append(nr(w[i:i+len(s)])); i += len(s)
        print('english same shape', c, json.dumps(asym(h)))
if T == 'lag':
    """Does whale B match the coda A has just made, more than the coda A made 1, 2, 3 ... turns earlier or later? Slow drift predicts no peak at 0."""
    G = [g for _, g in d.groupby('REC') if g.Whale.nunique() > 1]
    for col in ('sym', 'coarse'):
        R = collections.defaultdict(list); U = collections.defaultdict(list)
        for g in G:
            w, t, s, du = g.Whale.values, g.TsTo.values, g[col].values, g.Duration.values
            own = {x: np.where(w == x)[0] for x in np.unique(w)}; pos = {i: k for x in own for k, i in enumerate(own[x])}
            for i in range(len(g)-1):
                if w[i] == w[i+1] or t[i+1]-t[i] >= 10: continue
                row = {}
                for L in range(-4, 5):
                    k = pos[i]+L; o = own[w[i]]
                    if 0 <= k < len(o): row[L] = (s[o[k]] == s[i+1], abs(du[o[k]]-du[i+1]))
                if len(row) == 9:
                    for L in row: R[L].append(row[L][0]); U[L].append(row[L][1])
        print(col, 'n', len(R[0]), 'match', {L: round(float(np.mean(R[L])), 3) for L in R}, 'dur diff', {L: round(float(np.median(U[L])), 4) for L in U})
        x = np.array(R[0], float)-np.mean([R[L] for L in (-3, -2, 2, 3)], axis=0); b = np.array_split(x, 60)
        bb = [np.concatenate([b[j] for j in rng.integers(0, 60, 60)]).mean() for _ in range(3000)]
        u = np.mean([U[L] for L in (-3, -2, 2, 3)], axis=0)-np.array(U[0]); b = np.array_split(u, 60); ub = [np.concatenate([b[j] for j in rng.integers(0, 60, 60)]).mean() for _ in range(3000)]
        print(' lag0 minus lag +-2,3: match', x.mean(), np.percentile(bb, [2.5, 97.5]), ' duration closer by (s)', u.mean(), np.percentile(ub, [2.5, 97.5]))
if T == 'unit':
    """Null for the group classifier: group labels permuted across recording dates."""
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import GroupKFold, cross_val_predict
    from sklearn.metrics import balanced_accuracy_score
    q = clean[clean.Unit != 'ZZZ'].copy(); q = q[q.Unit.isin([u for u, g in q.groupby('Unit') if len(g) >= 40 and g.Date.nunique() >= 3])]
    print('dates', q.Date.nunique(), 'dates with >1 unit', (q.groupby('Date').Unit.nunique() > 1).sum())
    X = q[['nClicks', 'Duration']+I9].values
    def sc(y): return balanced_accuracy_score(y, cross_val_predict(RandomForestClassifier(80, class_weight='balanced_subsample', min_samples_leaf=3, random_state=0, n_jobs=2), X, y, groups=q.Date, cv=GroupKFold(5)))
    o = sc(q.Unit.values); dm = q.groupby('Date').Unit.agg(lambda x: x.mode()[0]); N = []
    for _ in range(20): N.append(sc(q.Date.map(dict(zip(dm.index, rng.permutation(dm.values)))).values))
    print('observed', o, 'permuted mean', np.mean(N), 'max', max(N))
