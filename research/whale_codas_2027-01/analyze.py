"""Sperm whale codas tested as if they were an unknown cipher. Usage: python analyze.py <data dir> <out.json> <english.txt>
Data: github.com/pratyushasharma/sw-combinatoriality, data/ (not copied here: the repository has no licence file)."""
import sys, os, json, math, collections
import numpy as np, pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GroupKFold, StratifiedKFold, cross_val_predict
from sklearn.metrics import balanced_accuracy_score, accuracy_score
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from lang import lm
D = sys.argv[1]; OUT = {}; rng = np.random.default_rng(1)
NPERM = 1000
a = pd.read_csv(os.path.join(D, 'DominicaCodas.csv'), encoding='utf-8-sig')
d = pd.read_csv(os.path.join(D, 'sperm-whale-dialogues.csv'))
def put(k, v): OUT[k] = v; print(k, json.dumps(v, default=float), flush=True)

# ---------- symbols: nearest labelled neighbours on (ICIs), within click count
I9 = ['ICI%d' % i for i in range(1, 10)]
clean = a[~a.CodaType.str.contains('NOISE')].copy()
from sklearn.neighbors import KNeighborsClassifier
def knn_fit(t): return {n: KNeighborsClassifier(min(7, len(g))).fit(g[I9], g.CodaType) for n, g in t.groupby('nClicks')}
def knn_pred(m, t): return np.array([m[n].predict(pd.DataFrame([r], columns=I9))[0] if n in m else 'n%d' % min(n, 11)
                                    for n, r in zip(t.nClicks, t[I9].values)])
hit = []
for tr, te in GroupKFold(5).split(clean, groups=clean.Date):
    p = knn_pred(knn_fit(clean.iloc[tr]), clean.iloc[te]); hit += list(p == clean.iloc[te].CodaType.values)
put('symboliser_heldout_accuracy', np.mean(hit))
d['sym'] = knn_pred(knn_fit(clean), d); d['tag'] = d.REC.str.split('_').str[0]
d['day'] = d.tag.str.slice(0, 6)
d = d.sort_values(['REC', 'TsTo'], kind='stable').reset_index(drop=True)
put('dialogues', dict(codas=len(d), recs=d.REC.nunique(), days=d.day.nunique(), top=d.sym.value_counts().head(8).to_dict(), types=d.sym.nunique()))

def H(x): p = np.array(list(collections.Counter(x).values()), float); p /= p.sum(); return float(-(p*np.log2(p)).sum())

# ---------- human text for comparison
eng = lm.norm(open(sys.argv[3], encoding='utf-8', errors='ignore').read(), 'modern') if len(sys.argv) > 3 else None
raw = open(sys.argv[3], encoding='utf-8', errors='ignore').read().lower()
raw = raw[len(raw)//5:]
import re
words = re.findall(r"[a-z]+", raw); letters = [c for c in ''.join(words)]

# ---------- 1 frequency
def freq(x):
    c = np.array(sorted(collections.Counter(x).values(), reverse=True), float)
    return dict(n=len(x), types=len(c), H=H(x), evenness=H(x)/math.log2(len(c)), top1=c[0]/c.sum(), zipf_slope=float(np.polyfit(np.log(np.arange(1, len(c)+1)), np.log(c), 1)[0]))
put('freq_codas', freq(list(clean.CodaType))); put('freq_english_letters', freq(letters[:len(clean)])); put('freq_english_words', freq(words[:len(clean)]))

# ---------- 2 sequence information, held out. Streams: one whale within one exchange
def streams(df, drop_repeats=False):
    out = []
    for (r, w), g in df.groupby(['REC', 'Whale'], sort=False):
        s = list(g.sym)
        if drop_repeats: s = [x for i, x in enumerate(s) if i == 0 or x != s[i-1]]
        if len(s) > 1: out.append((g.day.iloc[0], s))
    return out
def cv_bits(st, folds=5):
    """bits per symbol held out by recording day: unigram, repeat-or-unigram, bigram, trigram (interpolated). Scored on positions >= 1"""
    V = sorted({x for _, s in st for x in s}); nV = len(V); days = sorted({k for k, _ in st})
    f = {k: i % folds for i, k in enumerate(np.random.default_rng(0).permutation(days))}; L = np.zeros(4); N = 0
    for k in range(folds):
        u = collections.Counter(); b = collections.defaultdict(collections.Counter); t = collections.defaultdict(collections.Counter); rep = [1, 1]
        for dd, s in st:
            if f[dd] == k: continue
            for i, x in enumerate(s):
                u[x] += 1
                if i: b[s[i-1]][x] += 1; rep[x == s[i-1]] += 1
                if i > 1: t[(s[i-2], s[i-1])][x] += 1
        nu = sum(u.values()); pr = rep[1]/sum(rep); pu = lambda x: (u[x]+.5)/(nu+.5*nV)
        for dd, s in st:
            if f[dd] != k: continue
            for i in range(1, len(s)):
                x, y = s[i], s[i-1]
                p0 = pu(x); pq = pr if x == y else (1-pr)*p0/(1-pu(y))
                cb = b[y]; nb = sum(cb.values()); p2 = (cb[x]+5*p0)/(nb+5)
                ct = t[(s[i-2], y)] if i > 1 else {}; nt = sum(ct.values()); p3 = (ct.get(x, 0)+5*p2)/(nt+5)
                L -= np.log2([p0, pq, p2, p3]); N += 1
    return dict(zip(['unigram', 'repeat', 'bigram', 'trigram'], L/N), n=N)
def shuf(st, r): return [(k, list(r.permutation(s))) for k, s in st]
def norep_shuf(st, r):
    """shuffle inside each stream with no adjacent repeats, by random swaps"""
    out = []
    for k, s in st:
        s = list(s); n = len(s)
        for _ in range(20*n if n > 2 else 0):
            i, j = r.integers(0, n, 2); s[i], s[j] = s[j], s[i]
            if any(0 <= q < n-1 and s[q] == s[q+1] for q in (i-1, i, j-1, j)): s[i], s[j] = s[j], s[i]
        out.append((k, s))
    return out
def seqtest(name, st, sh, n=200):
    o = cv_bits(st); o['gain_bi'] = o['unigram']-o['bigram']; o['gain_bi_over_repeat'] = o['repeat']-o['bigram']; o['gain_tri'] = o['bigram']-o['trigram']
    R = [cv_bits(sh(st, rng)) for _ in range(n)]
    nb = np.array([x['unigram']-x['bigram'] for x in R])
    o.update(shuffle_gain_bi=nb.mean(), shuffle_p=(1+(nb >= o['gain_bi']).sum())/(n+1)); put(name, o)
st = streams(d); st0 = streams(d, True)
seqtest('seq_codas', st, shuf); seqtest('seq_codas_repeats_removed', st0, norep_shuf)
def human(seq, st):
    out = []; i = 0
    for k, s in st: out.append((k, seq[i:i+len(s)])); i += len(s)
    return out
seqtest('seq_english_letters_same_shape', human(letters, st), shuf)
top = {w for w, _ in collections.Counter(words).most_common(len({x for _, s in st for x in s})-1)}
seqtest('seq_english_words_same_shape', human([w if w in top else '*' for w in words], st), shuf)

# ---------- 3 exchange between whales
pairs = []
for r, g in d.groupby('REC', sort=False):
    w, s, t, du, n = g.Whale.values, g.sym.values, g.TsTo.values, g.Duration.values, g.nClicks.values
    for i in range(len(g)-1):
        if w[i] != w[i+1] and t[i+1]-t[i] < 10: pairs.append((r, i, s[i] == s[i+1], t[i+1]-t[i]))
put('turns', dict(cross_whale=len(pairs), same_type=np.mean([p[2] for p in pairs]), median_gap_s=np.median([p[3] for p in pairs]), within_2s=np.mean([p[3] < 2 for p in pairs])))
# circular shift of one whale's sequence against the others, keeps each whale's own order and repetition
def match(df, r=None):
    m = []; dd = []
    for _, g in df:
        w, t = g.Whale.values, g.TsTo.values; s = g.sym.values.copy(); du = g.Duration.values.copy()
        if r is not None:
            for x in np.unique(w):
                ix = np.where(w == x)[0]
                if len(ix) > 1: k = r.integers(1, len(ix)); s[ix] = np.roll(s[ix], k); du[ix] = np.roll(du[ix], k)
        q = (w[1:] != w[:-1]) & (np.diff(t) < 10); e = s[1:] == s[:-1]
        m += list(e[q]); dd += list(np.abs(np.diff(du))[q & e])
    return np.mean(m), np.mean(dd)
G = [(r, g) for r, g in d.groupby('REC') if g.Whale.nunique() > 1]
o = match(G); N = np.array([match(G, rng) for _ in range(NPERM)])
put('matching', dict(same_type=o[0], null_same_type=N[:, 0].mean(), p_type=(1+(N[:, 0] >= o[0]).sum())/(NPERM+1), dur_diff_s=o[1], null_dur_diff_s=N[:, 1].mean(), p_dur=(1+(N[:, 1] <= o[1]).sum())/(NPERM+1)))

# ---------- 4 who is speaking: held out by recording date
def who(name, df, col):
    c = [x for x, g in df.groupby(col) if len(g) >= 40 and g.Date.nunique() >= 3]; q = df[df[col].isin(c)]
    X = q[['nClicks', 'Duration']+I9]; y = q[col]; res = dict(n=len(q), classes=len(c), chance=1/len(c))
    rf = RandomForestClassifier(300, class_weight='balanced_subsample', min_samples_leaf=3, random_state=0, n_jobs=-1)
    for lab, cv, gr in (('random_split', StratifiedKFold(5, shuffle=True, random_state=0), None), ('held_out_dates', GroupKFold(5), q.Date)):
        res[lab] = balanced_accuracy_score(y, cross_val_predict(rf, X, y, groups=gr, cv=cv))
    put(name, res)
who('who_clan', clean, 'Clan'); who('who_unit', clean[clean.Unit != 'ZZZ'], 'Unit')
idk = clean[clean.IDN.str.fullmatch(r'\d{4}') & (clean.IDN != '9999')]
who('who_whale', idk, 'IDN')
who('who_whale_1+1+3_only', idk[idk.CodaType == '1+1+3'], 'IDN')

# ---------- 5 linguistic laws
g = clean.groupby('CodaType').agg(f=('Duration', 'size'), dur=('Duration', 'mean'), n=('nClicks', 'mean'))
put('zipf_abbreviation', dict(rho_duration=stats.spearmanr(g.f, g.dur)[0], p=stats.spearmanr(g.f, g.dur)[1], rho_clicks=stats.spearmanr(g.f, g.n)[0], types=len(g)))
m = clean[clean.nClicks > 2]; mi = m.Duration/(m.nClicks-1); r = stats.spearmanr(m.nClicks, mi)
g2 = m.assign(mi=mi).groupby('CodaType').agg(n=('nClicks', 'mean'), mi=('mi', 'mean')); r2 = stats.spearmanr(g2.n, g2.mi)
put('menzerath', dict(rho_codas=r[0], p_codas=r[1], rho_types=r2[0], p_types=r2[1]))

# ---------- 6 the cipher test: simple-substitution attack against English
M = lm.load('en-modern', order=3, spaces=False)
A = 'abcdefghijklmnopqrstuvwxyz'
def attack(seq, restarts=6, iters=6000):
    sy = [x for x, _ in collections.Counter(seq).most_common(26)]; ix = {x: i for i, x in enumerate(sy)}; s = np.array([ix[x] for x in seq if x in ix])
    code = np.array([M.encode(c)[0] for c in A]); order = [A.index(c) for c in 'etaoinshrdlucmfwypvbgkjqxz']; best = (-9e9, None)
    for q in range(restarts):
        k = np.array(order) if q == 0 else rng.permutation(26); sc = M.score_idx(code[k][s])
        for it in range(iters):
            i = rng.integers(0, len(sy)); j = rng.integers(0, 26)
            k[i], k[j] = k[j], k[i]; n = M.score_idx(code[k][s]); T = max(1e-9, .02*len(s)*(1-it/iters*1.2)*.1)
            if n >= sc or rng.random() < math.exp((n-sc)/T): sc = n
            else: k[i], k[j] = k[j], k[i]
        if sc > best[0]: best = (sc, k.copy())
    return best[0]/len(s), ''.join(A[c] for c in best[1][s])
long = max((list(x) for _, x in d.groupby('REC').sym), key=len)   # longest exchange
allno = [x for _, s in st0 for x in s][:600]                       # repeats removed
e = letters[5000:5600]; res = {}
for name, s in (('english_enciphered', e), ('english_shuffled', list(rng.permutation(e))), ('codas_longest_exchange', long[:600]), ('codas_repeats_removed', allno), ('codas_repeats_removed_shuffled', list(rng.permutation(allno)))):
    v, t = attack(s); res[name] = dict(per_char=v, text=t[:70], exact=(np.mean([x == y for x, y in zip(t, e)]) if name == 'english_enciphered' else None))
res['true_english_score'] = M.per_char(''.join(e)); put('substitution_attack', res)
json.dump(OUT, open(sys.argv[2], 'w'), indent=1, default=float)
