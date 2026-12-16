"""v_e11.py -- independent check of e11 N0 (C7 re-tuned with p_null = 0).  Read-only on everything else.
usage: python v_e11.py seed <s> [N0]      one generation, scored; appends a JSON line to the file in V_E11_OUT
       python v_e11.py ref                compares results/b7.json values and tolerances with b6_tune.reference()
       python v_e11.py report             prints the table from the JSON lines
Does not import e11_tune.py, e10_tune.py or b7_tune.py.  The 21 items are computed here (own code on top of the
low-level helpers b3.char_entropies / page_strings / heaps_exponent / jsd / bigram_dist and a4.zipf_slope /
merge_glyphs / ld1), compared with the manuscript values and tolerances stored in results/b7.json, and then
cross-checked against b5_tune.fit_items and b6_tune.target_items.  Tables are rebuilt in a private cache
(set B6_CACHE before running) so nothing written by the tuner is reused.
"""
import sys, os, json, math, random, collections, time
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import a4_selfcitation as a4, b3_bakeoff as b3, b7_generators as g7

OUT = os.environ.get('V_E11_OUT', os.path.join(_HERE, 'v_e11_out.jsonl'))
ITEMS = ['d_adj_exact', 'd_adj_ld1', 'j_jacc_excess', 'k_jsd_halves', 'a_h0_raw', 'a_h1_raw', 'a_h2_raw', 'a_h3_raw', 'a_h2_mrg',
         'a_h3_mrg', 'b_len_mean', 'b_len_sd', 'b_len1', 'b_len9', 'c_zipf', 'c_ttr', 'c_hapax_types', 'c_hapax_tokens', 'c_heaps',
         'f_irrev', 'f_lock']


def items21(pages):
    words = [w for p in pages for ln in p['lines'] for w in ln['words']]; N = len(words); R = {}
    R['d_adj_exact'] = sum(words[i] == words[i + 1] for i in range(N - 1)) / (N - 1)
    R['d_adj_ld1'] = sum(a4.ld1(words[i], words[i + 1]) <= 1 for i in range(N - 1)) / (N - 1)
    sets = [set(w for ln in p['lines'] for w in ln['words']) for p in pages]
    jac = lambda a, b: len(a & b) / len(a | b) if (a | b) else 0.0
    adj = [jac(sets[i], sets[i + 1]) for i in range(len(sets) - 1)]
    rng = random.Random(1); rnd = []
    for _ in range(100):
        i, j = rng.sample(range(len(sets)), 2); rnd.append(jac(sets[i], sets[j]))
    R['j_jacc_excess'] = sum(adj) / len(adj) - sum(rnd) / len(rnd)
    ms = b3.page_strings(pages, merged=True); h = len(ms) // 2
    R['k_jsd_halves'] = b3.jsd(b3.bigram_dist(ms[:h]), b3.bigram_dist(ms[h:]))
    R['a_h0_raw'], R['a_h1_raw'], R['a_h2_raw'], R['a_h3_raw'] = b3.char_entropies(b3.page_strings(pages))
    _, _, R['a_h2_mrg'], R['a_h3_mrg'] = b3.char_entropies(ms)
    L = [len(w) for w in words]; mean = sum(L) / N
    R['b_len_mean'] = mean; R['b_len_sd'] = math.sqrt(sum((x - mean) ** 2 for x in L) / N)
    R['b_len1'] = L.count(1) / N; R['b_len9'] = sum(x >= 9 for x in L) / N
    cnt = collections.Counter(words); hap = sum(1 for v in cnt.values() if v == 1)
    R['c_zipf'] = a4.zipf_slope(words); R['c_ttr'] = len(cnt) / N
    R['c_hapax_types'] = hap / len(cnt); R['c_hapax_tokens'] = hap / N; R['c_heaps'] = b3.heaps_exponent(words)
    mw = [a4.merge_glyphs(w) for w in words]; bg = collections.Counter()
    for w in mw: bg.update(zip(w, w[1:]))
    top = [b for b, _ in bg.most_common(200)]
    R['f_irrev'] = sum(1 for (x, y) in top if bg.get((y, x), 0) == 0) / len(top)
    ti = {g for g, _ in collections.Counter(w[0] for w in mw).most_common(5)}
    tf = {g for g, _ in collections.Counter(w[-1] for w in mw).most_common(5)}
    R['f_lock'] = sum(1 for w in mw if w[0] in ti and w[-1] in tf) / N
    return R


class Logged(g7.SlotCipher7):
    """SlotCipher7 with every (language, unit, form) written down; the rng stream is untouched."""
    def token(self, unit, lang):
        t = super().token(unit, lang); self.log.append((lang, unit, t)); return t


def b7ref():
    B = json.load(open(os.path.join(_HERE, 'results', 'b7.json')))
    return B['full']['voynich_ZL'], B['tol_full'], B


def run_seed(seed, tag='N0'):
    t0 = time.time()
    S = json.load(open(os.path.join(_HERE, 'results', f'e11_{tag}.json'))); par = dict(S['params'])
    real, tol, B = b7ref()
    skel, metas = g7._real()
    c = Logged(seed, **par); c.log = []
    pages = c.generate(skel, metas)
    V = items21(pages)
    d = {k: abs(V[k] - real[k]) / tol[k] for k in ITEMS}
    rec = {'kind': 'seed', 'tag': tag, 'seed': seed, 'fit': sum(v <= 1 for v in d.values()), 'missed': sorted(k for k in ITEMS if d[k] > 1),
           'distance': sum(min(v, 6) for v in d.values()), 'near_edge': sorted(k for k in ITEMS if 0.9 <= d[k] <= 1.1),
           'values': V, 'dist': d}
    # cross-check of my item code against the tuner's item functions (reuse, for comparison only)
    import b5_tune as t5, b6_tune as t6
    W = dict(t6.target_items(pages), **t5.fit_items(pages))
    rec['max_abs_diff_vs_tuner_items'] = max(abs(V[k] - W[k]) for k in ITEMS)
    # table and text
    A = c.table['A']; Bt = c.table['B']; units = list(A)
    slots = sum(len(v) for v in A.values())
    owner = collections.defaultdict(set)
    for u, fs in A.items():
        for f in fs: owner[f].add(u)
    ownerB = collections.defaultdict(set)
    for u, fs in Bt.items():
        for f in fs: ownerB[f].add(u)
    short = [u for u in units if len(u) <= 2]
    log = c.log; words = [t for _, _, t in log]
    rec['table'] = {
        'units': len(units), 'units_len_le2': len(short), 'units_len_gt2': len(units) - len(short), 'nomen_set': len(c.nomen),
        'nomen_len_le2': sum(len(w) <= 2 for w in c.nomen), 'bigrams': len(c.bigrams),
        'slots_A': slots, 'distinct_forms_A': len(owner), 'distinct_forms_A_or_B': len(set(owner) | set(ownerB)),
        'B_is_A_units': sum(Bt[u] is A[u] or Bt[u] == A[u] for u in units),
        'forms_with_2plus_units': sum(len(v) > 1 for v in owner.values()),
        'slots_on_shared_forms': sum(1 for u, fs in A.items() for f in fs if len(owner[f]) > 1),
        'units_with_repeated_form_inside': sum(len(set(fs)) < len(fs) for fs in A.values()),
        'distinct_forms_short_units': len({f for u in short for f in A[u]}), 'slots_short_units': sum(len(A[u]) for u in short),
        'units_with_fewer_distinct_than_homo': sum(len(set(fs)) < len(fs) for fs in A.values()),
        'formula_size': (73 + int(round(par['nomen']))) * max(1, int(round(par['homo'])))}
    tab_forms = {lg: set(f for fs in c.table[lg].values() for f in fs) for lg in 'AB'}
    cnt = collections.Counter(words); N = len(words)
    used_units = {u for _, u, _ in log}
    nom_tok = sum(len(u) > 2 for _, u, _ in log)
    type_units = collections.defaultdict(set)
    for _, u, t in log: type_units[t].add(u)
    hap = {t for t, v in cnt.items() if v == 1}
    rec['text'] = {
        'tokens': N, 'types': len(cnt), 'tokens_not_from_own_unit_list': sum(t not in c.table[lg][u] for lg, u, t in log),
        'tokens_not_in_table': sum(t not in tab_forms[lg] for lg, _, t in log),
        'units_used': len(used_units), 'units_used_len_gt2': sum(len(u) > 2 for u in used_units),
        'share_tokens_from_word_units': nom_tok / N, 'share_tokens_from_letter_bigram_units': 1 - nom_tok / N,
        'types_from_word_units': sum(any(len(u) > 2 for u in us) for us in type_units.values()),
        'types_from_letter_bigram_units': sum(any(len(u) <= 2 for u in us) for us in type_units.values()),
        'hapax': len(hap), 'hapax_from_word_units': sum(any(len(u) > 2 for u in type_units[t]) for t in hap),
        'types_written_for_2plus_units': sum(len(us) > 1 for us in type_units.values()),
        'tokens_whose_form_has_2plus_table_units': sum(len(owner[t]) > 1 for _, _, t in log),
        'share_of_table_forms_used': len(cnt) / len(owner),
        'tokens_lang_B': sum(lg == 'B' for lg, _, _ in log)}
    # a reader's view of a word unit: how many times does each used word unit occur, against its 32 forms
    occ = collections.Counter(u for _, u, _ in log if len(u) > 2)
    rec['text']['word_units_used_once'] = sum(v == 1 for v in occ.values())
    rec['text']['median_occurrences_per_used_word_unit'] = sorted(occ.values())[len(occ) // 2] if occ else 0
    # the 16 older held-out items of b3 (not part of the registered e11 test), same stored tolerances
    try:
        full = b3.battery(pages, f'v_e11_{seed}', {})
        held = [k for k, _ in b3.ITEMS if k[0] in 'degkhij' and k not in ('d_adj_exact', 'd_adj_ld1', 'j_jacc_excess', 'k_jsd_halves')]
        ok = [k for k in held if full.get(k) is not None and abs(full[k] - real[k]) <= tol[k]]
        rec['oldheld'] = {'n_items': len(held), 'matched': len(ok), 'missed': sorted(set(held) - set(ok)),
                          'frozen_C7_b7': B['summary'].get(f'C7_s{seed}', {}).get('oldheld')}
    except Exception as e:
        rec['oldheld'] = {'error': repr(e)}
    rec['stored'] = ({'fit': S['fit_matches'], 'missed': S['missed']} if seed == 101 else S['seeds'].get(str(seed)))
    rec['runtime_s'] = round(time.time() - t0, 1)
    with open(OUT, 'a', encoding='utf-8') as f: f.write(json.dumps(rec) + '\n')
    print(json.dumps({k: v for k, v in rec.items() if k not in ('values', 'dist')}, indent=1), flush=True)


def ref():
    import b6_tune as t6
    real, tol, _ = b7ref(); rt, tt, rf, tf = t6.reference(); r2 = dict(rt, **rf); t2 = dict(tt, **tf)
    rec = {'kind': 'ref', 'items': len(r2), 'same_item_set': sorted(r2) == sorted(ITEMS),
           'max_abs_diff_real': max(abs(real[k] - r2[k]) for k in ITEMS), 'max_abs_diff_tol': max(abs(tol[k] - t2[k]) for k in ITEMS),
           'tol_diffs': {k: [tol[k], t2[k]] for k in ITEMS if abs(tol[k] - t2[k]) > 1e-12}}
    with open(OUT, 'a', encoding='utf-8') as f: f.write(json.dumps(rec) + '\n')
    print(json.dumps(rec, indent=1))


def report():
    rows = [json.loads(l) for l in open(OUT, encoding='utf-8')]
    seeds = {r['seed']: r for r in rows if r['kind'] == 'seed'}
    for s in sorted(seeds):
        r = seeds[s]; st = r.get('stored') or {}
        print(s, r['fit'], st.get('fit'), r['missed'] == st.get('missed') if st else None, 'near', r['near_edge'], 'missed', r['missed'],
              'oldheld', r['oldheld'].get('matched'), r['oldheld'].get('frozen_C7_b7'))
    for name, ss in (('1-5', range(1, 6)), ('6-10', range(6, 11)), ('1-10', range(1, 11))):
        if all(s in seeds for s in ss): print('mean', name, sum(seeds[s]['fit'] for s in ss) / len(ss))
    miss = collections.Counter(k for s in seeds for k in seeds[s]['missed']); print('missed counts', dict(miss))
    for s in sorted(seeds):
        print(s, {k: round(v, 2) for k, v in sorted(seeds[s]['dist'].items(), key=lambda kv: -kv[1])[:9]})


if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'seed': run_seed(int(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else 'N0')
    elif m == 'ref': ref()
    else: report()
