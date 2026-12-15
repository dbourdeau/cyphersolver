"""b8_score.py -- C7's machinery with meaningless plaintext (S1 shuffled, S2 invented words), scored on b7's items with
b7's real values and tolerances (results/b7.json).  b8_PREREG.md.  No tuning.
usage: PYTHONUTF8=1 python b8_score.py     (writes results/b8.json, results/b8.md)
"""
import sys, os, json, time, hashlib, collections, statistics
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import b3_bakeoff as b3, b6_score as s6, b7_score as s7, b8_generators as g8, e2_vertical as e2

SEEDS = [1, 2, 3, 4, 5]


def main():
    t0 = time.time()
    sha = hashlib.sha256(open(os.path.join(_HERE, 'b8_PREREG.md'), 'rb').read()).hexdigest()
    B7 = json.load(open(os.path.join(_HERE, 'results', 'b7.json')))
    par = json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']
    real_f = B7['full']['voynich_ZL']; tol_f = B7['tol_full']; rh6 = B7['h6']['voynich_ZL']; rh7 = B7['h7']['voynich_ZL']
    zl = b3.load_zl_lang(); e2pages = {p['folio']: p for p in e2.load()}; ref = [e2pages[p['folio']] for p in zl]
    corpora = collections.OrderedDict()
    for s in SEEDS: corpora[f'S1_s{s}'] = g8.make_S1(s, **par)
    for s in SEEDS: corpora[f'S2_s{s}'] = g8.make_S2(s, **par)
    full = {}; h6 = {}; h7 = {}; marks = {}; xf = {}
    for n, p in corpora.items():
        full[n] = b3.battery(p, n, xf); h6[n] = s6.h6_items(p); h7[n] = s7.h7_items(p, ref)
        m = {k: bool(full[n][k] is not None and real_f[k] is not None and abs(full[n][k] - real_f[k]) <= tol_f[k]) for k, _ in b3.ITEMS}
        m.update({k: abs(h6[n][k] - rh6[k]) <= 0.25 * abs(rh6[k]) for k in s7.H6})
        m.update({k: bool(abs(h7[n][k] - rh7[k]) <= max(0.25 * abs(rh7[k]), s7.H7_ABS.get(k, 0))) for k in s7.H7})
        marks[n] = m
        print(f'[{time.time()-t0:5.0f}s] {n} done', flush=True)
    HELD = s7.OLDHELD + s7.H6 + s7.H7; FIT = s7.FIT
    cnt = lambda m, ks: sum(1 for k in ks if m[k])
    summ = {n: {'fit': cnt(marks[n], FIT), 'held': cnt(marks[n], HELD)} for n in corpora}
    agg = {'C7': {'fit_reached': B7['aggregate']['C7']['fit_reached'], 'held_reached': B7['aggregate']['C7']['held_reached']}}
    for c in ('S1', 'S2'):
        names = [f'{c}_s{s}' for s in SEEDS]
        agg[c] = {'fit_reached': [k for k in FIT if sum(marks[n][k] for n in names) >= 3],
                  'held_reached': [k for k in HELD if sum(marks[n][k] for n in names) >= 3],
                  'fit_mean': statistics.mean(summ[n]['fit'] for n in names), 'held_mean': statistics.mean(summ[n]['held'] for n in names)}
    json.dump({'prereg_sha256': sha, 'params': par, 'summary': summ, 'aggregate': agg, 'full': full, 'h6': h6, 'h7': h7, 'marks': marks,
               'runtime_s': round(time.time() - t0, 1)}, open(os.path.join(_HERE, 'results', 'b8.json'), 'w'), indent=1, default=str)
    lab = dict(b3.ITEMS); lab.update({k: k for k in s7.H6 + s7.H7})
    L = ['# b8: the cipher machinery of b7 with a plaintext that means nothing', '',
         f'Pre-registration `b8_PREREG.md` (sha256 {sha[:16]}...). C7 parameters frozen from b7; real values and tolerances from results/b7.json.', '',
         '| corpus | fit /21 | held-out /26 |', '|---|---|---|']
    for n, v in summ.items(): L.append(f"| {n} | {v['fit']} | {v['held']} |")
    L += ['', '| source | fit reached | held-out reached | C7 reaches, source does not | source reaches, C7 does not |', '|---|---|---|---|---|']
    c7 = set(agg['C7']['fit_reached'] + agg['C7']['held_reached'])
    L.append(f"| C7 (b7, Pliny in order) | {len(agg['C7']['fit_reached'])} | {len(agg['C7']['held_reached'])} | | |")
    for c in ('S1', 'S2'):
        mine = set(agg[c]['fit_reached'] + agg[c]['held_reached'])
        tag = lambda k: lab[k] + (' (fit)' if k in FIT else '')
        L.append(f"| {c} | {len(agg[c]['fit_reached'])} | {len(agg[c]['held_reached'])} | " + ', '.join(tag(k) for k in FIT + HELD if k in c7 - mine) + ' | '
                 + ', '.join(tag(k) for k in FIT + HELD if k in mine - c7) + ' |')
    L += ['', '## Values (real; C7 seed 1 from b7; seed 1 of each source; a tick = matched)', '', '| item | group | real | C7_s1 | S1_s1 | S2_s1 |', '|---|---|---|---|---|---|']
    def val(src, n, k):
        for d in (src['full'], src['h6'], src['h7']):
            if k in d[n]: return d[n][k]
    me = {'full': full, 'h6': h6, 'h7': h7}
    for grp, ks in (('fit', FIT), ('held-out', HELD)):
        for k in ks:
            f = lambda src, mk, n: (f"{val(src, n, k):.4g}" if val(src, n, k) is not None else 'n/a') + (' ✓' if mk[n][k] else '')
            L.append(f"| {lab[k]} | {grp} | {val(B7, 'voynich_ZL', k):.4g} | {f(B7, B7['marks'], 'C7_s1')} | {f(me, marks, 'S1_s1')} | {f(me, marks, 'S2_s1')} |")
    open(os.path.join(_HERE, 'results', 'b8.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
