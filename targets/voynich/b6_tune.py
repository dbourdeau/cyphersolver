"""b6_tune.py -- tune the three new parameters of G6 or C6 on the four TARGET items only, with the b5 fit items as a
guard (b6_PREREG.md).  Computes nothing from the other held-out items.  Tuning seed 101.
usage: python b6_tune.py G|C [n_trials]
Writes b6_params.json (with the SHA-256 of b6_PREREG.md); commit/keep it before running b6_score.py.
"""
import sys, os, json, random, hashlib, time
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import a4_selfcitation as a4, b3_bakeoff as b3, b5_generators as g5, b5_tune as t5, b6_generators as g6

TARGET = ['d_adj_exact', 'd_adj_ld1', 'j_jacc_excess', 'k_jsd_halves']
RANGES = {'G': {'w_prev': (0, 1), 'p_stay': (0, 0.6), 'p_lang': (0, 1)},
          'C': {'p_pool': (0, 0.6), 'p_sticky': (0, 0.9), 'ab_rot': (0, 6)}}
MAKE = {'G': g6.make_G6, 'C': g6.make_C6}


def target_items(pages):
    words = b3.words_of(pages); N = len(words); R = {}
    R['d_adj_exact'] = sum(1 for a, b in zip(words, words[1:]) if a == b) / (N - 1)
    R['d_adj_ld1'] = sum(1 for a, b in zip(words, words[1:]) if a4.ld1(a, b) <= 1) / (N - 1)
    pt = [set(b3.words_of([p])) for p in pages]
    def jac(a, b): return len(a & b) / len(a | b) if (a | b) else 0.0
    adj = [jac(pt[i], pt[i + 1]) for i in range(len(pt) - 1)]
    rng = random.Random(1); rnd = []
    for _ in range(100):
        i, j = rng.sample(range(len(pt)), 2); rnd.append(jac(pt[i], pt[j]))
    R['j_jacc_excess'] = sum(adj) / len(adj) - sum(rnd) / len(rnd)
    ms = b3.page_strings(pages, merged=True); h = len(ms) // 2
    R['k_jsd_halves'] = b3.jsd(b3.bigram_dist(ms[:h]), b3.bigram_dist(ms[h:]))
    return R


def reference():
    real_pages = g5.real_pages(); skel = a4.skeleton(real_pages)
    real_t = target_items(real_pages); real_f = t5.fit_items(real_pages)
    ac_t = [target_items(a4.Autocopist(s).generate(skel)) for s in (19, 7)]
    ac_f = [t5.fit_items(a4.Autocopist(s).generate(skel)) for s in (19, 7)]
    tol_t = {k: max(0.10 * abs(real_t[k]), abs(ac_t[0][k] - ac_t[1][k])) for k in TARGET}
    tol_f = {k: max(0.10 * abs(real_f[k]), abs(ac_f[0][k] - ac_f[1][k])) for k in t5.FIT}
    return real_t, tol_t, real_f, tol_f


def score(pages, ref):
    real_t, tol_t, real_f, tol_f = ref
    T = target_items(pages); F = t5.fit_items(pages)
    dt = {k: abs(T[k] - real_t[k]) / tol_t[k] for k in TARGET}
    df = {k: abs(F[k] - real_f[k]) / tol_f[k] for k in t5.FIT}
    nt = sum(v <= 1 for v in dt.values()); nf = sum(v <= 1 for v in df.values())
    return T, F, nt, nf, sum(min(v, 6) for v in dt.values())


def main():
    cand = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    prereg = hashlib.sha256(open(os.path.join(_HERE, 'b6_PREREG.md'), 'rb').read()).hexdigest()
    ref = reference(); base = json.load(open(os.path.join(_HERE, 'b5_params.json')))[cand]
    b5par = base['params']; b5fit = base['fit_matches']
    print('b5 fit', b5fit, 'real targets', {k: round(v, 5) for k, v in ref[0].items()}, 'tol', {k: round(v, 5) for k, v in ref[1].items()}, flush=True)
    rng = random.Random(2061); best = None; t0 = time.time()
    def objective(par):
        pages = MAKE[cand](101, **b5par, **par); T, F, nt, nf, d = score(pages, ref)
        ok = nf >= b5fit - 2
        return (-(nt if ok else -1), d), T, nf
    def draw(r):
        return {k: (rng.randint(*rg) if k == 'ab_rot' else rng.uniform(*rg)) for k, rg in r.items()}
    trials = [dict(g6.G6_DEFAULTS if cand == 'G' else g6.C6_DEFAULTS)] + [draw(RANGES[cand]) for _ in range(n)]
    for i, par in enumerate(trials):
        L, T, nf = objective(par)
        if best is None or L < best[0]:
            best = (L, par, T, nf); print(f'[{time.time()-t0:5.0f}s] trial {i}: targets {-L[0]}/4 guard {nf}/17 dist {L[1]:.2f} {par}', flush=True)
    for i in range(n // 2):
        par = {}
        for k, rg in RANGES[cand].items():
            v = best[1][k] + rng.gauss(0, 0.08 * (rg[1] - rg[0]))
            v = min(max(v, rg[0]), rg[1]); par[k] = int(round(v)) if k == 'ab_rot' else v
        L, T, nf = objective(par)
        if L < best[0]:
            best = (L, par, T, nf); print(f'[{time.time()-t0:5.0f}s] refine {i}: targets {-L[0]}/4 guard {nf}/17 dist {L[1]:.2f} {par}', flush=True)
    path = os.path.join(_HERE, 'b6_params.json')
    allp = json.load(open(path)) if os.path.exists(path) else {}
    allp[cand] = {'params_new': best[1], 'params_b5': b5par, 'target_matches': -best[0][0], 'guard_fit_matches': best[3],
                  'b5_fit_matches': b5fit, 'target_values': best[2], 'real_targets': ref[0], 'tol_targets': ref[1],
                  'tuning_seed': 101, 'trials': len(trials) + n // 2, 'prereg_sha256': prereg}
    json.dump(allp, open(path, 'w'), indent=1)
    print('wrote', path, best[1])


if __name__ == '__main__':
    main()
