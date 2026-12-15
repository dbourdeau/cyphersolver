"""b9_run.py -- tune T9's two habits on their two targets (seed 101), then score seeds 1-5 on b7's items.  b9_PREREG.md.
usage: PYTHONUTF8=1 python b9_run.py     (writes b9_params.json, results/b9.json, results/b9.md)
"""
import os, sys, json, time, hashlib, collections
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import b3_bakeoff as b3, b6_score as s6, b7_score as s7, b9_generators as g9, e2_vertical as e2

MOVED = ['h7_lb_within', 'g_gal_init']
TAG = os.environ.get('B9_TAG', 'b9')
KGRID = [float(x) for x in os.environ.get('B9_KGRID', '0.5,1,1.5,2,3,4').split(',')]


def gal_init(pages):
    gi = ni = 0
    for p in pages:
        for ln in p['lines']:
            w = ln['words']
            if len(w) >= 3: ni += 1; gi += w[0][0] in 'ktpf'
    return gi / ni


def main():
    t0 = time.time(); sha = hashlib.sha256(open(os.path.join(_HERE, TAG + '_PREREG.md'), 'rb').read()).hexdigest()
    B7 = json.load(open(os.path.join(_HERE, 'results', 'b7.json'))); par = json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']
    real_f = B7['full']['voynich_ZL']; tol_f = B7['tol_full']; rh6 = B7['h6']['voynich_ZL']; rh7 = B7['h7']['voynich_ZL']
    trace = {'kappa': {}, 'gamma': {}}
    for k in KGRID:
        trace['kappa'][k] = s7.linebreak(g9.make_T9(101, kappa=k, gamma=0.0, **par))[0]; print('kappa', k, trace['kappa'][k], flush=True)
    kappa = min(trace['kappa'], key=lambda k: abs(trace['kappa'][k] - rh7['h7_lb_within']))
    for g in (0.1, 0.2, 0.3, 0.5, 0.75, 1.0):
        trace['gamma'][g] = gal_init(g9.make_T9(101, kappa=kappa, gamma=g, **par)); print('gamma', g, trace['gamma'][g], flush=True)
    gamma = min(trace['gamma'], key=lambda g: abs(trace['gamma'][g] - real_f['g_gal_init']))
    json.dump({'kappa': kappa, 'gamma': gamma, 'trace': trace, 'prereg_sha256': sha}, open(os.path.join(_HERE, TAG + '_params.json'), 'w'), indent=1)
    zl = b3.load_zl_lang(); e2pages = {p['folio']: p for p in e2.load()}; ref = [e2pages[p['folio']] for p in zl]
    FIT = s7.FIT + MOVED; HELD = [k for k in s7.OLDHELD + s7.H6 + s7.H7 if k not in MOVED]
    full = {}; h6 = {}; h7 = {}; marks = {}; xf = {}
    for s in range(1, 6):
        n = f'T9_s{s}'; p = g9.make_T9(s, kappa=kappa, gamma=gamma, **par)
        full[n] = b3.battery(p, n, xf); h6[n] = s6.h6_items(p); h7[n] = s7.h7_items(p, ref)
        m = {k: bool(full[n][k] is not None and abs(full[n][k] - real_f[k]) <= tol_f[k]) for k, _ in b3.ITEMS}
        m.update({k: abs(h6[n][k] - rh6[k]) <= 0.25 * abs(rh6[k]) for k in s7.H6})
        m.update({k: bool(abs(h7[n][k] - rh7[k]) <= max(0.25 * abs(rh7[k]), s7.H7_ABS.get(k, 0))) for k in s7.H7})
        marks[n] = m; print(f'[{time.time()-t0:5.0f}s] {n} fit {sum(m[k] for k in FIT)} held {sum(m[k] for k in HELD)}', flush=True)
    reach = lambda mk, names, ks: [k for k in ks if sum(mk[n][k] for n in names) >= 3]
    T9 = [f'T9_s{s}' for s in range(1, 6)]; C7 = [f'C7_s{s}' for s in range(1, 6)]
    B8 = json.load(open(os.path.join(_HERE, 'results', 'b8.json'))); S2 = [f'S2_s{s}' for s in range(1, 6)]
    agg = {'T9': {'fit': reach(marks, T9, FIT), 'held': reach(marks, T9, HELD)},
           'C7': {'fit': reach(B7['marks'], C7, FIT), 'held': reach(B7['marks'], C7, HELD)},
           'S2': {'fit': reach(B8['marks'], S2, FIT), 'held': reach(B8['marks'], S2, HELD)}}
    json.dump({'prereg_sha256': sha, 'kappa': kappa, 'gamma': gamma, 'trace': trace, 'aggregate': agg, 'marks': marks, 'full': full, 'h6': h6, 'h7': h7},
              open(os.path.join(_HERE, 'results', TAG + '.json'), 'w'), indent=1, default=str)
    lab = dict(b3.ITEMS); lab.update({k: k for k in s7.H6 + s7.H7})
    L = [f'# {TAG}: no plaintext, two writing habits (sufficiency)', '', f'Pre-registration `{TAG}_PREREG.md` (sha256 {sha[:16]}...). kappa {kappa}, gamma {gamma}.', '',
         f"Tuning trace (seed 101): within-line link by kappa {trace['kappa']}; line-initial gallows by gamma {trace['gamma']}.", '',
         '| candidate | fit reached /23 | held-out reached /24 |', '|---|---|---|']
    for c in ('C7', 'S2', 'T9'): L.append(f"| {c} | {len(agg[c]['fit'])} | {len(agg[c]['held'])} |")
    t9 = set(agg['T9']['fit'] + agg['T9']['held']); s2 = set(agg['S2']['fit'] + agg['S2']['held'])
    L += ['', 'T9 reaches, S2 does not: ' + (', '.join(lab[k] for k in FIT + HELD if k in t9 - s2) or 'none'),
          'S2 reaches, T9 does not: ' + (', '.join(lab[k] for k in FIT + HELD if k in s2 - t9) or 'none'), '',
          '| item | real | T9 seeds 1-5 |', '|---|---|---|']
    val = lambda n, k: full[n][k] if k in full[n] else (h6[n][k] if k in h6[n] else h7[n][k])
    rv = lambda k: real_f[k] if k in real_f else (rh6[k] if k in rh6 else rh7[k])
    for k in MOVED + ['h7_lb_retained', 'g_gal_mid', 'd_adj_exact', 'd_adj_ld1', 'f_irrev', 'h6_lag1', 'h7_len_autocorr']:
        L.append(f"| {lab[k]} | {rv(k):.4g} | " + ', '.join(f"{val(n, k):.4g}{'✓' if marks[n][k] else ''}" for n in T9) + ' |')
    open(os.path.join(_HERE, 'results', TAG + '.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    main()
