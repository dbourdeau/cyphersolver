"""e11_tune.py -- b7's tuner for C7 with p_null constrained.  e11_PREREG.md.   usage: python e11_tune.py N0|N5"""
import sys, os, json, math, random, hashlib, time
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import b5_tune as t5, b6_tune as t6, b7_generators as g7, b7_tune as t7

CAPS = {'N0': (0.0, 7078, None), 'N5': (0.05, 7079, None)}; BASE = 73
R = t7.RANGES['C']; INT = t7.INT


def size(par): return par['p_null']


def main():
    tag = sys.argv[1]; cap, sseed, h0 = CAPS[tag]; n, nr = 150, 75
    prereg = hashlib.sha256(open(os.path.join(_HERE, 'e11_PREREG.md'), 'rb').read()).hexdigest()
    real_t, tol_t, real_f, tol_f = t6.reference(); rng = random.Random(sseed); best = None; t0 = time.time()
    def objective(par, seed=101):
        pages = g7.make_C7(seed, **par); T = t6.target_items(pages); F = t5.fit_items(pages)
        d = {k: abs(T[k] - real_t[k]) / tol_t[k] for k in t6.TARGET}; d.update({k: abs(F[k] - real_f[k]) / tol_f[k] for k in t5.FIT})
        return (-sum(v <= 1 for v in d.values()), sum(min(v, 6) for v in d.values())), dict(T, **F), sorted(k for k, v in d.items() if v > 1)
    def draw():
        while True:
            par = {k: (int(round(rng.uniform(a, b))) if k in INT else rng.uniform(a, b)) for k, (a, b) in R.items()}
            par['p_null'] = rng.uniform(0, cap)
            if size(par) <= cap: return par
    first = dict(json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']); first['p_null'] = cap
    assert size(first) <= cap
    trials = [first] + [draw() for _ in range(n)]
    for i, par in enumerate(trials):
        L, V, miss = objective(par)
        if best is None or L < best[0]:
            best = (L, par, V, miss); print(f'[{time.time()-t0:5.0f}s] trial {i}: fit {-L[0]}/21 dist {L[1]:.2f} p_null {par['p_null']:.3f} {par}', flush=True)
    for i in range(nr):
        for _ in range(200):
            par = {}
            for k, (a, b) in R.items():
                v = min(max(best[1][k] + rng.gauss(0, 0.08 * (b - a)), a), b); v = min(v, cap) if k == 'p_null' else v; par[k] = int(round(v)) if k in INT else v
            if size(par) <= cap: break
        else: continue
        L, V, miss = objective(par)
        if L < best[0]:
            best = (L, par, V, miss); print(f'[{time.time()-t0:5.0f}s] refine {i}: fit {-L[0]}/21 dist {L[1]:.2f} p_null {par['p_null']:.3f} {par}', flush=True)
    seeds = {}
    for s in range(1, 6):
        L, V, miss = objective(best[1], s); seeds[s] = {'fit': -L[0], 'missed': miss}
    out = {'cap': cap, 'params': best[1], 'table_size': (BASE + int(round(best[1]['nomen']))) * max(1, int(round(best[1]['homo']))), 'fit_matches': -best[0][0], 'fit_distance': best[0][1], 'missed': best[3],
           'fit_values': best[2], 'seeds': seeds, 'mean_fit_5': sum(v['fit'] for v in seeds.values()) / 5, 'trials': len(trials) + nr, 'prereg_sha256': prereg}
    a, m = out['fit_matches'], out['mean_fit_5']
    out['reading'] = 'fits at that size' if a >= 17 and m >= 16 else 'does not fit' if a <= 13 else 'between'
    json.dump(out, open(os.path.join(_HERE, 'results', f'e11_{tag}.json'), 'w'), indent=1); print('wrote', tag, out['reading'], a, m, out['missed'], flush=True)


if __name__ == '__main__':
    main()
