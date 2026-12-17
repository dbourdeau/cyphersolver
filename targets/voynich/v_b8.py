"""v_b8.py -- independent check of b8 (b8_PREREG.md, b8_generators.py, b8_score.py, results/b8.json).  13 Dec 2026.

usage (PYTHONUTF8=1 python v_b8.py <cmd>):
  inspect   what the S1 / S2 objects really hold; tables rebuilt in a private, empty cache and compared with the
            author's cached pickles
  recount   summary recounted from the marks; marks recomputed from the stored values with b7's real values / tolerances
  items     five battery items re-implemented here, on regenerated S1 seed 1 and S2 seed 1, against results/b8.json
  fair      sequential-reading cipher (p_jump = 0) with ordered against shuffled Latin, seeds 1-3; plain Latin ordered
            against shuffled as a check that the battery can see order at all
Each command merges its block into results/v_b8.json.  results/v_b8.md was written by hand from that file.
Tables are built in a private cache directory (V_B8_CACHE, default <tmp>/v_b8_cache), never in the author's.
"""
import sys, os, json, random, collections, pickle, tempfile, statistics, time
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
AUTHOR_CACHE = os.environ.get('B6_CACHE', os.path.join(tempfile.gettempdir(), 'b6cache'))
MYCACHE = os.environ.get('V_B8_CACHE', os.path.join(tempfile.gettempdir(), 'v_b8_cache'))
os.environ['B6_CACHE'] = MYCACHE
OUTJ = os.path.join(_HERE, 'results', 'v_b8.json')
OK = set('abcdefghiklmnopqrstuvxyz')


def merge_out(key, val):
    d = json.load(open(OUTJ, encoding='utf-8')) if os.path.exists(OUTJ) else {}
    d[key] = val
    json.dump(d, open(OUTJ, 'w', encoding='utf-8'), indent=1, default=str)


def J(name): return json.load(open(os.path.join(_HERE, 'results', name), encoding='utf-8'))


def par7(): return json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']


# ------------------------------------------------------------------------------------------------ inspect
def inspect():
    import b5_generators as g5, b6_generators as g6, b7_generators as g7, b8_generators as g8
    assert g6._CACHE_DIR == MYCACHE
    par = par7(); R = {'private_cache': MYCACHE, 'author_cache': AUTHOR_CACHE}
    before = (g5.STREAMS, g5.pliny_words, g6._CACHE_DIR)
    pl = {k: [w for b in v for w in g5.pliny_words(b)] for k, v in g5.STREAMS.items()}
    pl_ok = {k: [w for w in v if set(w) <= OK] for k, v in pl.items()}
    pl_types = {w for v in pl.values() for w in v}
    pl_nomen = {w for w, _ in collections.Counter(w for v in pl.values() for w in v).most_common(int(round(par['nomen'])))}
    per_seed = {}
    for seed in (1, 2, 3, 4, 5):
        r = {}
        c7 = g7.SlotCipher7(seed, **dict(par))
        s1 = g8.Shuffled7(seed, **dict(par))
        s2 = g8.Invented7(seed, **dict(par))
        r['patches_restored'] = (g5.STREAMS, g5.pliny_words, g6._CACHE_DIR) == before and not any(
            k for k in g6._TABLES if False)
        # ---- S1
        r['S1_table_is_C7'] = s1.table == c7.table and s1.nomen == c7.nomen and s1.bigrams == c7.bigrams
        r['S1_C7_nomen_is_pliny_top'] = c7.nomen == pl_nomen
        r['S1_streams_permutation'] = all(sorted(s1.streams[k]) == sorted(c7.streams[k]) for k in c7.streams)
        r['S1_C7_streams_are_pliny_ok'] = all(c7.streams[k] == pl_ok[k] for k in pl_ok)
        r['S1_share_positions_unchanged'] = {k: round(sum(a == b for a, b in zip(s1.streams[k], c7.streams[k])) / len(c7.streams[k]), 4) for k in c7.streams}
        chk = random.Random(seed * 13 + 5); mine = {}
        for k in sorted(c7.streams):
            v = list(c7.streams[k]); chk.shuffle(v); mine[k] = v
        r['S1_shuffle_matches_prereg_rng'] = mine == s1.streams
        # ---- S2
        src = g8.invented_streams(seed)
        r['S2_streams_are_invented'] = all(s2.streams[k] == src[k] for k in src) and set(s2.streams) == set(src)
        allw = [w for k in src for w in src[k]]          # same order as _build sees them
        cnt = collections.Counter(allw)
        my_nomen = {w for w, _ in cnt.most_common(int(round(par['nomen'])))}
        bg = collections.Counter(a + b for w in allw for a, b in zip(w, w[1:]))
        my_bg = {b for b, _ in bg.most_common(60)}
        r['S2_nomen_from_invented'] = s2.nomen == my_nomen
        r['S2_bigrams_from_invented'] = s2.bigrams == my_bg
        r['S2_table_units_ok'] = set(s2.table['A']) == (OK | my_bg | my_nomen) and set(s2.table['B']) == set(s2.table['A'])
        r['S2_table_differs_from_C7'] = s2.table != c7.table
        inv_types = set(cnt)
        r['S2_tokens'] = {k: len(src[k]) for k in src}; r['pliny_tokens_ok'] = {k: len(pl_ok[k]) for k in pl_ok}
        r['S2_types'] = {k: len(set(src[k])) for k in src}; r['pliny_types_ok'] = {k: len(set(pl_ok[k])) for k in pl_ok}
        r['S2_nomen_size'] = len(s2.nomen)
        r['S2_nomen_also_pliny_word'] = len(s2.nomen & pl_types)
        r['S2_nomen_also_pliny_nomen'] = len(s2.nomen & pl_nomen)
        r['S2_all_types'] = len(inv_types); r['S2_all_types_also_pliny_word'] = len(inv_types & pl_types)
        r['S2_tokens_that_are_pliny_words'] = round(sum(c for w, c in cnt.items() if w in pl_types) / len(allw), 4)
        r['S2_bigrams_shared_with_pliny_bigrams'] = len(s2.bigrams & c7.bigrams)
        # nomenclator's real-word rate against the invented types of the same length (chance for a trigram chain)
        bylen = collections.defaultdict(lambda: [0, 0])
        for w in inv_types:
            bylen[len(w)][0] += 1; bylen[len(w)][1] += w in pl_types
        exp = sum(bylen[len(w)][1] / bylen[len(w)][0] for w in s2.nomen)
        r['S2_nomen_pliny_words_expected_by_length'] = round(exp, 1)
        r['S2_nomen_len_mean'] = round(statistics.mean(len(w) for w in s2.nomen), 2)
        r['S2_all_types_len_mean'] = round(statistics.mean(len(w) for w in inv_types), 2)
        r['S2_stream_len_mean_tokens'] = round(statistics.mean(len(w) for w in allw), 3)
        r['pliny_len_mean_tokens'] = round(statistics.mean(len(w) for v in pl_ok.values() for w in v), 3)
        r['S2_nomen_token_share'] = round(sum(cnt[w] for w in s2.nomen) / len(allw), 4)
        pc = collections.Counter(w for v in pl_ok.values() for w in v)
        r['pliny_nomen_token_share'] = round(sum(pc[w] for w in pl_nomen) / sum(pc.values()), 4)
        r['S2_hapax_share_of_types'] = round(sum(1 for v in cnt.values() if v == 1) / len(cnt), 4)
        r['pliny_hapax_share_of_types'] = round(sum(1 for v in pc.values() if v == 1) / len(pc), 4)
        if seed == 1:
            r['S2_sample_stream_herb_first40'] = src['herb'][:40]
            r['S2_sample_nomen_top30'] = [w for w, _ in cnt.most_common(30)]
            r['S2_nomen_pliny_words_listed'] = sorted(s2.nomen & pl_types)
            r['pliny_sample_nomen_top30'] = [w for w, _ in collections.Counter(w for v in pl.values() for w in v).most_common(30)]
        # ---- the author's cached pickles against the fresh builds
        key = 'tab_%s.pkl' % '_'.join(str(x) for x in (seed, round(par['nomen']), round(par['homo']), round(par['overlap'], 6), int(round(par['ab_rot']))))
        for lab, path, obj in (('C7', os.path.join(AUTHOR_CACHE, key), c7), ('S2', os.path.join(AUTHOR_CACHE, 'b8_S2', key), s2)):
            if os.path.exists(path):
                st, bgs, nm, tb = pickle.load(open(path, 'rb'))
                r[f'author_cache_{lab}_equals_fresh'] = (bgs == obj.bigrams and nm == obj.nomen and tb == obj.table and
                                                        {k: [w for w in v if set(w) <= OK] for k, v in st.items()} == obj.streams)
            else:
                r[f'author_cache_{lab}_equals_fresh'] = 'no cached file'
        per_seed[seed] = r
        print(seed, json.dumps({k: v for k, v in r.items() if 'sample' not in k and 'listed' not in k}), flush=True)
    R['per_seed'] = per_seed
    merge_out('inspect', R)


# ------------------------------------------------------------------------------------------------ recount
def lists():
    import b3_bakeoff as b3
    TARGET = ['d_adj_exact', 'd_adj_ld1', 'j_jacc_excess', 'k_jsd_halves']
    FIT = [k for k, _ in b3.ITEMS if k[0] in 'abcf'] + TARGET
    OLD = [k for k, _ in b3.ITEMS if k[0] in 'degkhij' and k not in TARGET]
    H6 = ['h6_class_k12', 'h6_lag1', 'h6_lag5', 'h6_lag20', 'h6_AB_jaccard']
    H7 = ['h7_e2_decay', 'h7_lb_within', 'h7_lb_retained', 'h7_bigram_repeat', 'h7_len_autocorr']
    return FIT, OLD, H6, H7, [k for k, _ in b3.ITEMS]


def marks_of(full, h6, h7, B7):
    FIT, OLD, H6, H7, ALL = lists()
    rf = B7['full']['voynich_ZL']; tol = B7['tol_full']; r6 = B7['h6']['voynich_ZL']; r7 = B7['h7']['voynich_ZL']
    ABS = {'h7_lb_retained': 0.10, 'h7_len_autocorr': 0.02}
    m = {k: bool(full[k] is not None and abs(full[k] - rf[k]) <= tol[k]) for k in ALL}
    m.update({k: bool(abs(h6[k] - r6[k]) <= 0.25 * abs(r6[k])) for k in H6})
    m.update({k: bool(abs(h7[k] - r7[k]) <= max(0.25 * abs(r7[k]), ABS.get(k, 0))) for k in H7})
    return m


def recount():
    import b7_score as s7
    B7 = J('b7.json'); B8 = J('b8.json'); FIT, OLD, H6, H7, ALL = lists(); HELD = OLD + H6 + H7
    R = {'lists_equal_b7_score': FIT == s7.FIT and OLD == s7.OLDHELD and H6 == s7.H6 and H7 == s7.H7,
         'n_fit': len(FIT), 'n_held': len(HELD)}
    # tolerances in b7.json against the b3 rule recomputed from b7.json's own values
    rf = B7['full']['voynich_ZL']; a = B7['full']['autocopist_s19']; b = B7['full']['autocopist_s7']
    R['b7_tol_recomputed_equal'] = all(abs(B7['tol_full'][k] - max(0.10 * abs(rf[k]), abs(a[k] - b[k]))) < 1e-12 for k in ALL)
    diff = []
    for n in B8['marks']:
        m = marks_of(B8['full'][n], B8['h6'][n], B8['h7'][n], B7)
        diff += [(n, k) for k in m if m[k] != B8['marks'][n][k]]
    R['marks_recomputed_differences'] = diff
    R['per_seed'] = {n: {'fit': sum(B8['marks'][n][k] for k in FIT), 'held': sum(B8['marks'][n][k] for k in HELD)} for n in B8['marks']}
    R['per_seed_equals_summary'] = all(R['per_seed'][n] == {'fit': B8['summary'][n]['fit'], 'held': B8['summary'][n]['held']} for n in B8['marks'])
    agg = {}
    for c, src in (('C7', B7), ('S1', B8), ('S2', B8)):
        names = [f'{c}_s{s}' for s in range(1, 6)]
        cnt = {k: sum(src['marks'][n][k] for n in names) for k in FIT + HELD}
        agg[c] = {'fit_reached': [k for k in FIT if cnt[k] >= 3], 'held_reached': [k for k in HELD if cnt[k] >= 3],
                  'seed_counts': cnt,
                  'fit_per_seed': [sum(src['marks'][n][k] for k in FIT) for n in names],
                  'held_per_seed': [sum(src['marks'][n][k] for k in HELD) for n in names]}
        agg[c]['n_fit'] = len(agg[c]['fit_reached']); agg[c]['n_held'] = len(agg[c]['held_reached'])
        agg[c]['fit_mean'] = statistics.mean(agg[c]['fit_per_seed']); agg[c]['held_mean'] = statistics.mean(agg[c]['held_per_seed'])
        agg[c]['fragile_3_of_5_or_2_of_5'] = {k: v for k, v in cnt.items() if v in (2, 3)}
    R['aggregate'] = agg
    R['agg_equals_b8_json'] = all(agg[c]['fit_reached'] == B8['aggregate'][c]['fit_reached'] and agg[c]['held_reached'] == B8['aggregate'][c]['held_reached'] for c in ('C7', 'S1', 'S2'))
    R['C7_minus_S1'] = sorted(set(agg['C7']['fit_reached'] + agg['C7']['held_reached']) - set(agg['S1']['fit_reached'] + agg['S1']['held_reached']))
    R['C7_minus_S2'] = sorted(set(agg['C7']['fit_reached'] + agg['C7']['held_reached']) - set(agg['S2']['fit_reached'] + agg['S2']['held_reached']))
    R['S1_minus_C7'] = sorted(set(agg['S1']['fit_reached'] + agg['S1']['held_reached']) - set(agg['C7']['fit_reached'] + agg['C7']['held_reached']))
    R['S2_minus_C7'] = sorted(set(agg['S2']['fit_reached'] + agg['S2']['held_reached']) - set(agg['C7']['fit_reached'] + agg['C7']['held_reached']))
    R['params_in_b8_json_equal_frozen'] = B8['params'] == par7()
    import hashlib
    R['prereg_sha_matches'] = hashlib.sha256(open(os.path.join(_HERE, 'b8_PREREG.md'), 'rb').read()).hexdigest() == B8['prereg_sha256']
    # item-by-item seed counts, C7 / S1 / S2
    R['seed_count_table'] = {k: [agg[c]['seed_counts'][k] for c in ('C7', 'S1', 'S2')] for k in FIT + HELD}
    merge_out('recount', R)
    print(json.dumps({k: v for k, v in R.items() if k not in ('aggregate', 'seed_count_table')}, indent=1))
    for c in agg: print(c, agg[c]['n_fit'], agg[c]['n_held'], agg[c]['fit_per_seed'], agg[c]['held_per_seed'], agg[c]['fragile_3_of_5_or_2_of_5'])


# ------------------------------------------------------------------------------------------------ items (own code)
def my_items(pages):
    flat = []; per_page = []
    for p in pages:
        s = set()
        for ln in p['lines']:
            for w in ln['words']:
                flat.append(w); s.add(w)
        per_page.append(s)
    n = len(flat); freq = {}
    for w in flat: freq[w] = freq.get(w, 0) + 1
    once = 0
    for w in freq:
        if freq[w] == 1: once += 1
    same = 0
    for i in range(1, n):
        if flat[i] == flat[i - 1]: same += 1
    pages_of = {}
    for s in per_page:
        for w in s: pages_of[w] = pages_of.get(w, 0) + 1
    return {'c_ttr': len(freq) / n, 'c_hapax_types': once / len(freq), 'b_len_mean': sum(map(len, flat)) / n,
            'd_adj_exact': same / (n - 1), 'j_one_page': sum(1 for v in pages_of.values() if v == 1) / len(pages_of),
            'tokens': n, 'types': len(freq)}


def items():
    import b8_generators as g8
    B8 = J('b8.json'); par = par7(); R = {}
    for name, mk in (('S1_s1', g8.make_S1), ('S2_s1', g8.make_S2)):
        mine = my_items(mk(1, **dict(par)))
        R[name] = {k: {'mine': mine[k], 'b8_json': B8['full'][name][k], 'diff': mine[k] - B8['full'][name][k]} for k in mine if k in B8['full'][name]}
        R[name]['tokens'] = mine['tokens']; R[name]['types'] = mine['types']
        print(name, json.dumps(R[name], indent=1), flush=True)
    merge_out('items', R)


# ------------------------------------------------------------------------------------------------ fairness
def fair():
    import numpy  # noqa (e2)
    import a4_selfcitation as a4, b3_bakeoff as b3, b5_generators as g5, b6_generators as g6, b6_score as s6, b7_score as s7, b7_generators as g7, b8_generators as g8, e2_vertical as e2
    t0 = time.time()
    B7 = J('b7.json'); B8 = J('b8.json'); FIT, OLD, H6, H7, ALL = lists(); HELD = OLD + H6 + H7; KEYS = FIT + HELD
    P6 = json.load(open(os.path.join(_HERE, 'b6_params.json')))['C']; par6 = dict(P6['params_b5'], **P6['params_new'])
    p7 = par7(); p7j0 = dict(p7, p_jump=0.0)
    skel, metas = g7._real()
    zl = b3.load_zl_lang(); e2pages = {p['folio']: p for p in e2.load()}; ref = [e2pages[p['folio']] for p in zl]

    def run_cipher(par, seed, mode):
        """mode: 'ord' sequential Latin; 'shufread' the words the ordered run consumed, shuffled (order only);
        'shufall' each whole stream shuffled as S1 does (order and which part of Pliny is read)"""
        c = g7.SlotCipher7(seed, **dict(par)); consumed = None
        if mode != 'ord':
            if mode == 'shufread':
                c0 = g7.SlotCipher7(seed, **dict(par)); c0.generate(skel, metas); consumed = dict(c0.cursor)
            r = random.Random(seed * 13 + 5); st = {}
            for k in sorted(c.streams):
                v = list(c.streams[k])
                if mode == 'shufread':
                    n = min(consumed.get(k, 0), len(v)); head = v[:n]; r.shuffle(head); v = head + v[n:]
                else:
                    r.shuffle(v)
                st[k] = v
            c.streams = st
        pages = c.generate(skel, metas)
        return pages, dict(c.cursor)

    def score(pages, name):
        xf = {}
        full = b3.battery(pages, name, xf); h6 = s6.h6_items(pages); h7 = s7.h7_items(pages, ref)
        v = dict(full); v.update(h6); v.update(h7)
        m = marks_of(full, h6, h7, B7)
        print(f'[{time.time()-t0:5.0f}s] {name}: fit {sum(m[k] for k in FIT)} held {sum(m[k] for k in HELD)}', flush=True)
        return {'values': v, 'marks': m, 'fit': sum(m[k] for k in FIT), 'held': sum(m[k] for k in HELD)}

    R = {'runs': {}, 'cursor': {}}
    # 0. pipeline check: C7 seed 1 against b7.json, S1 / S2 seed 1 against b8.json
    chk = {}
    for name, pages, src in (('C7_s1', g7.make_C7(1, **dict(p7)), B7), ('S1_s1', g8.make_S1(1, **dict(p7)), B8), ('S2_s1', g8.make_S2(1, **dict(p7)), B8)):
        s = score(pages, name); stored = dict(src['full'][name]); stored.update(src['h6'][name]); stored.update(src['h7'][name])
        chk[name] = {'max_abs_diff': max(abs(s['values'][k] - stored[k]) for k in KEYS), 'marks_equal': all(s['marks'][k] == src['marks'][name][k] for k in KEYS),
                     'fit': s['fit'], 'held': s['held']}
    R['pipeline_reproduces_stored'] = chk; print(chk, flush=True)
    # 1. plain Latin (no cipher): can the battery see word order at all?
    herb = [w for b in g5.STREAMS['herb'] for w in g5.pliny_words(b) if set(w) <= OK]
    need = sum(n for pl in skel for (n, _, _) in pl)
    for mode in ('ord', 'shuf'):
        ws = herb[:need]
        if mode == 'shuf': ws = list(ws); random.Random(18).shuffle(ws)
        pages = a4.pour(ws, skel)
        for p, (_, lang, _) in zip(pages, metas): p['lang'] = lang
        R['runs'][f'plainlatin_{mode}'] = score(pages, f'plainlatin_{mode}')
    # 2. sequential-reading ciphers
    for tag, par in (('C6', par6), ('C7j0', p7j0)):
        for seed in (1, 2, 3):
            for mode in (('ord', 'shufread', 'shufall') if tag == 'C6' else ('ord', 'shufread')):
                pages, cur = run_cipher(par, seed, mode); n = f'{tag}_{mode}_s{seed}'
                R['runs'][n] = score(pages, n); R['cursor'][n] = cur
        merge_out('fair', R)
    # 3. paired comparison
    cmp = {}
    def block(a, b, label):
        names_a = [n for n in R['runs'] if n.startswith(a)]; names_b = [n for n in R['runs'] if n.startswith(b)]
        out = {}
        for k in KEYS:
            va = [R['runs'][n]['values'][k] for n in names_a]; vb = [R['runs'][n]['values'][k] for n in names_b]
            ma = [R['runs'][n]['marks'][k] for n in names_a]; mb = [R['runs'][n]['marks'][k] for n in names_b]
            sd = statistics.pstdev(va + vb) if len(va) > 1 else None
            sdw = (statistics.pstdev(va) + statistics.pstdev(vb)) / 2 if len(va) > 1 else None
            out[k] = {'a_mean': statistics.mean(va), 'b_mean': statistics.mean(vb), 'diff': statistics.mean(va) - statistics.mean(vb),
                      'within_sd': sdw, 'marks_a': sum(ma), 'marks_b': sum(mb), 'same_sign_all_seeds': all(x > y for x, y in zip(va, vb)) or all(x < y for x, y in zip(va, vb)),
                      'real': (B7['full']['voynich_ZL'].get(k) if k in B7['full']['voynich_ZL'] else (B7['h6']['voynich_ZL'].get(k) if k in B7['h6']['voynich_ZL'] else B7['h7']['voynich_ZL'][k])),
                      'group': 'fit' if k in FIT else 'held'}
        cmp[label] = {'items': out,
                      'fit_a': [R['runs'][n]['fit'] for n in names_a], 'fit_b': [R['runs'][n]['fit'] for n in names_b],
                      'held_a': [R['runs'][n]['held'] for n in names_a], 'held_b': [R['runs'][n]['held'] for n in names_b],
                      'items_marks_differ_in_2plus_seeds': [k for k in KEYS if abs(out[k]['marks_a'] - out[k]['marks_b']) >= 2] if len(names_a) > 1 else
                                                           [k for k in KEYS if out[k]['marks_a'] != out[k]['marks_b']]}
    block('plainlatin_ord', 'plainlatin_shuf', 'plain_ord_vs_shuf')
    block('C6_ord', 'C6_shufread', 'C6_ord_vs_shufread'); block('C6_ord', 'C6_shufall', 'C6_ord_vs_shufall')
    block('C7j0_ord', 'C7j0_shufread', 'C7j0_ord_vs_shufread')
    R['compare'] = cmp
    merge_out('fair', R)
    for lab, c in cmp.items():
        print('\n==', lab, 'fit', c['fit_a'], c['fit_b'], 'held', c['held_a'], c['held_b'], 'marks differ:', c['items_marks_differ_in_2plus_seeds'])
        for k, o in c['items'].items():
            flag = ''
            if o['within_sd'] is not None and o['same_sign_all_seeds'] and abs(o['diff']) > 3 * max(o['within_sd'], 1e-12): flag = ' <-- consistent'
            print(f"  {k:18s} {o['group']:4s} real {o['real']:.4g}  a {o['a_mean']:.4g} b {o['b_mean']:.4g} diff {o['diff']:+.3g} sd {o['within_sd'] if o['within_sd'] is None else round(o['within_sd'], 5)} marks {o['marks_a']}/{o['marks_b']}{flag}")


if __name__ == '__main__':
    {'inspect': inspect, 'recount': recount, 'items': items, 'fair': fair}[sys.argv[1]]()
