"""b6_score.py -- score the frozen b6 candidates once (b6_PREREG.md).  Refuses to run unless b6_params.json carries the
SHA-256 of the current b6_PREREG.md.  Seeds 1-5 for G, C (b5) and G6, C6 (b6), the b3 battery unchanged, plus the five
H6 items (word-class and word-MI structure from d1, A-vs-B vocabulary Jaccard).  voynich_A / voynich_B as calibration.
"""
import sys, os, json, time, hashlib, collections, statistics
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import a4_selfcitation as a4, b3_bakeoff as b3, b5_generators as g5, b6_generators as g6, d1_wordclass as d1

SEEDS = [1, 2, 3, 4, 5]
TARGET = ['d_adj_exact', 'd_adj_ld1', 'j_jacc_excess', 'k_jsd_halves']
FIT = [k for k, _ in b3.ITEMS if k[0] in 'abcf']
OLDHELD = [k for k, _ in b3.ITEMS if k[0] in 'degkhij' and k not in TARGET]
H6 = ['h6_class_k12', 'h6_lag1', 'h6_lag5', 'h6_lag20', 'h6_AB_jaccard']
H6_TOL = 0.25


def h6_items(pages):
    toks = b3.words_of(pages)
    R = {'h6_class_k12': d1.class_test(toks, 12)['excess_bits']}
    lg = d1.lag_test(toks)['lags']
    R['h6_lag1'] = lg[1]['excess']; R['h6_lag5'] = lg[5]['excess']; R['h6_lag20'] = lg[20]['excess']
    A = [w for p in pages if p.get('lang') == 'A' for w in b3.words_of([p])][:10000]
    B = [w for p in pages if p.get('lang') == 'B' for w in b3.words_of([p])][:10000]
    n = min(len(A), len(B)); sa, sb = set(A[:n]), set(B[:n])
    R['h6_AB_jaccard'] = len(sa & sb) / len(sa | sb) if (sa | sb) else 0.0
    return R


def main():
    t0 = time.time()
    P6 = json.load(open(os.path.join(_HERE, 'b6_params.json'))); P5 = json.load(open(os.path.join(_HERE, 'b5_params.json')))
    sha = hashlib.sha256(open(os.path.join(_HERE, 'b6_PREREG.md'), 'rb').read()).hexdigest()
    for c in ('G', 'C'):
        assert P6[c]['prereg_sha256'] == sha, 'b6_PREREG.md changed after tuning: record the change as a Deviation and re-tune'
    zl = b3.load_zl_lang(); skel = a4.skeleton(zl); N = len(b3.words_of(zl)); NS = 10053
    corpora = collections.OrderedDict()
    corpora['voynich_ZL'] = zl
    corpora['voynich_A'] = [p for p in zl if p['lang'] == 'A']; corpora['voynich_B'] = [p for p in zl if p['lang'] == 'B']
    corpora['autocopist_s19'] = a4.Autocopist(19).generate(skel); corpora['autocopist_s7'] = a4.Autocopist(7).generate(skel)
    for c, make5, make6 in (('G', g5.make_G, g6.make_G6), ('C', g5.make_C, g6.make_C6)):
        for s in SEEDS:
            corpora[f'{c}_s{s}'] = make5(s, **P5[c]['params'])
        for s in SEEDS:
            corpora[f'{c}6_s{s}'] = make6(s, **P6[c]['params_b5'], **P6[c]['params_new'])
    full = collections.OrderedDict(); short = collections.OrderedDict(); xf = {}; xs = {}; h6 = {}
    for n, p in corpora.items():
        full[n] = b3.battery(p, n, xf); short[n] = b3.battery(b3.truncate_pages(p, NS), n, xs)
        if not n.startswith('voynich_A') and not n.startswith('voynich_B') or True:
            h6[n] = h6_items(p)
        print(f'[{time.time()-t0:5.0f}s] {n} done', flush=True)
    tol_f, mf = b3.score(full); tol_s, ms = b3.score(short)
    real_h = h6['voynich_ZL']
    mh = {n: {k: abs(h6[n][k] - real_h[k]) <= H6_TOL * abs(real_h[k]) for k in H6} for n in h6}
    cnt = lambda m, ks: sum(1 for k in ks if m[k])
    summ = collections.OrderedDict()
    for n in corpora:
        summ[n] = {'targets': cnt(mf[n], TARGET), 'guard': cnt(mf[n], FIT), 'h6': cnt(mh[n], H6), 'oldheld': cnt(mf[n], OLDHELD)}
    agg = {}
    for c in ('G', 'G6', 'C', 'C6'):
        names = [f'{c}_s{s}' for s in SEEDS]
        agg[c] = {k: {'mean': statistics.mean(summ[n][k] for n in names), 'min': min(summ[n][k] for n in names), 'max': max(summ[n][k] for n in names)}
                  for k in ('targets', 'guard', 'h6', 'oldheld')}
        agg[c]['targets_reached'] = [k for k in TARGET if sum(1 for n in names if mf[n][k]) >= 3]
        agg[c]['h6_reached'] = [k for k in H6 if sum(1 for n in names if mh[n][k]) >= 3]
        agg[c]['oldheld_reached'] = [k for k in OLDHELD if sum(1 for n in names if mf[n][k]) >= 3]
    json.dump({'params': P6, 'summary': summ, 'aggregate': agg, 'h6_values': h6, 'h6_real': real_h, 'full': full, 'tol_full': tol_f,
               'marks_full': mf, 'marks_h6': mh, 'runtime_s': round(time.time() - t0, 1)},
              open(os.path.join(_HERE, 'results', 'b6.json'), 'w'), indent=1, default=str)
    lab = dict(b3.ITEMS)
    L = ['# b6: mechanisms for the three page-level failures of b5 (scored once, after b6_params.json was frozen)', '',
         f'Pre-registration `b6_PREREG.md` (sha256 {sha[:16]}...). Targets: ' + ', '.join(lab[k] for k in TARGET) + '. Guard: the 17 b5 fit items. '
         'H6: class-bigram MI k=12, word-MI lag 1/5/20, A-vs-B vocabulary Jaccard (match = within 25% of real). Old held-out (16) reported, not interpreted.', '',
         '| corpus | targets /4 | guard /17 | H6 /5 | old held-out /16 |', '|---|---|---|---|---|']
    for n, v in summ.items():
        L.append(f"| {n} | {v['targets']} | {v['guard']} | {v['h6']} | {v['oldheld']} |")
    L += ['', '| candidate | targets mean (range) | guard mean | H6 mean | old held-out mean | targets reached (>=3 of 5 seeds) | H6 reached |', '|---|---|---|---|---|---|---|']
    for c, a in agg.items():
        L.append(f"| {c} | {a['targets']['mean']:.1f} ({a['targets']['min']}-{a['targets']['max']}) | {a['guard']['mean']:.1f} | {a['h6']['mean']:.1f} | {a['oldheld']['mean']:.1f} | "
                 + ', '.join(lab[k] for k in a['targets_reached']) + ' | ' + ', '.join(a['h6_reached']) + ' |')
    L += ['', '## Values (real; seed-1 of each candidate)', '', '| item | real | tol | G_s1 | G6_s1 | C_s1 | C6_s1 |', '|---|---|---|---|---|---|---|']
    for k in TARGET:
        f = lambda n: f"{full[n][k]:.4g}" + (' ✓' if mf[n][k] else '')
        L.append(f"| {lab[k]} | {full['voynich_ZL'][k]:.4g} | {tol_f[k]:.3g} | {f('G_s1')} | {f('G6_s1')} | {f('C_s1')} | {f('C6_s1')} |")
    for k in H6:
        f = lambda n: f"{h6[n][k]:.4g}" + (' ✓' if mh[n][k] else '')
        L.append(f"| {k} | {real_h[k]:.4g} | {H6_TOL*abs(real_h[k]):.3g} | {f('G_s1')} | {f('G6_s1')} | {f('C_s1')} | {f('C6_s1')} |")
    open(os.path.join(_HERE, 'results', 'b6.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L[:24]))


if __name__ == '__main__':
    main()
