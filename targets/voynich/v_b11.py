"""v_b11.py -- independent check of b11 (R11 'rule and reuse').  Read-only on the project; writes one JSON to
V_B11_OUT (default: the system temp folder) from which results/v_b11.md was written by hand.

Own code: the mark logic and the fit/held-out split (from b7.json's real values and tolerances), a second
implementation of the generator (VGen: same random-call order as b11_generators.RuleReuse, plus switches for the
number of candidates, the preference table, the column order, the weight base and a link across line breaks),
and a few items recomputed directly (lengths, adjacent repeats, gallows shares, hapax).  Project code reused for the
item values: b3.battery, b6_score.h6_items, b7_score.h7_items.
usage: PYTHONUTF8=1 python v_b11.py [workers]
"""
import os, sys, json, math, random, time, hashlib, collections, tempfile, itertools
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
OUT = os.environ.get('V_B11_OUT', os.path.join(tempfile.gettempdir(), 'v_b11.json'))

B7 = json.load(open(os.path.join(_HERE, 'results', 'b7.json')))
ITEMS = list(B7['tol_full'].keys())
TARGET = ['d_adj_exact', 'd_adj_ld1', 'j_jacc_excess', 'k_jsd_halves']
H6 = ['h6_class_k12', 'h6_lag1', 'h6_lag5', 'h6_lag20', 'h6_AB_jaccard']
H7 = ['h7_e2_decay', 'h7_lb_within', 'h7_lb_retained', 'h7_bigram_repeat', 'h7_len_autocorr']
MOVED = ['h7_lb_within', 'g_gal_init']
FIT = [k for k in ITEMS if k[0] in 'abcf'] + TARGET + MOVED
HELD = [k for k in [k for k in ITEMS if k[0] in 'degkhij' and k not in TARGET] + H6 + H7 if k not in MOVED]
ABS = {'h7_lb_retained': 0.10, 'h7_len_autocorr': 0.02}


def real(k):
    return B7['full']['voynich_ZL'][k] if k in ITEMS else (B7['h6'] if k in H6 else B7['h7'])['voynich_ZL'][k]


def tol(k):
    return B7['tol_full'][k] if k in ITEMS else (0.25 * abs(real(k)) if k in H6 else max(0.25 * abs(real(k)), ABS.get(k, 0)))


def mark(k, v):
    return bool(v is not None and abs(float(v) - real(k)) <= tol(k))


def counts(vals):
    m = {k: mark(k, vals[k]) for k in FIT + HELD}
    d = sum(min(abs(float(vals[k]) - real(k)) / tol(k), 6) for k in FIT)
    return m, sum(m[k] for k in FIT), sum(m[k] for k in HELD), d


# --------------------------------------------------------------------------------- second implementation
class VGen:
    def __init__(self, seed, par, ncand=6, pref=None, cols=None, base=0.6, lb_link=False):
        import b5_generators as g5, b7_generators as g7
        self.tok = g7.tok; self.valid = g7.valid
        self.rng = random.Random(seed); self.p = par; self.rot = int(round(par['ab_rot'])); self.nc = ncand
        P, C, S = cols or (g5.PREFIX, g5.CORE, g5.SUFFIX); self.cols = (P, C, P, C, S)
        self.base = base; self.pref = pref; self.lb = lb_link; self.hist = {'A': [], 'B': []}

    def samp(self, col, rot):
        n = len(col); return self.rng.choices(col, [self.base ** ((i + rot) % n) for i in range(n)])[0]

    def ok(self, t):
        return bool(''.join(t)) and self.valid([h for x in t if x for h in self.tok(x)])

    def fresh(self, rot):
        long = self.rng.random() < self.p['p_long']
        for _ in range(500):
            t = tuple((self.samp(c, rot) if (long or i >= 2) else '') for i, c in enumerate(self.cols))
            if self.ok(t): return t
        return t

    def cand(self, lg):
        rng = self.rng; p = self.p; h = self.hist[lg]; rot = self.rot if lg == 'B' else 0
        if h and rng.random() < p['p_reuse']:
            back = int(rng.expovariate(1.0 / max(p['tau'], 1e-6)))
            if back < len(h):
                t = h[len(h) - 1 - back]
                if rng.random() < p['p_mod']:
                    slots = [i for i in range(5) if i >= 2 or t[0] or t[1]]
                    for _ in range(20):
                        i = rng.choice(slots); c = list(t); c[i] = self.samp(self.cols[i], rot); c = tuple(c)
                        if c != t and self.ok(c): return c
                return t
        return self.fresh(rot)

    def token(self, lg, prev, first, carry=None):
        rng = self.rng; n = self.nc; c = [self.cand(lg) for _ in range(n)]; s = [''.join(t) for t in c]
        if first:
            g = [i for i in range(n) if s[i][0] in 'ktpf']
            if g and rng.random() < self.p['gamma']: i = rng.choice(g)
            elif self.lb and carry and self.p['kappa'] > 0:
                row = self.pref[carry[-1]]; i = rng.choices(range(n), [math.exp(self.p['kappa'] * row[x[0]]) for x in s])[0]
            else: i = rng.randrange(n)
        elif prev and self.p['kappa'] > 0:
            row = self.pref[prev[-1]]; i = rng.choices(range(n), [math.exp(self.p['kappa'] * row[x[0]]) for x in s])[0]
        else:
            i = rng.randrange(n)
        self.hist[lg].append(c[i]); return s[i]

    def generate(self, skel, metas):
        pages = []; carry = None
        for pl, (hand, lang, sect) in zip(skel, metas):
            lg = 'B' if lang == 'B' else 'A'; lines = []
            for (n, _, ps) in pl:
                ws = []
                for i in range(n): ws.append(self.token(lg, ws[-1] if ws else None, i == 0, None if ps else carry))
                if ws: carry = ws[-1]
                lines.append({'words': ws, 'para_start': ps})
            pages.append({'folio': '', 'lang': lang, 'lines': lines})
        return pages


def pref_table(seed):
    r = random.Random(seed); al = 'abcdefghijklmnopqrstuvwxyz'
    return {a: {b: r.gauss(0, 1) for b in al} for a in al}


def md5(pages):
    return hashlib.md5('\n'.join(' '.join(ln['words']) for p in pages for ln in p['lines']).encode()).hexdigest()


# --------------------------------------------------------------------------------- worker
_W = {}


def _init():
    import b3_bakeoff as b3, b6_score as s6, b7_score as s7, b7_generators as g7, b11_generators as g11, e2_vertical as e2
    zl = b3.load_zl_lang(); e2p = {p['folio']: p for p in e2.load()}
    _W.update(b3=b3, s6=s6, s7=s7, g7=g7, g11=g11, ref=[e2p[p['folio']] for p in zl], real=g7._real())
    _W['tuned'] = json.load(open(os.path.join(_HERE, 'b11_params.json')))['params']
    _W['c7'] = json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']


def own_items(pages):
    """a few items computed without project code"""
    W = [w for p in pages for ln in p['lines'] for w in ln['words']]; N = len(W); L = [len(w) for w in W]; mu = sum(L) / N
    c = collections.Counter(W); hap = sum(v == 1 for v in c.values()); gi = ni = gm = nm = 0
    for p in pages:
        for ln in p['lines']:
            w = ln['words']
            if len(w) >= 3:
                ni += 1; gi += w[0][0] in 'ktpf'
                for x in w[1:-1]: nm += 1; gm += x[0] in 'ktpf'
    return {'b_len_mean': mu, 'b_len_sd': math.sqrt(sum((x - mu) ** 2 for x in L) / N), 'b_len1': sum(x == 1 for x in L) / N, 'b_len9': sum(x >= 9 for x in L) / N,
            'c_ttr': len(c) / N, 'c_hapax_types': hap / len(c), 'c_hapax_tokens': hap / N,
            'd_adj_exact': sum(a == b for a, b in zip(W, W[1:])) / (N - 1), 'g_gal_init': gi / ni, 'g_gal_mid': gm / nm}


def job(j):
    if not _W: _init()
    t0 = time.time(); g11 = _W['g11']; skel, metas = _W['real']
    par = dict(_W['tuned'], **j.get('par', {}))
    kind = j.get('kind', 'v')
    if kind == 'C7':
        pages = _W['g7'].make_C7(j['seed'], **_W['c7'])
    elif kind == 'orig':                                   # the project's class, PREF monkeypatched in this process only
        old = g11.PREF
        if j.get('pref_seed') is not None: g11.PREF = pref_table(j['pref_seed'])
        try: pages = g11.make_R11(j['seed'], **par)
        finally: g11.PREF = old
    else:
        cols = None
        if j.get('col_shuffle') is not None:
            import b5_generators as g5
            r = random.Random(j['col_shuffle']); cols = []
            for c in (g5.PREFIX, g5.CORE, g5.SUFFIX):
                c = list(c); r.shuffle(c); cols.append(c)
        pages = VGen(j['seed'], par, ncand=j.get('ncand', 6), pref=pref_table(j.get('pref_seed', 4109)), cols=cols,
                     base=j.get('base', 0.6), lb_link=j.get('lb_link', False)).generate(skel, metas)
    b3 = _W['b3']; vals = dict(b3.battery(pages, j['tag'], {})); vals.update(_W['s6'].h6_items(pages)); vals.update(_W['s7'].h7_items(pages, _W['ref']))
    vals = {k: (None if vals[k] is None else float(vals[k])) for k in FIT + HELD}
    m, f, h, d = counts(vals)
    W = b3.words_of(pages)
    return dict(j, vals=vals, marks=m, fit=f, held=h, dist=d, md5=md5(pages), own=own_items(pages), par_used=par if kind != 'C7' else None,
                top=collections.Counter(W).most_common(12), types=len(set(W)), secs=round(time.time() - t0, 1))


# --------------------------------------------------------------------------------- job lists
S5 = [1, 2, 3, 4, 5]
PREFSEEDS = [11, 23, 37, 41, 59, 67, 73, 89, 4108, 4110, 20261214, 7]


def stage1():
    J = [{'tag': f'R11_s{s}', 'grp': 'R11_orig', 'kind': 'orig', 'seed': s} for s in S5]
    J += [{'tag': f'R11v_s{s}', 'grp': 'R11_vgen', 'seed': s} for s in S5]
    J += [{'tag': f'C7_s{s}', 'grp': 'C7', 'kind': 'C7', 'seed': s} for s in S5]
    J += [{'tag': 'R11_s101', 'grp': 'R11_tune_seed', 'kind': 'orig', 'seed': 101}]
    for ps in PREFSEEDS: J += [{'tag': f'pref{ps}_s{s}', 'grp': f'pref_{ps}', 'kind': 'orig', 'pref_seed': ps, 'seed': s} for s in S5]
    AB = {'abl_p_reuse0': {'par': {'p_reuse': 0.0}}, 'abl_kappa0': {'par': {'kappa': 0.0}}, 'abl_gamma0': {'par': {'gamma': 0.0}},
          'abl_kappa0_gamma0': {'par': {'kappa': 0.0, 'gamma': 0.0}}, 'abl_ncand1': {'ncand': 1}, 'abl_ncand2': {'ncand': 2}, 'abl_ncand3': {'ncand': 3},
          'abl_ncand1_p_reuse0': {'ncand': 1, 'par': {'p_reuse': 0.0}}, 'abl_p_mod0': {'par': {'p_mod': 0.0}}, 'abl_p_mod1': {'par': {'p_mod': 1.0}},
          'abl_p_long0': {'par': {'p_long': 0.0}}, 'abl_ab_rot0': {'par': {'ab_rot': 0}}, 'abl_tau300': {'par': {'tau': 300.0}},
          'ctl_lb_link': {'lb_link': True}, 'ctl_base1.0': {'base': 1.0}, 'ctl_base0.5': {'base': 0.5}, 'ctl_base0.7': {'base': 0.7}, 'ctl_base0.8': {'base': 0.8},
          'ctl_colshuf1': {'col_shuffle': 1}, 'ctl_colshuf2': {'col_shuffle': 2}, 'ctl_colshuf3': {'col_shuffle': 3}, 'ctl_colshuf4': {'col_shuffle': 4}}
    for g, o in AB.items(): J += [dict(o, tag=f'{g}_s{s}', grp=g, seed=s) for s in S5]
    return J


def search_jobs():
    """post hoc: coordinate sweeps from the tuned setting (p_long also beyond its registered bound) and 20 random draws in the registered ranges"""
    SW = {'p_long': [0.3, 0.45, 0.7, 0.8, 0.9, 1.0], 'p_reuse': [0.02, 0.04, 0.15, 0.25, 0.4], 'tau': [2.0, 15.0, 50.0, 300.0], 'p_mod': [0.0, 0.2, 0.7, 1.0],
          'ab_rot': [0, 2, 3, 4], 'kappa': [0.7, 1.25, 1.5, 2.0], 'gamma': [0.1, 0.3, 0.4]}
    J = [{'tag': f'sw_{k}_{v}', 'grp': 'search', 'seed': 101, 'par': {k: v}} for k, vs in SW.items() for v in vs]
    R = {'p_reuse': (0, 0.9), 'tau': (2, 2000), 'p_mod': (0, 1), 'p_long': (0, 0.6), 'ab_rot': (0, 6), 'kappa': (0, 3), 'gamma': (0, 1)}
    rng = random.Random(90211)
    for i in range(20):
        par = {k: (math.exp(rng.uniform(math.log(a), math.log(b))) if k == 'tau' else rng.uniform(a, b)) for k, (a, b) in R.items()}
        par['ab_rot'] = int(round(par['ab_rot'])); J.append({'tag': f'rnd{i}', 'grp': 'search', 'seed': 101, 'par': par})
    # joint moves suggested by the misses (words too long and too varied; too many exact repeats)
    for i, par in enumerate([{'p_long': 0.45, 'p_mod': 0.8}, {'p_long': 0.45, 'p_reuse': 0.04}, {'p_long': 0.5, 'p_mod': 1.0, 'p_reuse': 0.15},
                             {'p_long': 0.5, 'p_mod': 0.8, 'tau': 15.0}, {'p_long': 0.4, 'p_mod': 1.0, 'p_reuse': 0.2, 'tau': 15.0},
                             {'p_long': 0.5, 'kappa': 1.25, 'p_mod': 0.8}, {'p_long': 0.5, 'kappa': 1.25, 'p_mod': 0.8, 'gamma': 0.3}]):
        J.append({'tag': f'joint{i}', 'grp': 'search', 'seed': 101, 'par': par})
    return J


def sheet_stats():
    """what the three columns can spell, against the manuscript's vocabulary"""
    import b3_bakeoff as b3, b5_generators as g5, b7_generators as g7
    W = b3.words_of(b3.load_zl_lang()); c = collections.Counter(W)
    ok = lambda t: bool(''.join(t)) and g7.valid([h for x in t if x for h in g7.tok(x)])
    short = {''.join(t) for t in itertools.product(g5.PREFIX, g5.CORE, g5.SUFFIX) if ok(t)}
    heads = {a + b for a in g5.PREFIX for b in g5.CORE}; long = set(short)
    for h1 in heads:
        for t in itertools.product(g5.PREFIX, g5.CORE, g5.SUFFIX):
            if ok((h1,) + t): long.add(h1 + ''.join(t))
    N = len(W)
    return {'real_tokens': N, 'real_types': len(c), 'short_forms': len(short), 'long_forms': len(long),
            'real_tokens_in_short': sum(v for w, v in c.items() if w in short) / N, 'real_types_in_short': sum(w in short for w in c) / len(c),
            'real_tokens_in_long': sum(v for w, v in c.items() if w in long) / N, 'real_types_in_long': sum(w in long for w in c) / len(c),
            'real_top12': c.most_common(12), 'real_top30_in_short': sum(w in short for w, _ in c.most_common(30)),
            'real_vocab': None}, set(c), c


def main():
    from multiprocessing import Pool
    nw = int(sys.argv[1]) if len(sys.argv) > 1 else 4; t0 = time.time()
    R = {'split': {'FIT': FIT, 'HELD': HELD}}
    # the split is b9's / b11's
    import b7_score as s7, b9_run as r9, b6_tune as t6, b5_tune as t5
    R['split_same_as_b9'] = (FIT == s7.FIT + r9.MOVED and HELD == [k for k in s7.OLDHELD + s7.H6 + s7.H7 if k not in r9.MOVED])
    rt, tt, rf, tf = t6.reference()                                           # the tuning objective's references against b7.json's
    R['tune_ref_vs_b7'] = {k: [dict(rt, **rf)[k], real(k), dict(tt, **tf)[k], tol(k)] for k in list(rt) + list(rf)}
    st, vocab, cnt = sheet_stats(); R['sheet'] = st
    print('split same', R['split_same_as_b9'], 'sheet', {k: v for k, v in st.items() if 'top12' not in k}, flush=True)
    with Pool(nw, initializer=_init) as pool:
        res = []
        for r in pool.imap_unordered(job, stage1()):
            res.append(r); print(f"[{time.time()-t0:5.0f}s] {r['tag']} fit {r['fit']} held {r['held']} ({r['secs']}s)", flush=True)
            R['runs'] = res; json.dump(R, open(OUT, 'w'), indent=1, default=str)
        sr = []
        for r in pool.imap_unordered(job, search_jobs()):
            sr.append(r); print(f"[{time.time()-t0:5.0f}s] {r['tag']} fit {r['fit']} held {r['held']} dist {r['dist']:.2f}", flush=True)
            R['search'] = sr; json.dump(R, open(OUT, 'w'), indent=1, default=str)
        base = next(r for r in res if r['tag'] == 'R11_s101')
        top = sorted(sr, key=lambda r: (-r['fit'], r['dist']))[:4]             # chosen on fit items at seed 101 only, as registered
        J = [{'tag': f"top_{r['tag']}_s{s}", 'grp': 'top_' + r['tag'], 'seed': s, 'par': r['par']} for r in top for s in S5]
        tr = []
        for r in pool.imap_unordered(job, J):
            tr.append(r); print(f"[{time.time()-t0:5.0f}s] {r['tag']} fit {r['fit']} held {r['held']}", flush=True)
        R['search_top'] = tr; R['tune_seed_run'] = base
    json.dump(R, open(OUT, 'w'), indent=1, default=str); print('wrote', OUT, f'{time.time()-t0:.0f}s', flush=True)


if __name__ == '__main__':
    main()
