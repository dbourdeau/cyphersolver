"""b11_run.py -- tune R11 on the 23 fit items (seed 101), then score seeds 1-5 with b9's scoring.  b11_PREREG.md.
usage: PYTHONUTF8=1 python b11_run.py tune | score"""
import os, sys, json, math, random, time, hashlib
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import b3_bakeoff as b3, b5_tune as t5, b6_tune as t6, b6_score as s6, b7_score as s7, b9_run as r9, b11_generators as g11, e2_vertical as e2

RANGES = {'p_reuse': (0, 0.9), 'tau': (2, 2000), 'p_mod': (0, 1), 'p_long': (0, 0.6), 'ab_rot': (0, 6), 'kappa': (0, 3), 'gamma': (0, 1)}
LOG = {'tau'}; INT = {'ab_rot'}; MOVED = r9.MOVED
SHA = hashlib.sha256(open(os.path.join(_HERE, 'b11_PREREG.md'), 'rb').read()).hexdigest()
B7 = json.load(open(os.path.join(_HERE, 'results', 'b7.json')))


def tune():
    real_t, tol_t, real_f, tol_f = t6.reference(); rh7 = B7['h7']['voynich_ZL']; rf = B7['full']['voynich_ZL']; tf = B7['tol_full']
    rng = random.Random(7111); best = None; t0 = time.time()
    def objective(par):
        pages = g11.make_R11(101, **par); T = t6.target_items(pages); F = t5.fit_items(pages)
        d = {k: abs(T[k] - real_t[k]) / tol_t[k] for k in t6.TARGET}; d.update({k: abs(F[k] - real_f[k]) / tol_f[k] for k in t5.FIT})
        lb = s7.linebreak(pages)[0]; gi = r9.gal_init(pages)
        d['h7_lb_within'] = abs(lb - rh7['h7_lb_within']) / max(0.25 * abs(rh7['h7_lb_within']), s7.H7_ABS.get('h7_lb_within', 0))
        d['g_gal_init'] = abs(gi - rf['g_gal_init']) / tf['g_gal_init']
        return (-sum(v <= 1 for v in d.values()), sum(min(v, 6) for v in d.values())), sorted(k for k, v in d.items() if v > 1)
    def draw():
        par = {}
        for k, (a, b) in RANGES.items():
            v = math.exp(rng.uniform(math.log(a), math.log(b))) if k in LOG else rng.uniform(a, b); par[k] = int(round(v)) if k in INT else v
        return par
    trials = [dict(g11.R11_DEFAULTS)] + [draw() for _ in range(150)]
    for i, par in enumerate(trials):
        L, miss = objective(par)
        if best is None or L < best[0]: best = (L, par, miss); print(f'[{time.time()-t0:5.0f}s] trial {i}: fit {-L[0]}/23 dist {L[1]:.2f} {par}', flush=True)
    for i in range(75):
        par = {}
        for k, (a, b) in RANGES.items():
            if k in LOG: v = math.exp(math.log(best[1][k]) + rng.gauss(0, 0.08 * (math.log(b) - math.log(a))))
            else: v = best[1][k] + rng.gauss(0, 0.08 * (b - a))
            v = min(max(v, a), b); par[k] = int(round(v)) if k in INT else v
        L, miss = objective(par)
        if L < best[0]: best = (L, par, miss); print(f'[{time.time()-t0:5.0f}s] refine {i}: fit {-L[0]}/23 dist {L[1]:.2f} {par}', flush=True)
    json.dump({'params': best[1], 'fit_matches': -best[0][0], 'fit_distance': best[0][1], 'missed': best[2], 'tuning_seed': 101, 'trials': 226, 'prereg_sha256': SHA},
              open(os.path.join(_HERE, 'b11_params.json'), 'w'), indent=1); print('wrote', best, flush=True)


def score():
    par = json.load(open(os.path.join(_HERE, 'b11_params.json')))['params']; t0 = time.time()
    real_f = B7['full']['voynich_ZL']; tol_f = B7['tol_full']; rh6 = B7['h6']['voynich_ZL']; rh7 = B7['h7']['voynich_ZL']
    zl = b3.load_zl_lang(); e2pages = {p['folio']: p for p in e2.load()}; ref = [e2pages[p['folio']] for p in zl]
    FIT = s7.FIT + MOVED; HELD = [k for k in s7.OLDHELD + s7.H6 + s7.H7 if k not in MOVED]
    full = {}; h6 = {}; h7 = {}; marks = {}; xf = {}
    for s in range(1, 6):
        n = f'R11_s{s}'; p = g11.make_R11(s, **par)
        full[n] = b3.battery(p, n, xf); h6[n] = s6.h6_items(p); h7[n] = s7.h7_items(p, ref)
        m = {k: bool(full[n][k] is not None and abs(full[n][k] - real_f[k]) <= tol_f[k]) for k, _ in b3.ITEMS}
        m.update({k: bool(abs(h6[n][k] - rh6[k]) <= 0.25 * abs(rh6[k])) for k in s7.H6})
        m.update({k: bool(abs(h7[n][k] - rh7[k]) <= max(0.25 * abs(rh7[k]), s7.H7_ABS.get(k, 0))) for k in s7.H7})
        marks[n] = m; print(f'[{time.time()-t0:5.0f}s] {n} fit {sum(m[k] for k in FIT)} held {sum(m[k] for k in HELD)}', flush=True)
    N = list(marks); reach = lambda ks: [k for k in ks if sum(marks[n][k] for n in N) >= 3]
    fr, hr = reach(FIT), reach(HELD)
    R = {'prereg_sha256': SHA, 'params': par, 'fit_reached': fr, 'held_reached': hr, 'fit_missed': [k for k in FIT if k not in fr], 'held_missed': [k for k in HELD if k not in hr],
         'mean_fit': sum(sum(marks[n][k] for k in FIT) for n in N) / 5, 'mean_held': sum(sum(marks[n][k] for k in HELD) for n in N) / 5,
         'marks': marks, 'full': full, 'h6': h6, 'h7': h7}
    f, h = len(fr), len(hr)
    R['reading'] = 'ahead' if h >= 19 and f >= 19 else 'behind' if h <= 13 or f <= 14 else 'level' if 14 <= h <= 18 and f >= 17 else 'between'
    json.dump(R, open(os.path.join(_HERE, 'results', 'b11.json'), 'w'), indent=1, default=str)
    print('fit reached', f, '/23  held', h, '/24  means', R['mean_fit'], R['mean_held'], R['reading']); print('fit missed', R['fit_missed']); print('held missed', R['held_missed'])


if __name__ == '__main__':
    {'tune': tune, 'score': score}[sys.argv[1]]()
