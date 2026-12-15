"""v_b10.py -- independent check of b9/b10 (T9: no plaintext + edge habit + line-start habit).
Reads only; writes results/v_b10.json (and results/v_b10.md is written by hand from it).
usage: PYTHONUTF8=1 python v_b10.py [nproc]

Own code: the generator mixin (HabitMix, with three modes), the edge-glyph MI excess, the line-break share, the gallows
share, adjacent repeats and LD<=1.  Project code reused (and labelled so): b3.predictability, a4.selfcit_stats (e_ratio),
d1.lag_test (h6_lag1), b3.mz_curve (MZ peak).
"""
import os, sys, json, math, random, time, hashlib, collections
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)

GAL = 'ktpf'
AL = 'abcdefghijklmnopqrstuvwxyz'


# ------------------------------------------------------------------ own measures
def _mi(pairs):
    n = len(pairs); ca = collections.Counter(); cb = collections.Counter(); cab = collections.Counter(pairs)
    for a, b in pairs: ca[a] += 1; cb[b] += 1
    return sum(v / n * (math.log2(v) + math.log2(n) - math.log2(ca[a]) - math.log2(cb[b])) for (a, b), v in cab.items())


def edge_mi(pages, seed=7, nperm=100):
    """MI(last glyph of word i; first glyph of word i+1) minus the mean of a permutation null (second members shuffled
    inside each Currier language), for pairs inside a line and for pairs across a line break inside a paragraph."""
    win = collections.defaultdict(list); acr = collections.defaultdict(list)
    for p in pages:
        lg = p.get('lang', '?'); last = None
        for ln in p['lines']:
            ws = [w for w in ln['words'] if w.isalpha()]
            if not ws: last = None; continue
            for a, b in zip(ws, ws[1:]): win[lg].append((a[-1], b[0]))
            if last is not None and not ln['para_start']: acr[lg].append((last[-1], ws[0][0]))
            last = ws[-1]
    rng = random.Random(seed)
    def exc(d):
        allp = [x for lg in sorted(d) for x in d[lg]]; obs = _mi(allp); tot = 0.0
        for _ in range(nperm):
            s = []
            for lg in sorted(d):
                xs = [a for a, _ in d[lg]]; ys = [b for _, b in d[lg]]; rng.shuffle(ys); s += list(zip(xs, ys))
            tot += _mi(s)
        return obs - tot / nperm, obs, len(allp)
    w, wraw, nw = exc(win); a, araw, na = exc(acr)
    return {'within': w, 'across': a, 'retained': a / w if w else float('nan'), 'within_raw': wraw, 'across_raw': araw, 'n_within': nw, 'n_across': na}


def lev_le1(a, b):
    if a == b: return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1: return False
    if la > lb: a, b, la, lb = b, a, lb, la
    i = 0
    while i < la and a[i] == b[i]: i += 1
    return a[i + 1:] == b[i + 1:] if la == lb else a[i:] == b[i + 1:]


def cheap(pages):
    ws = [w for p in pages for ln in p['lines'] for w in ln['words']]; N = len(ws)
    gi = ni = gm = nm = 0
    for p in pages:
        for ln in p['lines']:
            w = ln['words']
            if len(w) >= 3:
                ni += 1; gi += w[0][0] in GAL
                for x in w[1:-1]: nm += 1; gm += x[0] in GAL
    R = dict(edge_mi(pages))
    R.update(gal_init=gi / ni, gal_mid=gm / nm, adj_exact=sum(a == b for a, b in zip(ws, ws[1:])) / (N - 1),
             adj_ld1=sum(lev_le1(a, b) for a, b in zip(ws, ws[1:])) / (N - 1), ttr=len(set(ws)) / N, tokens=N)
    return R


def extras(pages):
    import b3_bakeoff as b3, a4_selfcitation as a4, d1_wordclass as d1
    R = {}
    R['tok_acc'], R['char_bits'] = b3.predictability(pages)
    sc = a4.selfcit_stats(pages)['nearest_earlier_LD<=1']; ss = a4.selfcit_stats(a4.shuffle_within_page(pages))['nearest_earlier_LD<=1']
    R['e_w10'] = sc['frac_all_within_10']; R['e_ratio'] = sc['frac_all_within_10'] / ss['frac_all_within_10']
    ws = b3.words_of(pages)
    R['h6_lag1'] = d1.lag_test(ws)['lags'][1]['excess']
    curve, peak, peakR = b3.mz_curve(ws, random.Random(3)); R['h_peak_log2s'] = math.log2(peak); R['h_peak_R'] = peakR
    return R


# ------------------------------------------------------------------ own generator
class HabitMix:
    """Habits on top of any SlotCipher7 subclass.  mode:
    asis        -- what b9_generators.Habit9 does (the edge habit redraws every non-null word that is not line-first)
    keepsticky  -- what b9_PREREG.md says: nulls AND sticky repeats left as C7 makes them
    lagrow      -- concentration control: the row of A is taken from the last glyph of the word 37 words back,
                   so form choice is as concentrated as in asis but carries no link to the previous word"""
    def setup(self, kappa, gamma, table_seed, mode='asis'):
        self.kappa = kappa; self.gamma = gamma; self.mode = mode
        r = random.Random(table_seed); self.A = {a: {b: r.gauss(0, 1) for b in AL} for a in AL}
        self.hist = collections.deque(maxlen=37)

    def tok_flag(self, unit, lang):
        rng = self.rng
        if rng.random() < self.p['p_null']:
            return rng.choice(rng.choice(list(self.table[lang].values()))), 'null'
        key = (lang, unit)
        if self.q['p_sticky'] > 0 and key in self.last_h and rng.random() < self.q['p_sticky']:
            return self.last_h[key], 'sticky'
        t = rng.choice(self.table[lang][unit]); self.last_h[key] = t
        return t, 'fresh'

    def habit(self, unit, lang, prev, first):
        rng = self.rng
        t, flag = self.tok_flag(unit, lang)
        forms = self.table[lang].get(unit)
        if self.mode == 'keepsticky':
            if flag != 'fresh': return t
        elif not forms or t not in forms:
            return t
        if first:
            g = [f for f in forms if f[0] in GAL]
            if g and rng.random() < self.gamma: t = rng.choice(g); self.last_h[(lang, unit)] = t
            return t
        if self.kappa > 0 and prev:
            if self.mode == 'lagrow':
                if len(self.hist) < 37: return t
                row = self.A[self.hist[0]]
            else:
                row = self.A[prev[-1]]
            t = rng.choices(forms, [math.exp(self.kappa * row[f[0]]) for f in forms])[0]; self.last_h[(lang, unit)] = t
        return t

    def generate(self, skel, metas):
        import b5_generators as g5
        gens = {}; pages = []
        for pl, (hand, lang, sect) in zip(skel, metas):
            lg = 'B' if lang == 'B' else 'A'; st = g5.SECTION_BOOKS.get(sect, 'herb')
            if self.p_jump > 0 and self.rng.random() < self.p_jump:
                self.cursor[st] = self.rng.randrange(len(self.streams[st]))
            g = gens.setdefault(st, self.units(st)); lines = []
            for (n, _, ps) in pl:
                ws = []
                for i in range(n):
                    w = self.habit(next(g), lg, ws[-1] if ws else None, i == 0); ws.append(w); self.hist.append(w[-1])
                lines.append({'words': ws, 'para_start': ps})
            pages.append({'folio': '', 'lang': lang, 'lines': lines})
        return pages


def build(job):
    import b7_generators as g7, b8_generators as g8, b9_generators as g9
    par = json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']
    base, mode, seed, ts, kappa, gamma = job['base'], job['mode'], job['seed'], job['ts'], job['kappa'], job['gamma']
    if base == 'T9':                                  # the registered code path, table seed through the environment
        os.environ['B9_TABLE_SEED'] = str(ts); return g9.make_T9(seed, kappa=kappa, gamma=gamma, **par)
    if base == 'S2plain': return g8.make_S2(seed, **par)
    if base == 'C7plain': return g7.make_C7(seed, **par)
    cls = type('M', (HabitMix, g8.Invented7 if base == 'S2' else g7.SlotCipher7), {})
    o = cls(seed, **par); o.setup(kappa, gamma, ts, mode); skel, metas = g7._real()
    return o.generate(skel, metas)


def run(job):
    t0 = time.time(); pages = build(job)
    R = dict(job); R['md5'] = hashlib.md5(' '.join(w for p in pages for ln in p['lines'] for w in ln['words']).encode()).hexdigest()
    if job['what'] == 'mi':
        R['within'] = edge_mi(pages)['within']
    else:
        R.update(cheap(pages)); R.update(extras(pages))
    R['secs'] = round(time.time() - t0, 1)
    return R


def jobs():
    J = []
    def add(tag, base, seed, ts=4109, kappa=1.25, gamma=0.3, mode='asis', what='all'):
        J.append(dict(tag=tag, base=base, mode=mode, seed=seed, ts=ts, kappa=kappa, gamma=gamma, what=what))
    for s in (1, 2, 3): add('T9_ref', 'T9', s)                                  # point 3
    add('T9_mine_asis', 'S2', 1)                                                # my generator must equal theirs
    for ts in (1, 2, 3, 4):
        for s in (1, 2, 3): add(f'T9_table{ts}', 'T9', s, ts=ts)                # point 4
    for ts in (1, 2, 3, 4):
        for k in (0.75, 1, 1.25, 1.5, 1.75, 2): add(f'tune_table{ts}', 'T9', 101, ts=ts, kappa=k, gamma=0.0, what='mi')
    for s in (1, 2, 3):
        add('S2_plain', 'S2plain', s); add('C7_plain', 'C7plain', s)
        add('C7_habits', 'C7', s)                                               # point 6
        add('T9_keepsticky', 'S2', s, mode='keepsticky')                        # point 1 / 5
        add('T9_lagrow', 'S2', s, mode='lagrow')                                # point 5
        add('T9_edge_only', 'T9', s, gamma=0.0); add('T9_gamma_only', 'T9', s, kappa=0.0)
    # second pass: all five seeds, twelve other tables, the registered wording (keepsticky) at three kappas
    for s in (4, 5):
        add('T9_ref', 'T9', s); add('S2_plain', 'S2plain', s); add('C7_plain', 'C7plain', s); add('C7_habits', 'C7', s)
        add('T9_keepsticky', 'S2', s, mode='keepsticky'); add('T9_lagrow', 'S2', s, mode='lagrow')
        add('T9_edge_only', 'T9', s, gamma=0.0); add('T9_gamma_only', 'T9', s, kappa=0.0)
    for ts in range(1, 13):
        for s in (1, 2, 3, 4, 5):
            if not (ts <= 4 and s <= 3): add(f'T9_table{ts}', 'T9', s, ts=ts)
    for k in (1.5, 1.75):
        for s in (1, 2, 3, 4, 5): add(f'T9_keepsticky_k{k}', 'S2', s, kappa=k, mode='keepsticky')
    for k in (0.75, 1, 1.25, 1.5, 1.75, 2): add('tune_keepsticky', 'S2', 101, kappa=k, gamma=0.0, mode='keepsticky', what='mi')
    return J


KEY = lambda r: (r['tag'], r['seed'], r['ts'], r['kappa'], r['gamma'], r['mode'])

if __name__ == '__main__':
    import multiprocessing as mp
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    path = os.path.join(_HERE, 'results', 'v_b10.json'); t0 = time.time()
    D = json.load(open(path)) if os.path.exists(path) else {'runs': []}
    out = D['runs']; done = {KEY(r) for r in out}; J = [j for j in jobs() if KEY(j) not in done]
    with mp.Pool(n, maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(run, J):
            out.append(r); print(f"[{time.time()-t0:5.0f}s] {r['tag']} s{r['seed']} ts{r['ts']} k{r['kappa']} within {r['within']:.4f} ({r['secs']}s)", flush=True)
            json.dump(D, open(path, 'w'), indent=1)
    print('done', len(out))
