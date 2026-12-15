"""b7_score.py -- score the frozen b7 candidates once (b7_PREREG.md).  Refuses to run unless both b7_params_*.json
carry the SHA-256 of the current b7_PREREG.md.  Seeds 1-5 for G and C (b5) and T7 and C7; the b3 battery, H6 (from b6)
and the five new H7 items.  voynich_A / voynich_B as calibration.
usage: PYTHONUTF8=1 python b7_score.py     (writes results/b7.json, results/b7.md)
"""
import sys, os, json, time, math, random, hashlib, collections, statistics
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import a4_selfcitation as a4, b3_bakeoff as b3, b5_generators as g5, b6_score as s6, b7_generators as g7, e2_vertical as e2
import numpy as np

SEEDS = [1, 2, 3, 4, 5]
TARGET = ['d_adj_exact', 'd_adj_ld1', 'j_jacc_excess', 'k_jsd_halves']
FIT = [k for k, _ in b3.ITEMS if k[0] in 'abcf'] + TARGET
OLDHELD = [k for k, _ in b3.ITEMS if k[0] in 'degkhij' and k not in TARGET]
H6 = s6.H6
H7 = ['h7_e2_decay', 'h7_lb_within', 'h7_lb_retained', 'h7_bigram_repeat', 'h7_len_autocorr']
H7_ABS = {'h7_lb_retained': 0.10, 'h7_len_autocorr': 0.02}          # absolute floors (b7_PREREG.md)


def _mi(pairs):
    n = len(pairs); a = collections.Counter(x for x, _ in pairs); b = collections.Counter(y for _, y in pairs); c = collections.Counter(pairs)
    return sum(v / n * math.log2(v * n / (a[x] * b[y])) for (x, y), v in c.items())


def linebreak(pages, seed=1):
    """edge-glyph MI excess within lines and across line breaks inside a paragraph (as d1_linebreak.py)."""
    within = collections.defaultdict(list); across = collections.defaultdict(list)
    for p in pages:
        prev = None
        for ln in p['lines']:
            w = [t for t in ln['words'] if t.isalpha()]
            if not w: prev = None; continue
            L = p.get('lang', '?')
            for i in range(len(w) - 1): within[L].append((w[i][-1], w[i + 1][0]))
            if prev is not None and not ln['para_start']: across[L].append((prev[-1], w[0][0]))
            prev = w[-1]
    rng = random.Random(seed)
    def excess(d):
        obs = _mi([x for L in d for x in d[L]]); nulls = []
        for _ in range(100):
            s = []
            for L, ps in d.items():
                ys = [y for _, y in ps]; rng.shuffle(ys); s += [(x, y) for (x, _), y in zip(ps, ys)]
            nulls.append(_mi(s))
        return obs - sum(nulls) / len(nulls)
    w = excess(within); a = excess(across)
    return w, (a / w if w else float('nan'))


def h7_items(pages, ref_pages):
    R = {}
    ep, _ = e2.adopt(pages, ref_pages)
    r, _ = e2.analyse(ep, np.random.default_rng(1), boot=False)
    R['h7_e2_decay'] = r['ld1']['k3']['0'] / r['ld1']['k1']['0'] if r['ld1']['k1']['0'] else float('nan')
    R['h7_lb_within'], R['h7_lb_retained'] = linebreak(pages)
    words = b3.words_of(pages)
    def rep(ws):
        c = collections.Counter(zip(ws, ws[1:])); return sum(v for v in c.values() if v > 1) / (len(ws) - 1)
    rng = random.Random(1); sh = []
    for _ in range(5):
        s = words[:]; rng.shuffle(s); sh.append(rep(s))
    R['h7_bigram_repeat'] = rep(words) / (sum(sh) / 5) if sum(sh) else float('nan')
    L = np.array([len(w) for w in words], dtype=float)
    R['h7_len_autocorr'] = float(np.corrcoef(L[:-1], L[1:])[0, 1])
    return R


def main():
    t0 = time.time()
    sha = hashlib.sha256(open(os.path.join(_HERE, 'b7_PREREG.md'), 'rb').read()).hexdigest()
    P7 = {c: json.load(open(os.path.join(_HERE, f'b7_params_{c}.json'))) for c in ('T', 'C')}
    for c in ('T', 'C'):
        assert P7[c]['prereg_sha256'] == sha, 'b7_PREREG.md changed after tuning: record the change as a Deviation and re-tune'
    P5 = json.load(open(os.path.join(_HERE, 'b5_params.json')))
    zl = b3.load_zl_lang(); skel = a4.skeleton(zl)
    e2pages = {p['folio']: p for p in e2.load()}; ref = [e2pages[p['folio']] for p in zl]
    corpora = collections.OrderedDict()
    corpora['voynich_ZL'] = zl
    corpora['voynich_A'] = [p for p in zl if p['lang'] == 'A']; corpora['voynich_B'] = [p for p in zl if p['lang'] == 'B']
    corpora['autocopist_s19'] = a4.Autocopist(19).generate(skel); corpora['autocopist_s7'] = a4.Autocopist(7).generate(skel)
    for s in SEEDS: corpora[f'G_s{s}'] = g5.make_G(s, **P5['G']['params'])
    for s in SEEDS: corpora[f'C_s{s}'] = g5.make_C(s, **P5['C']['params'])
    for s in SEEDS: corpora[f'T7_s{s}'] = g7.make_T7(s, **P7['T']['params'])
    for s in SEEDS: corpora[f'C7_s{s}'] = g7.make_C7(s, **P7['C']['params'])
    full = collections.OrderedDict(); xf = {}; h6 = {}; h7 = {}
    for n, p in corpora.items():
        full[n] = b3.battery(p, n, xf); h6[n] = s6.h6_items(p)
        rp = ref if len(p) == len(ref) else [e2pages[q['folio']] for q in p]
        h7[n] = h7_items(p, rp)
        print(f'[{time.time()-t0:5.0f}s] {n} done', flush=True)
    tol_f, mf = b3.score(full)
    rh6 = h6['voynich_ZL']; rh7 = h7['voynich_ZL']
    mh6 = {n: {k: abs(h6[n][k] - rh6[k]) <= 0.25 * abs(rh6[k]) for k in H6} for n in h6}
    mh7 = {n: {k: bool(abs(h7[n][k] - rh7[k]) <= max(0.25 * abs(rh7[k]), H7_ABS.get(k, 0))) for k in H7} for n in h7}
    marks = {n: dict(mf[n], **mh6[n], **mh7[n]) for n in corpora}
    HELD = OLDHELD + H6 + H7
    cnt = lambda m, ks: sum(1 for k in ks if m[k])
    summ = collections.OrderedDict((n, {'fit': cnt(marks[n], FIT), 'oldheld': cnt(marks[n], OLDHELD), 'h6': cnt(marks[n], H6), 'h7': cnt(marks[n], H7),
                                        'held': cnt(marks[n], HELD)}) for n in corpora)
    agg = {}
    for c in ('G', 'C', 'T7', 'C7'):
        names = [f'{c}_s{s}' for s in SEEDS]
        agg[c] = {k: {'mean': statistics.mean(summ[n][k] for n in names), 'min': min(summ[n][k] for n in names), 'max': max(summ[n][k] for n in names)}
                  for k in ('fit', 'oldheld', 'h6', 'h7', 'held')}
        for grp, ks in (('fit', FIT), ('held', HELD)):
            agg[c][grp + '_reached'] = [k for k in ks if sum(1 for n in names if marks[n][k]) >= 3]
    nobody = [k for k in FIT + HELD if not any(k in agg[c]['fit_reached'] + agg[c]['held_reached'] for c in ('T7', 'C7'))]
    json.dump({'params': P7, 'summary': summ, 'aggregate': agg, 'reached_by_neither_T7_nor_C7': nobody, 'h6': h6, 'h7': h7, 'full': full,
               'tol_full': tol_f, 'marks': marks, 'runtime_s': round(time.time() - t0, 1)},
              open(os.path.join(_HERE, 'results', 'b7.json'), 'w'), indent=1, default=str)
    lab = dict(b3.ITEMS); lab.update({k: k for k in H6 + H7})
    L = ['# b7: table-and-reuse (T7, no plaintext) against the cipher with its untried mechanisms (C7); scored once', '',
         f'Pre-registration `b7_PREREG.md` (sha256 {sha[:16]}...). Fit = 21 tuned items; held-out = 16 old + 5 H6 + 5 H7 = 26.', '',
         '| corpus | fit /21 | old held-out /16 | H6 /5 | H7 /5 | held-out /26 |', '|---|---|---|---|---|---|']
    for n, v in summ.items(): L.append(f"| {n} | {v['fit']} | {v['oldheld']} | {v['h6']} | {v['h7']} | {v['held']} |")
    L += ['', '| candidate | fit mean (range) | held-out mean (range) | fit items reached | held-out items reached (>=3 of 5 seeds) |', '|---|---|---|---|---|']
    for c, a in agg.items():
        L.append(f"| {c} | {a['fit']['mean']:.1f} ({a['fit']['min']}-{a['fit']['max']}) | {a['held']['mean']:.1f} ({a['held']['min']}-{a['held']['max']}) | "
                 f"{len(a['fit_reached'])} | {len(a['held_reached'])}: " + ', '.join(lab[k] for k in a['held_reached']) + ' |')
    L += ['', 'Reached by neither T7 nor C7: ' + ', '.join(lab[k] for k in nobody), '',
          '## Values (real; seed 1 of each candidate; a tick = matched)', '', '| item | group | real | G_s1 | C_s1 | T7_s1 | C7_s1 |', '|---|---|---|---|---|---|---|']
    def val(n, k): return full[n][k] if k in full[n] else (h6[n][k] if k in h6[n] else h7[n][k])
    for grp, ks in (('fit', FIT), ('old held-out', OLDHELD), ('H6', H6), ('H7', H7)):
        for k in ks:
            f = lambda n: (f"{val(n, k):.4g}" if val(n, k) is not None else 'n/a') + (' ✓' if marks[n][k] else '')
            L.append(f"| {lab[k]} | {grp} | {val('voynich_ZL', k):.4g} | {f('G_s1')} | {f('C_s1')} | {f('T7_s1')} | {f('C7_s1')} |")
    open(os.path.join(_HERE, 'results', 'b7.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
