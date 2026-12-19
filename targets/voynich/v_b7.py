"""v_b7.py -- independent check of b7 (b7_PREREG.md, b7_score.py, b7_tune.py, results/b7.json).  13 Dec 2026.

The five H7 items are re-implemented here from the wording of b7_PREREG.md (and of e2_PREREG.md / the d1 line-break
note it points to), without importing b7_score.py, e2_vertical.py or d1_linebreak.py.  Only the generators
(b7_generators.make_T7 / make_C7) and, for the tuner replay, the tuner's own objective (b5_tune.fit_items,
b6_tune.target_items / reference) are imported.

usage (PYTHONUTF8=1 python v_b7.py <cmd>):
  h7        H7 items on the manuscript and on T7 / C7 seeds 1-5, against results/b7.json
  recount   reached items, per-seed counts, marks recomputed from the stored values, decision rule, prereg-centred bands
  ceiling   vocabulary ceiling of T7's slot inventory and an n_types scan
  replay    replay of the T7 tuner (same rng, same trials), logging every trial   (about 20-40 minutes)
Each command merges its block into results/v_b7.json.  results/v_b7.md was written by hand from that file.
"""
import sys, os, re, json, math, random, collections, itertools, time
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
RAW = os.path.join(_HERE, 'data', 'ZL3b-n.txt'); TSV = os.path.join(_HERE, 'data', 'ZL3b-n.words.tsv')
OUTJ = os.path.join(_HERE, 'results', 'v_b7.json'); OUTM = os.path.join(_HERE, 'results', 'v_b7.md')
B7 = os.path.join(_HERE, 'results', 'b7.json')
H7 = ['h7_e2_decay', 'h7_lb_within', 'h7_lb_retained', 'h7_bigram_repeat', 'h7_len_autocorr']
PREREG_REAL = {'h7_e2_decay': 1.03, 'h7_lb_within': 0.186, 'h7_lb_retained': 0.010}


def merge_out(key, val):
    d = json.load(open(OUTJ, encoding='utf-8')) if os.path.exists(OUTJ) else {}
    d[key] = val
    json.dump(d, open(OUTJ, 'w', encoding='utf-8'), indent=1, default=str)


# ------------------------------------------------------------------------------------------------ texts
def load_raw():
    """ZL3b-n.txt, paragraph loci, cleaned as e2_PREREG.md says.  Words that are not purely alphabetic stay in the line
    (they take up room) but are flagged.  -> OrderedDict folio -> list of line dicts (id, words, ok, ps, inter)."""
    pages = collections.OrderedDict()
    for ln in open(RAW, encoding='utf-8', errors='replace'):
        m = re.match(r'<([A-Za-z0-9]+)\.(\d+),(.)([A-Za-z])\w*>\s*(.*)$', ln.rstrip('\n'))
        if not m or m.group(4) != 'P':
            continue
        t = m.group(5); ps = '<%>' in t
        t = re.sub(r'<![^>]*>', '', t); inter = '<->' in t
        t = t.replace('<->', '.'); t = re.sub(r'<[^>]*>', '', t)
        t = re.sub(r'\{([^}]*)\}', r'\1', t); t = re.sub(r'\[([^\]:]*):[^\]]*\]', r'\1', t); t = t.replace(',', '.')
        ws = [w for w in t.split('.') if w.strip()]
        if not ws:
            continue
        pages.setdefault(m.group(1), []).append({'id': m.group(1) + '.' + m.group(2), 'words': ws, 'ok': [w.isalpha() for w in ws],
                                                 'ps': ps, 'inter': inter})
    return pages


def load_tsv():
    """the text the b3 battery scores: locus P, a-z tokens only, lines with no such token dropped; page language = majority."""
    pages = collections.OrderedDict(); lang = {}
    with open(TSV, encoding='utf-8') as f:
        head = f.readline().rstrip('\n').split('\t'); ix = {h: i for i, h in enumerate(head)}
        for l in f:
            c = l.rstrip('\n').split('\t')
            if c[ix['locus_type']] != 'P':
                continue
            ws = [w for w in c[ix['line_words']].split() if re.fullmatch(r'[a-z]+', w)]
            if not ws:
                continue
            pages.setdefault(c[ix['folio']], []).append({'id': c[ix['line_id']], 'words': ws, 'ok': [True] * len(ws), 'ps': c[ix['para_start']] == '1'})
            lang.setdefault(c[ix['folio']], collections.Counter())[c[ix['lang']]] += 1
    return pages, {k: v.most_common(1)[0][0] for k, v in lang.items()}


def flags_by_id(raw):
    return {l['id']: l['inter'] for ls in raw.values() for l in ls}


def as_pages(tsv, lang, inter):
    """tsv pages -> list of {lang, lines:[{words, ok, ps, inter}]} with interrupt flags set by `inter(folio, i, line)`."""
    return [{'folio': f, 'lang': lang[f], 'lines': [dict(l, inter=inter(f, i, l)) for i, l in enumerate(ls)]} for f, ls in tsv.items()]


def gen_pages(gen, real):
    """generator output laid on the manuscript's pages: page i, line j of the generator is page i, line j of the scored text
    (make_T7 / make_C7 fill a4.skeleton(real_pages()), which is that text line for line).  Layout flags come from `real`."""
    assert len(gen) == len(real)
    out = []
    for g, r in zip(gen, real):
        assert len(g['lines']) == len(r['lines']), 'line count'
        ls = []
        for a, b in zip(g['lines'], r['lines']):
            assert len(a['words']) == len(b['words']) and a['para_start'] == b['ps']
            ws = list(a['words']); ls.append({'words': ws, 'ok': [w.isalpha() for w in ws], 'ps': b['ps'], 'inter': b['inter']})
        out.append({'folio': r['folio'], 'lang': g.get('lang', r['lang']), 'lines': ls})
    return out


# ------------------------------------------------------------------------------------------------ H7 items
def near(a, b):
    """Levenshtein distance <= 1."""
    if a == b: return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1: return False
    if la > lb: a, b, la, lb = b, a, lb, la
    i = 0
    while i < la and a[i] == b[i]: i += 1
    return a[i + 1:] == b[i + 1:] if la == lb else a[i:] == b[i + 1:]


def e2_counts(pages, k, para='inside'):
    """per page (pairs, similar pairs) for 'directly above' (|offset| <= 3) between a line and the line k above it.
    Words: 3 glyphs or more, alphabetic, not first or last in their line.  Lines with <-> excluded.  Offset = difference of
    (EVA characters before the word, one per space, plus half its length).
    para: 'inside' = no paragraph start among the k lines below the upper one (the two lines are in one paragraph);
          'lower'  = only the lower line must not start a paragraph;  'none' = no paragraph rule."""
    out = []
    for p in pages:
        L = []
        for ln in p['lines']:
            x = 0; it = []
            for i, w in enumerate(ln['words']):
                if 0 < i < len(ln['words']) - 1 and ln['ok'][i] and len(w) >= 3:
                    it.append((x + len(w) / 2.0, w))
                x += len(w) + 1
            L.append(it)
        n = s = 0
        for j in range(k, len(L)):
            lo, up = p['lines'][j], p['lines'][j - k]
            if lo['inter'] or up['inter']: continue
            if para == 'inside' and any(p['lines'][q]['ps'] for q in range(j - k + 1, j + 1)): continue
            if para == 'lower' and lo['ps']: continue
            for pw, w in L[j]:
                for pv, v in L[j - k]:
                    if abs(pv - pw) <= 3:
                        n += 1; s += near(w, v)
        out.append((n, s))
    return out


def e2_decay(pages, para='inside', boot=0, seed=5):
    c1 = e2_counts(pages, 1, para); c3 = e2_counts(pages, 3, para)
    def ratio(idx):
        n1 = sum(c1[i][0] for i in idx); s1 = sum(c1[i][1] for i in idx); n3 = sum(c3[i][0] for i in idx); s3 = sum(c3[i][1] for i in idx)
        return (s3 / n3) / (s1 / n1) if n1 and n3 and s1 else float('nan')
    idx = range(len(pages)); n1 = sum(a for a, _ in c1); s1 = sum(b for _, b in c1); n3 = sum(a for a, _ in c3); s3 = sum(b for _, b in c3)
    R = {'ratio': ratio(idx), 'p0_k1': s1 / n1 if n1 else None, 'p0_k3': s3 / n3 if n3 else None, 'pairs_k1': n1, 'pairs_k3': n3}
    if boot:
        rng = random.Random(seed); v = sorted(ratio([rng.randrange(len(pages)) for _ in pages]) for _ in range(boot))
        R['boot95'] = [v[int(0.025 * boot)], v[int(0.975 * boot) - 1]]; R['boot_sd'] = (sum((x - sum(v) / boot) ** 2 for x in v) / boot) ** 0.5
    return R


def mi(pairs):
    n = len(pairs); a = collections.Counter(x for x, _ in pairs); b = collections.Counter(y for _, y in pairs); c = collections.Counter(pairs)
    return sum(v / n * math.log2(v * n / (a[x] * b[y])) for (x, y), v in c.items())


def edge_link(pages, nshuf=100, seed=20261213):
    """MI between the last glyph of a word and the first glyph of the next, minus its mean over shuffles of the second
    member inside each Currier language: within a line, and across a line break inside a paragraph (same page)."""
    W = collections.defaultdict(list); A = collections.defaultdict(list)
    for p in pages:
        prev = None
        for ln in p['lines']:
            w = [t for t in ln['words'] if t.isalpha()]
            if not w:
                prev = None; continue
            for a, b in zip(w, w[1:]): W[p['lang']].append((a[-1], b[0]))
            if prev is not None and not ln['ps']: A[p['lang']].append((prev[-1], w[0][0]))
            prev = w[-1]
    rng = random.Random(seed)
    def excess(d):
        obs = mi([x for v in d.values() for x in v]); tot = 0.0
        for _ in range(nshuf):
            s = []
            for v in d.values():
                ys = [y for _, y in v]; rng.shuffle(ys); s += [(x, y) for (x, _), y in zip(v, ys)]
            tot += mi(s)
        return obs - tot / nshuf
    w = excess(W); a = excess(A)
    return w, (a / w if w else float('nan')), a, sum(map(len, W.values())), sum(map(len, A.values()))


def bigram_repeat(words, nshuf=20, seed=77):
    def share(ws):
        c = collections.Counter(zip(ws, ws[1:])); return sum(v for v in c.values() if v > 1) / (len(ws) - 1)
    rng = random.Random(seed); tot = 0.0
    for _ in range(nshuf):
        s = list(words); rng.shuffle(s); tot += share(s)
    return share(words) / (tot / nshuf), share(words), tot / nshuf


def pearson(x, y):
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y)); sxx = sum((a - mx) ** 2 for a in x); syy = sum((b - my) ** 2 for b in y)
    return sxy / math.sqrt(sxx * syy)


def h7(pages, boot=0):
    words = [w for p in pages for ln in p['lines'] for w in ln['words']]
    e = e2_decay(pages, 'inside', boot); w, r, a, nw, na = edge_link(pages); br = bigram_repeat(words)
    L = [len(x) for x in words]
    return {'h7_e2_decay': e['ratio'], 'h7_lb_within': w, 'h7_lb_retained': r, 'h7_bigram_repeat': br[0], 'h7_len_autocorr': pearson(L[:-1], L[1:]),
            '_e2': e, '_lb_across_excess': a, '_lb_pairs': [nw, na], '_bigram_shares': br[1:], '_tokens': len(words)}


def band(k, centre):
    t = 0.25 * abs(centre)
    if k == 'h7_lb_retained': t = 0.10                      # "within 0.10 absolute"
    if k == 'h7_len_autocorr': t = max(t, 0.02)             # "25% or 0.02 absolute, whichever is larger"
    return t


def cmd_h7():
    os.environ.setdefault('B6_CACHE', os.path.join(os.environ.get('V_B7_SCRATCH', ''), 'b7cache')) if os.environ.get('V_B7_SCRATCH') else None
    import b7_generators as g7
    rec = json.load(open(B7)); raw = load_raw(); tsv, lang = load_tsv(); fl = flags_by_id(raw)
    missing = [l['id'] for ls in tsv.values() for l in ls if l['id'] not in fl]
    real = as_pages(tsv, lang, lambda f, i, l: fl.get(l['id'], False))
    # the rule b7_score.py inherits from e2.adopt: flags carried by line index, and only on pages whose line counts agree
    same = {f: (f in raw and len(raw[f]) == len(tsv[f])) for f in tsv}
    real_adopt = as_pages(tsv, lang, lambda f, i, l: raw[f][i]['inter'] if same[f] else False)
    real_noflag = as_pages(tsv, lang, lambda f, i, l: False)
    rawp = [{'folio': f, 'lang': lang.get(f, '?'), 'lines': ls} for f, ls in raw.items()]
    out = {'text': {'tsv_pages': len(tsv), 'tsv_lines': sum(map(len, tsv.values())), 'tsv_tokens': sum(len(l['words']) for ls in tsv.values() for l in ls),
                    'raw_pages': len(raw), 'raw_lines': sum(map(len, raw.values())), 'raw_tokens': sum(len(l['words']) for ls in raw.values() for l in ls),
                    'raw_interrupted_lines': sum(l['inter'] for ls in raw.values() for l in ls),
                    'tsv_lines_without_raw_id': len(missing), 'pages_with_equal_line_counts': sum(same.values()),
                    'tsv_interrupted_lines_by_id': sum(l['inter'] for p in real for l in p['lines']),
                    'tsv_interrupted_lines_adopt_rule': sum(l['inter'] for p in real_adopt for l in p['lines'])}}
    out['e2_real_variants'] = {
        'raw file, e2 cleaning, k=3 inside paragraph (what e2.md reports: 0.0545/0.0530)': e2_decay(rawp, 'inside', 1000),
        'scored text (TSV a-z tokens), flags by line id, inside paragraph': e2_decay(real, 'inside', 1000),
        'scored text, flags by index on equal-count pages (b7_score rule), inside paragraph': e2_decay(real_adopt, 'inside', 1000),
        'scored text, no interrupted line excluded, inside paragraph': e2_decay(real_noflag, 'inside'),
        'scored text, flags by line id, only lower line not a paragraph start': e2_decay(real, 'lower'),
        'scored text, flags by line id, no paragraph rule': e2_decay(real, 'none'),
        'raw file, no paragraph rule': e2_decay(rawp, 'none')}
    for k, v in out['e2_real_variants'].items(): print('%.4f  %s  %s' % (v['ratio'], k, v.get('boot95')), flush=True)
    vals = collections.OrderedDict()
    vals['voynich_ZL'] = h7(real_adopt, 0); vals['voynich_ZL (flags by line id)'] = h7(real, 0)
    P = {c: json.load(open(os.path.join(_HERE, 'b7_params_%s.json' % c)))['params'] for c in 'TC'}
    seeds = [int(x) for x in os.environ.get('V_B7_SEEDS', '1').split(',')]
    for s in seeds:
        vals['T7_s%d' % s] = h7(gen_pages(g7.make_T7(s, **P['T']), real_adopt)); print('T7', s, flush=True)
    for s in seeds:
        vals['C7_s%d' % s] = h7(gen_pages(g7.make_C7(s, **P['C']), real_adopt)); print('C7', s, flush=True)
    out['values'] = vals
    rr = rec['h7']['voynich_ZL']; mine_real = vals['voynich_ZL']; cmp = []
    for n, v in vals.items():
        if n not in rec['h7']: continue
        for k in H7:
            r = rec['h7'][n][k]; m = v[k]
            mark_rec = rec['marks'][n][k]
            mark_mine = abs(m - mine_real[k]) <= band(k, mine_real[k])
            mark_mine_vs_recreal = abs(m - rr[k]) <= band(k, rr[k])
            cmp.append({'corpus': n, 'item': k, 'recorded': r, 'reproduced': m, 'diff': m - r, 'mark_recorded': mark_rec, 'mark_reproduced': bool(mark_mine),
                        'mark_reproduced_value_recorded_real': bool(mark_mine_vs_recreal), 'flip': bool(mark_mine != mark_rec)})
            print('%-12s %-18s rec %10.5f  mine %10.5f  %s %s %s' % (n, k, r, m, mark_rec, mark_mine, 'FLIP' if mark_mine != mark_rec else ''), flush=True)
    out['compare'] = cmp
    merge_out('h7', out)


# ------------------------------------------------------------------------------------------------ recount
def cmd_recount():
    d = json.load(open(B7)); marks = d['marks']; full = d['full']; tol = d['tol_full']
    # item groups from the pre-registration: fit = battery groups a, b, c, f + the four b6 targets; old held-out = the rest of the 37
    battery = list(full['voynich_ZL'].keys()); battery = [k for k in battery if k in tol]
    target = ['d_adj_exact', 'd_adj_ld1', 'j_jacc_excess', 'k_jsd_halves']
    fit = [k for k in battery if k[0] in 'abcf'] + target
    old = [k for k in battery if k not in fit]
    h6 = list(d['h6']['voynich_ZL'].keys()); held = old + h6 + H7
    out = {'n_battery': len(battery), 'n_fit': len(fit), 'n_oldheld': len(old), 'n_h6': len(h6), 'n_h7': len(H7), 'n_held': len(held), 'fit': fit, 'held': held}
    # marks recomputed from the stored values
    bad = []; rv = full['voynich_ZL']
    for k in battery:
        a, b = full['autocopist_s19'][k], full['autocopist_s7'][k]
        t = max(0.10 * abs(rv[k]), abs(a - b) if a is not None and b is not None else 0.0)
        if abs(t - tol[k]) > 1e-12: bad.append(('tol', k, t, tol[k]))
    for n in marks:
        for k in battery:
            v = full[n][k]; m = v is not None and abs(v - rv[k]) <= tol[k]
            if m != marks[n][k]: bad.append((n, k, v, rv[k], tol[k], marks[n][k]))
        for k in h6:
            m = abs(d['h6'][n][k] - d['h6']['voynich_ZL'][k]) <= 0.25 * abs(d['h6']['voynich_ZL'][k])
            if m != marks[n][k]: bad.append((n, k, d['h6'][n][k], marks[n][k]))
        for k in H7:
            m = abs(d['h7'][n][k] - d['h7']['voynich_ZL'][k]) <= band(k, d['h7']['voynich_ZL'][k])
            if m != marks[n][k]: bad.append((n, k, d['h7'][n][k], marks[n][k]))
    out['marks_inconsistent_with_stored_values'] = bad
    res = {}
    for c in ('G', 'C', 'T7', 'C7'):
        names = ['%s_s%d' % (c, s) for s in range(1, 6)]
        per = {n: {'fit': sum(marks[n][k] for k in fit), 'held': sum(marks[n][k] for k in held), 'oldheld': sum(marks[n][k] for k in old),
                   'h6': sum(marks[n][k] for k in h6), 'h7': sum(marks[n][k] for k in H7)} for n in names}
        seeds = {k: sum(marks[n][k] for n in names) for k in fit + held}
        fr = [k for k in fit if seeds[k] >= 3]; hr = [k for k in held if seeds[k] >= 3]
        res[c] = {'per_seed': per, 'fit_reached': fr, 'held_reached': hr, 'n_fit_reached': len(fr), 'n_held_reached': len(hr),
                  'seeds_matched': seeds, 'borderline_items(2 or 3 seeds)': {k: v for k, v in seeds.items() if v in (2, 3)},
                  'agrees_with_b7_json': fr == d['aggregate'][c]['fit_reached'] and hr == d['aggregate'][c]['held_reached'],
                  'per_seed_agrees_with_b7_json': all(per[n]['fit'] == d['summary'][n]['fit'] and per[n]['held'] == d['summary'][n]['held'] for n in names)}
        print(c, 'fit', len(fr), 'held', len(hr), res[c]['agrees_with_b7_json'], res[c]['per_seed_agrees_with_b7_json'], {n: (v['fit'], v['held']) for n, v in per.items()})
        print('   borderline', res[c]['borderline_items(2 or 3 seeds)'])
    out['candidates'] = res
    neither = [k for k in fit + held if k not in res['T7']['fit_reached'] + res['T7']['held_reached'] + res['C7']['fit_reached'] + res['C7']['held_reached']]
    out['reached_by_neither'] = neither; out['neither_agrees_with_b7_json'] = neither == d['reached_by_neither_T7_nor_C7']
    print('neither', neither, out['neither_agrees_with_b7_json']); print('inconsistent marks', bad)
    T, C = res['T7'], res['C7']
    failed = [c for c in ('T7', 'C7') if res[c]['n_fit_reached'] < 12]
    dh = T['n_held_reached'] - C['n_held_reached']
    if failed: reading = 'failed build (%s): comparison not interpreted' % ', '.join(failed)
    elif abs(dh) <= 1: reading = 'not separated (equal, or the difference is one item)'
    elif dh > 0 and T['n_fit_reached'] >= C['n_fit_reached']: reading = 'for the meaningless hypothesis (T7 more held-out, no fewer fit)'
    elif dh > 0: reading = 'T7 more held-out but fewer fit: no gain for the meaningless family under the rule; no reading written for this case'
    else: reading = 'against the meaningless hypothesis (C7 reaches more held-out items)'
    out['decision'] = {'T7': [T['n_fit_reached'], T['n_held_reached']], 'C7': [C['n_fit_reached'], C['n_held_reached']], 'held_diff_T_minus_C': dh, 'reading': reading,
                       'failed_build_by_mean_fit(<12)': {c: sum(v['fit'] for v in res[c]['per_seed'].values()) / 5 for c in ('T7', 'C7')},
                       'failed_build_by_seed(<12)': {c: [n for n, v in res[c]['per_seed'].items() if v['fit'] < 12] for c in ('T7', 'C7')}}
    print(out['decision'])
    # bands centred on the pre-registration's quoted real values instead of the scored ones
    flips = []
    for n in marks:
        for k, c in PREREG_REAL.items():
            m = abs(d['h7'][n][k] - c) <= band(k, c)
            if bool(m) != marks[n][k]: flips.append({'corpus': n, 'item': k, 'value': d['h7'][n][k], 'recorded_mark': marks[n][k], 'prereg_centred_mark': bool(m)})
    out['prereg_centred_flips'] = flips; print('prereg-centred flips', flips)
    # how the degenerate ratio item behaves
    out['lb_retained_values'] = {n: d['h7'][n]['h7_lb_retained'] for n in marks}; out['lb_within_values'] = {n: d['h7'][n]['h7_lb_within'] for n in marks}
    out['h7_marks'] = {n: {k: marks[n][k] for k in H7} for n in marks}
    out['calibration'] = {n: {'fit': sum(marks[n][k] for k in fit), 'held': sum(marks[n][k] for k in held), 'failed': [k for k in fit + held if not marks[n][k]]}
                          for n in ('voynich_ZL', 'voynich_A', 'voynich_B')}
    out['vocab_items'] = {k: {'real': rv[k], 'tol': tol[k], 'T7': [full['T7_s%d' % s][k] for s in range(1, 6)], 'C7': [full['C7_s%d' % s][k] for s in range(1, 6)]}
                          for k in ('c_ttr', 'c_hapax_types', 'c_hapax_tokens', 'c_heaps', 'j_one_page', 'b_len_sd', 'b_len9', 'f_irrev')}
    merge_out('recount', out)


# ------------------------------------------------------------------------------------------------ vocabulary ceiling
def cmd_ceiling():
    import b5_generators as g5, b7_generators as g7, a4_selfcitation as a4, b5_tune as t5, b6_tune as t6
    ok = set()
    for t in itertools.product(g5.PREFIX, g5.CORE, g5.SUFFIX):
        s = ''.join(t)
        if s and a4.valid([h for x in t if x for h in g7.tok(x)]): ok.add(s)
    long_ok = None
    real_t, tol_t, real_f, tol_f = t6.reference()
    realp = g5.real_pages(); rw = [w for p in realp for ln in p['lines'] for w in ln['words']]
    out = {'slot_inventory': [len(g5.PREFIX), len(g5.CORE), len(g5.SUFFIX)], 'slot_combinations': len(g5.PREFIX) * len(g5.CORE) * len(g5.SUFFIX),
           'valid_distinct_words': len(ok), 'real_tokens': len(rw), 'real_types': len(set(rw)),
           'real_types_expressible_in_three_slots': len(set(rw) & ok), 'real_tokens_expressible': sum(1 for w in rw if w in ok),
           'ttr_ceiling_if_every_valid_word_used': len(ok) / len(rw), 'real_ttr': real_f['c_ttr'], 'tol_ttr': tol_f['c_ttr'],
           'ttr_needed_min': real_f['c_ttr'] - tol_f['c_ttr'], 'types_needed_min': (real_f['c_ttr'] - tol_f['c_ttr']) * len(rw)}
    print({k: v for k, v in out.items()}, flush=True)
    P = json.load(open(os.path.join(_HERE, 'b7_params_T.json')))['params']
    def ev(par, seed=101):
        pages = g7.make_T7(seed, **par); T = t6.target_items(pages); F = t5.fit_items(pages)
        d = {k: abs(T[k] - real_t[k]) / tol_t[k] for k in t6.TARGET}; d.update({k: abs(F[k] - real_f[k]) / tol_f[k] for k in t5.FIT})
        tr = g7.TableReuse(seed, **par)
        return {'fit': sum(v <= 1 for v in d.values()), 'matched': [k for k, v in d.items() if v <= 1], 'c_ttr': F['c_ttr'], 'c_hapax_types': F['c_hapax_types'],
                'c_hapax_tokens': F['c_hapax_tokens'], 'c_heaps': F['c_heaps'], 'distinct_table_words_A': len({''.join(t) for t in tr.table['A']}),
                'types': len({w for p in pages for ln in p['lines'] for w in ln['words']})}
    scan = []
    for n in (200, 400, 674, 1000, 1500, 2000, 3000, 4000, 8000):
        r = ev(dict(P, n_types=n)); r['n_types'] = n; r['other'] = 'frozen T7 parameters'; scan.append(r)
        print(n, r['fit'], round(r['c_ttr'], 4), round(r['c_hapax_types'], 3), round(r['c_heaps'], 3), r['distinct_table_words_A'], r['types'], flush=True)
    # the most type-rich corner of the tuner's box: flat table, everything modified
    for par in (dict(P, n_types=8000, zipf=0.5, p_mod=1.0, p_reuse=0.8, overlap=0.0), dict(P, n_types=8000, zipf=0.5, p_mod=1.0, p_reuse=0.0, overlap=0.0),
                dict(P, n_types=8000, zipf=0.5), dict(P, n_types=8000, zipf=1.5)):
        r = ev(par); r['n_types'] = 8000; r['other'] = {k: par[k] for k in ('zipf', 'p_mod', 'p_reuse', 'overlap')}; scan.append(r)
        print(r['other'], r['fit'], round(r['c_ttr'], 4), round(r['c_hapax_types'], 3), round(r['c_heaps'], 3), r['distinct_table_words_A'], r['types'], flush=True)
    out['scan_seed101'] = scan
    out['real_fit'] = {k: real_f[k] for k in ('c_ttr', 'c_hapax_types', 'c_hapax_tokens', 'c_heaps')}; out['tol_fit'] = {k: tol_f[k] for k in ('c_ttr', 'c_hapax_types', 'c_hapax_tokens', 'c_heaps')}
    merge_out('ceiling', out)


# ------------------------------------------------------------------------------------------------ tuner replay
def cmd_replay():
    """same rng (7071), same trial order and acceptance rule as b7_tune.py for T; writes nothing but its own log."""
    import b5_tune as t5, b6_tune as t6, b7_generators as g7
    RANGES = {'n_types': (200, 8000), 'zipf': (0.5, 1.5), 'p_reuse': (0, 0.8), 'tau': (2, 400), 'p_mod': (0, 1), 'overlap': (0, 1), 'ab_rot': (0, 6)}
    LOG = {'tau', 'n_types'}; INT = {'ab_rot'}
    real_t, tol_t, real_f, tol_f = t6.reference(); rng = random.Random(7071); t0 = time.time()
    def objective(par):
        pages = g7.make_T7(101, **par); T = t6.target_items(pages); F = t5.fit_items(pages)
        d = {k: abs(T[k] - real_t[k]) / tol_t[k] for k in t6.TARGET}; d.update({k: abs(F[k] - real_f[k]) / tol_f[k] for k in t5.FIT})
        return (-sum(v <= 1 for v in d.values()), sum(min(v, 6) for v in d.values())), [k for k, v in d.items() if v <= 1], F
    def draw():
        par = {}
        for k, (a, b) in RANGES.items():
            v = math.exp(rng.uniform(math.log(a), math.log(b))) if k in LOG else rng.uniform(a, b)
            par[k] = int(round(v)) if k in INT else v
        return par
    trials = [dict(g7.T7_DEFAULTS)] + [draw() for _ in range(150)]; best = None; rows = []
    def rec(phase, i, par):
        nonlocal best
        L, M, F = objective(par); new = best is None or L < best[0]
        if new: best = (L, par)
        rows.append({'phase': phase, 'i': i, 'fit': -L[0], 'dist': L[1], 'par': par, 'best': new, 'c_ttr': F['c_ttr'], 'c_hapax_types': F['c_hapax_types'],
                     'c_heaps': F['c_heaps'], 'matched': M})
        print('[%5.0fs] %s %d fit %d dist %.2f n_types %.0f ttr %.4f %s' % (time.time() - t0, phase, i, -L[0], L[1], par['n_types'], F['c_ttr'], 'BEST' if new else ''), flush=True)
    for i, par in enumerate(trials): rec('random', i, par)
    for i in range(75):
        par = {}
        for k, (a, b) in RANGES.items():
            if k in LOG: v = math.exp(math.log(best[1][k]) + rng.gauss(0, 0.08 * (math.log(b) - math.log(a))))
            else: v = best[1][k] + rng.gauss(0, 0.08 * (b - a))
            v = min(max(v, a), b); par[k] = int(round(v)) if k in INT else v
        rec('refine', i, par)
    frozen = json.load(open(os.path.join(_HERE, 'b7_params_T.json')))
    merge_out('replay', {'rows': rows, 'best': {'fit': -best[0][0], 'dist': best[0][1], 'par': best[1]},
                         'reproduces_b7_params_T': all(abs(best[1][k] - frozen['params'][k]) < 1e-9 for k in best[1]) and -best[0][0] == frozen['fit_matches'],
                         'runtime_s': round(time.time() - t0)})


if __name__ == '__main__':
    {'h7': cmd_h7, 'recount': cmd_recount, 'ceiling': cmd_ceiling, 'replay': cmd_replay}[sys.argv[1]]()
