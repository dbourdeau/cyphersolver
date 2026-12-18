"""b7_tune.py -- tune T7 or C7 on the 21 fit items (17 b5 fit + 4 b6 targets), all parameters together.  b7_PREREG.md.
Tuning seed 101.  Computes nothing else.
usage: python b7_tune.py T|C [n_random] [n_refine]      (writes b7_params_<cand>.json)
"""
import sys, os, json, math, random, hashlib, time
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import b5_tune as t5, b6_tune as t6, b7_generators as g7

RANGES = {'T': {'n_types': (200, 8000), 'zipf': (0.5, 1.5), 'p_reuse': (0, 0.8), 'tau': (2, 400), 'p_mod': (0, 1), 'overlap': (0, 1), 'ab_rot': (0, 6)},
          'C': {'nomen': (0, 2000), 'p_single': (0, 1), 'homo': (1, 40), 'overlap': (0, 1), 'p_null': (0, 0.3),
                'p_pool': (0, 0.6), 'p_sticky': (0, 0.9), 'ab_rot': (0, 6), 'p_jump': (0, 1)}}
LOG = {'tau', 'n_types'}; INT = {'ab_rot'}
MAKE = {'T': g7.make_T7, 'C': g7.make_C7}


def main():
    cand = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 150; nr = int(sys.argv[3]) if len(sys.argv) > 3 else 75
    prereg = hashlib.sha256(open(os.path.join(_HERE, 'b7_PREREG.md'), 'rb').read()).hexdigest()
    real_t, tol_t, real_f, tol_f = t6.reference()
    rng = random.Random(7071 if cand == 'T' else 7072); best = None; t0 = time.time()
    def objective(par):
        pages = MAKE[cand](101, **par)
        T = t6.target_items(pages); F = t5.fit_items(pages)
        d = [abs(T[k] - real_t[k]) / tol_t[k] for k in t6.TARGET] + [abs(F[k] - real_f[k]) / tol_f[k] for k in t5.FIT]
        return (-sum(v <= 1 for v in d), sum(min(v, 6) for v in d)), dict(T, **F)
    def draw():
        par = {}
        for k, (a, b) in RANGES[cand].items():
            v = math.exp(rng.uniform(math.log(a), math.log(b))) if k in LOG else rng.uniform(a, b)
            par[k] = int(round(v)) if k in INT else v
        return par
    trials = []
    if cand == 'C':                                        # start from b6's frozen C6 (p_jump 0), so C7 cannot do worse by search luck
        P6 = json.load(open(os.path.join(_HERE, 'b6_params.json')))['C']
        trials.append(dict(P6['params_b5'], **P6['params_new'], p_jump=0.0))
    else:
        trials.append(dict(g7.T7_DEFAULTS))
    trials += [draw() for _ in range(n)]
    for i, par in enumerate(trials):
        L, V = objective(par)
        if best is None or L < best[0]:
            best = (L, par, V); print(f'[{time.time()-t0:5.0f}s] trial {i}: fit {-L[0]}/21 dist {L[1]:.2f} {par}', flush=True)
    for i in range(nr):
        par = {}
        for k, (a, b) in RANGES[cand].items():
            if k in LOG: v = math.exp(math.log(best[1][k]) + rng.gauss(0, 0.08 * (math.log(b) - math.log(a))))
            else: v = best[1][k] + rng.gauss(0, 0.08 * (b - a))
            v = min(max(v, a), b); par[k] = int(round(v)) if k in INT else v
        L, V = objective(par)
        if L < best[0]:
            best = (L, par, V); print(f'[{time.time()-t0:5.0f}s] refine {i}: fit {-L[0]}/21 dist {L[1]:.2f} {par}', flush=True)
    out = {'params': best[1], 'fit_matches': -best[0][0], 'fit_distance': best[0][1], 'fit_values': best[2], 'tuning_seed': 101,
           'trials': len(trials) + nr, 'prereg_sha256': prereg}
    json.dump(out, open(os.path.join(_HERE, f'b7_params_{cand}.json'), 'w'), indent=1)
    print('wrote', cand, best[1], 'fit', -best[0][0], flush=True)


if __name__ == '__main__':
    main()
