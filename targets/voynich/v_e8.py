"""v_e8.py -- independent check of e8 (e8_PREREG.md, e8_label_units.py, results/e8.json).

Written from the pre-registration.  Imports the generator (b7_generators.SlotCipher7) and, for one of two
parsers, e1_labels.clean; every measure is computed here.  Simulated classes are computed EXACTLY (enumeration of
every unit x form x table) rather than by 20,000 draws, so differences from e8.json beyond Monte Carlo error are real.
usage: PYTHONUTF8=1 python v_e8.py [--extra-seeds]     (prints JSON; writes nothing)
"""
import os, sys, re, json, random, statistics, collections, itertools
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import b7_generators as g7
import b6_generators as g6
import b5_generators as g5
import e1_labels as e1

SRC = os.path.join(_HERE, 'data', 'ZL3b-n.txt')
mean = statistics.mean


# ------------------------------------------------------------------------------------------------ observed
def my_clean(text):
    """own cleaning, written from the IVTFF conventions (not e1's code): drop comments, keep first reading of
    [a:b], unwrap {ligatures}, split on . and , ; keep only purely alphabetic words."""
    t = re.sub(r'<![^>]*>', '', text)
    t = t.replace('<->', '.')
    t = re.sub(r'<[^>]*>', '', t)
    t = re.sub(r'\[([^\]:]*):[^\]]*\]', r'\1', t)
    t = t.replace('{', '').replace('}', '')
    return [w for w in re.split(r'[.,]', t) if w and re.fullmatch(r'[A-Za-z]+', w)]


def parse():
    """returns list of loci: (folio, locus type 2 chars, words, n raw words incl. unreadable)"""
    loci = []; meta = {}
    for raw in open(SRC, encoding='utf-8', errors='replace'):
        raw = raw.rstrip('\n')
        if raw.startswith('#') or not raw.strip(): continue
        m = re.match(r'<([^.>,]+)>\s*<!([^>]*)>', raw)
        if m: meta[m.group(1)] = dict(re.findall(r'\$(\w)=(\w+)', m.group(2))); continue
        m = re.match(r'<([^.>]+)\.(\d+),(.)([A-Za-z])(\w*)>\s*(.*)$', raw)
        if not m: continue
        folio, ln, tag, lt, sub, text = m.groups()
        t = re.sub(r'<![^>]*>', '', text).replace('<->', '.'); t = re.sub(r'<[^>]*>', '', t)
        nraw = len([w for w in re.split(r'[.,]', t) if w])
        loci.append((folio, lt + sub, my_clean(text), nraw, e1.clean(text)))
    return loci, meta


def obs_measure(lab, text):
    T = set(text); types = set(lab)
    return {'label_tokens': len(lab), 'label_types': len(types), 'text_tokens': len(text),
            'share_tokens_in_text': sum(w in T for w in lab) / len(lab),
            'share_types_in_text': sum(w in T for w in types) / len(types),
            'len_label_tokens': mean(map(len, lab)), 'len_label_types': mean(map(len, types)), 'len_text': mean(map(len, text)),
            'len_ratio': mean(map(len, lab)) / mean(map(len, text)),
            'len_ratio_types_over_text_tokens': mean(map(len, types)) / mean(map(len, text))}


def observed():
    loci, meta = parse(); R = {}
    lab = [w for f, lt, ws, n, w1 in loci if lt[0] == 'L' for w in ws]
    labE = [w for f, lt, ws, n, w1 in loci if lt[0] == 'L' for w in w1]
    P = [w for f, lt, ws, n, w1 in loci if lt[0] == 'P' for w in ws]
    PE = [w for f, lt, ws, n, w1 in loci if lt[0] == 'P' for w in w1]
    PCR = [w for f, lt, ws, n, w1 in loci if lt[0] in 'PCR' for w in ws]
    PCRE = [w for f, lt, ws, n, w1 in loci if lt[0] in 'PCR' for w in w1]
    R['loci_by_type'] = dict(collections.Counter(lt for f, lt, ws, n, w1 in loci))
    R['prereg_paragraph_text__own_clean'] = obs_measure(lab, P)
    R['prereg_paragraph_text__e1_clean'] = obs_measure(labE, PE)
    R['script_PCR_text__own_clean'] = obs_measure(lab, PCR)
    R['script_PCR_text__e1_clean'] = obs_measure(labE, PCRE)
    # the generator's own "text": the P lines of the words TSV that the skeleton is made from
    import a4_selfcitation as a4
    tsv = [w for p in a4.load_zl() for ln in p['lines'] for w in ln['words']]
    R['tsv_P_text_used_by_generator__e1_clean_labels'] = obs_measure(labE, tsv)
    # one-word labels only (the pre-registration's argument is about one-word labels)
    one = [ws[0] for f, lt, ws, n, w1 in loci if lt[0] == 'L' and n == 1 and len(ws) == 1]
    multi = [w for f, lt, ws, n, w1 in loci if lt[0] == 'L' and n > 1 for w in ws]
    R['label_loci'] = {'loci': sum(lt[0] == 'L' for f, lt, ws, n, w1 in loci), 'one_word_loci': len(one),
                       'tokens_in_multiword_loci': len(multi)}
    R['one_word_loci_only__P'] = obs_measure(one, P)
    R['multiword_loci_only__P'] = obs_measure(multi, P) if multi else None
    # by label sub-type
    R['by_subtype__P'] = {}
    for st in sorted({lt for f, lt, ws, n, w1 in loci if lt[0] == 'L'}):
        l = [w for f, lt, ws, n, w1 in loci if lt == st for w in ws]
        if len(l) >= 20:
            m = obs_measure(l, P); R['by_subtype__P'][st] = {k: m[k] for k in ('label_tokens', 'share_tokens_in_text', 'len_label_tokens', 'len_ratio')}
    # other page only: does the label occur in paragraph text of a DIFFERENT folio
    byf = collections.defaultdict(set); cnt = collections.Counter()
    for f, lt, ws, n, w1 in loci:
        if lt[0] == 'P':
            byf[f] |= set(ws)
    for f in byf:
        for w in byf[f]: cnt[w] += 1
    labf = [(f, w) for f, lt, ws, n, w1 in loci if lt[0] == 'L' for w in ws]
    R['share_in_P_text_of_another_folio'] = sum(cnt[w] - (w in byf.get(f, ())) > 0 for f, w in labf) / len(labf)
    # text length dependence on the manuscript side: P text truncated / subsampled
    rng = random.Random(1); R['share_vs_text_tokens__P_random_subsample'] = {}
    for n in (5000, 10000, 20000, 30000, len(P)):
        v = []
        for _ in range(20):
            T = set(rng.sample(P, n)); v.append(sum(w in T for w in lab) / len(lab))
        R['share_vs_text_tokens__P_random_subsample'][n] = mean(v)
    # bootstrap over label tokens and over label loci (clustered) for the two observed numbers
    T = set(P); mt = mean(map(len, P)); L = [ws for f, lt, ws, n, w1 in loci if lt[0] == 'L' and ws]
    a = []; b = []
    for _ in range(2000):
        s = [w for ws in rng.choices(L, k=len(L)) for w in ws]
        a.append(sum(w in T for w in s) / len(s)); b.append(mean(map(len, s)) / mt)
    a.sort(); b.sort()
    R['bootstrap_over_loci_95'] = {'share': [a[50], a[1949]], 'len_ratio': [b[50], b[1949]]}
    # shape of the label length distribution, and length of in-text vs not-in-text labels
    R['label_len_sd'] = statistics.pstdev(map(len, lab)); R['text_len_sd'] = statistics.pstdev(map(len, P))
    R['label_len_hist'] = dict(sorted(collections.Counter(map(len, lab)).items()))
    it = [len(w) for w in lab if w in T]; nt = [len(w) for w in lab if w not in T]
    R['len_in_text_labels'] = mean(it); R['len_not_in_text_labels'] = mean(nt)
    R['len_ratio_in_text'] = mean(it) / mt; R['len_ratio_not_in_text'] = mean(nt) / mt
    # baseline: a random paragraph-text TYPE and a random hapax-free comparison
    types = sorted(T); R['len_ratio_of_text_types'] = mean(map(len, types)) / mt
    return R, lab, P


# ------------------------------------------------------------------------------------------------ simulated
class Tagged(g7.SlotCipher7):
    """SlotCipher7 with the same rng call sequence; records which tokens were nulls."""
    def token(self, unit, lang):
        rng = self.rng
        if rng.random() < self.p['p_null']:
            self.nullflag.append(1)
            return rng.choice(rng.choice(list(self.table[lang].values())))
        self.nullflag.append(0)
        key = (lang, unit)
        if self.q['p_sticky'] > 0 and key in self.last_h and rng.random() < self.q['p_sticky']:
            return self.last_h[key]
        t = rng.choice(self.table[lang][unit]); self.last_h[key] = t
        return t


def classes_of(c):
    # classes as the pre-registration names them: the 24 letters, the 60 pairs, the list's frequent words.
    # NB the list (c.nomen) holds 1- and 2-letter Latin words too; their table entries are short forms, and where
    # the word is also a letter or one of the 60 pairs it is the SAME table entry (see 'W3' for the 3+ letter words).
    letters = sorted(u for u in c.table['A'] if len(u) == 1)
    pairs = sorted(c.bigrams)
    words = sorted(c.nomen)
    freq = collections.Counter(w for v in c.streams.values() for w in v)
    return letters, pairs, words, freq


def exact(c, T, mt, langs='AB'):
    """exact expectation of (share in T, mean length / mt, sd of length) for a draw: unit by weight, table uniform
    over langs, form uniform over the unit's forms in that table."""
    letters, pairs, words, freq = classes_of(c); out = {}
    w3 = [w for w in words if len(w) > 2]; w12 = [w for w in words if len(w) <= 2]
    for name, units, wts in (('L', letters, None), ('P', pairs, None), ('W', words, None), ('Wf', words, [freq[w] for w in words]),
                             ('W3', w3, None), ('W3f', w3, [freq[w] for w in w3]), ('W12', w12, None), ('W12f', w12, [freq[w] for w in w12])):
        wts = wts or [1] * len(units); tot = sum(wts); hit = 0.0; ln = 0.0; ln2 = 0.0
        for u, w in zip(units, wts):
            for lg in langs:
                F = c.table[lg][u]; p = w / tot / len(langs) / len(F)
                for f in F:
                    hit += p * (f in T); ln += p * len(f); ln2 += p * len(f) ** 2
        out[name] = {'share_in_text': hit, 'len_ratio': ln / mt, 'len_mean': ln, 'len_sd': (ln2 - ln * ln) ** 0.5, 'units': len(units)}
    return out


def simulate(seed, par, double=False, cls=Tagged):
    skel, metas = g7._real()
    if double: skel, metas = skel + skel, metas + metas
    c = cls(seed, **par); c.nullflag = []
    pages = c.generate(skel, metas)
    words = [w for p in pages for ln in p['lines'] for w in ln['words']]
    langs = [('B' if p['lang'] == 'B' else 'A') for p in pages for ln in p['lines'] for w in ln['words']]
    return c, words, langs


def run_seed(seed, par, full=True):
    c, words, langs = simulate(seed, par)
    T = set(words); mt = mean(map(len, words))
    R = {'text_tokens': len(words), 'text_types': len(T), 'len_text': mt, 'len_text_sd': statistics.pstdev(map(len, words)),
         'null_share': mean(c.nullflag), 'exact': exact(c, T, mt)}
    letters, pairs, words_u, freq = classes_of(c)
    w12 = [w for w in words_u if len(w) <= 2]; tf = sum(freq[w] for w in words_u)
    R['checks'] = {'letters': len(letters), 'pairs': len(pairs), 'words': len(words_u),
                   'list_words_1_2_letters': len(w12), 'of_which_also_a_letter_or_pair_unit': sum(w in set(letters) | set(pairs) for w in w12),
                   'list_words_1_2_letters_list': w12, 'freq_weight_of_1_2_letter_words': sum(freq[w] for w in w12) / tf,
                   'two_letter_table_keys': sum(len(u) == 2 for u in c.table['A']),
                   'forms_per_unit': sorted({len(v) for t in c.table.values() for v in t.values()}),
                   'A_B_tables_shared_units': sum(c.table['A'][u] is c.table['B'][u] or c.table['A'][u] == c.table['B'][u] for u in c.table['A']),
                   'forms_total_A': sum(len(v) for v in c.table['A'].values()),
                   'text_tokens_lang_A': langs.count('A'), 'text_tokens_lang_B': langs.count('B')}
    if not full: return R
    # the script's own Monte Carlo, re-drawn here with its seed rule, to see that 20,000 draws agree with exact
    rng = random.Random(seed * 17 + 3); mc = {}
    for name, units, wts in (('L', letters, None), ('P', pairs, None), ('W', words_u, None), ('Wf', words_u, [freq[w] for w in words_u])):
        hit = 0; ln = 0; n = 20000
        for _ in range(n):
            u = rng.choices(units, wts)[0] if wts else rng.choice(units)
            f = rng.choice(c.table[rng.choice('AB')][u]); hit += f in T; ln += len(f)
        mc[name] = {'share_in_text': hit / n, 'len_ratio': ln / n / mt}
    R['mc_20000_script_rng'] = mc
    # --- sensitivities
    # (1) text without the null tokens
    Tn = set(w for w, z in zip(words, c.nullflag) if not z)
    R['exact_text_without_nulls'] = {k: v['share_in_text'] for k, v in exact(c, Tn, mt).items()}
    # (2) text length: first n tokens, and the skeleton doubled
    R['share_by_text_length'] = {}
    for n in (5000, 10000, 20000, len(words)):
        R['share_by_text_length'][n] = {k: v['share_in_text'] for k, v in exact(c, set(words[:n]), mt).items()}
    c2, w2, l2 = simulate(seed, par, double=True)
    R['share_by_text_length'][len(w2)] = {k: v['share_in_text'] for k, v in exact(c2, set(w2), mean(map(len, w2))).items()}
    # (3) label drawn in the page's own language: form from table X must occur in text written with table X
    TA = set(w for w, l in zip(words, langs) if l == 'A'); TB = set(w for w, l in zip(words, langs) if l == 'B')
    a = exact(c, TA, mt, 'A'); b = exact(c, TB, mt, 'B')
    R['same_language_match'] = {k: {'A': a[k]['share_in_text'], 'B': b[k]['share_in_text']} for k in a}
    R['by_table_any_text'] = {k: {'A': exact(c, T, mt, 'A')[k]['share_in_text'], 'B': exact(c, T, mt, 'B')[k]['share_in_text']} for k in a}
    # (4) Wf restricted: frequency in the stream actually enciphered up to the cursor is not available; use
    #     frequency of the unit among non-null text units instead = share of W forms weighted by use: skip, report
    #     how many of the list words were ever reached by the text
    used_words = sum(any(f in Tn for lg in 'AB' for f in c.table[lg][u]) for u in words_u if len(u) > 2)
    R['list_words_with_a_form_in_nonnull_text'] = used_words
    # (5) in-text / not-in-text lengths per class (for the mixture's shape)
    R['len_in_vs_out'] = {}
    for name, units in (('L', letters), ('P', pairs), ('W', words_u), ('W3', [w for w in words_u if len(w) > 2])):
        fi = [len(f) for u in units for lg in 'AB' for f in c.table[lg][u] if f in T]
        fo = [len(f) for u in units for lg in 'AB' for f in c.table[lg][u] if f not in T]
        R['len_in_vs_out'][name] = {'in': mean(fi) / mt if fi else None, 'out': mean(fo) / mt if fo else None}
    return R


# ------------------------------------------------------------------------------------------------ mixtures
def mixtures(cl, oa, ob, step=0.01, tol_a=0.10, tol_b=0.10):
    """all mixtures on a grid of the simplex over L, P, W, Wf meeting the registered bands:
    |oa - a_mix| <= tol_a and |ob - b_mix| <= tol_b * b_mix."""
    ks = ('L', 'P', 'W', 'Wf'); n = int(round(1 / step)); ok = []; best = None
    for i in range(n + 1):
        for j in range(n + 1 - i):
            for k in range(n + 1 - i - j):
                w = (i * step, j * step, k * step, (n - i - j - k) * step)
                a = sum(x * cl[q]['share_in_text'] for x, q in zip(w, ks)); b = sum(x * cl[q]['len_ratio'] for x, q in zip(w, ks))
                da = abs(oa - a); db = abs(ob - b) / b
                sc = max(da / tol_a, db / tol_b)
                if best is None or sc < best[0]: best = (sc, w, a, b)
                if da <= tol_a and db <= tol_b: ok.append((w, a, b))
    return {'grid_points': (n + 1) * (n + 2) * (n + 3) // 6, 'meeting_both': len(ok),
            'best': {'weights_L_P_W_Wf': [round(x, 2) for x in best[1]], 'share': best[2], 'len_ratio': best[3],
                     'share_miss_points': abs(oa - best[2]), 'len_miss_rel': abs(ob - best[3]) / best[3]},
            'examples': [{'weights_L_P_W_Wf': [round(x, 2) for x in w], 'share': a, 'len_ratio': b} for w, a, b in ok[::max(1, len(ok) // 6)][:6]],
            'short_share_range': [min(w[0] + w[1] for w, a, b in ok), max(w[0] + w[1] for w, a, b in ok)] if ok else None}


def two_way(cl, oa, ob, short, long_):
    """mixture of weight w on `short` (dict of class weights) and 1-w on `long_`; exact-share solution and the
    interval of w meeting both bands."""
    A = lambda d: sum(x * cl[k]['share_in_text'] for k, x in d.items()); B = lambda d: sum(x * cl[k]['len_ratio'] for k, x in d.items())
    as_, al, bs, bl = A(short), A(long_), B(short), B(long_)
    w = (oa - al) / (as_ - al); b = w * bs + (1 - w) * bl
    ok = [x / 1000 for x in range(1001) if abs(oa - (x / 1000 * as_ + (1 - x / 1000) * al)) <= 0.10
          and abs(ob - (x / 1000 * bs + (1 - x / 1000) * bl)) <= 0.10 * (x / 1000 * bs + (1 - x / 1000) * bl)]
    return {'w_short_exact_share': w, 'len_ratio_there': b, 'miss_rel_to_mixture': abs(ob - b) / b, 'miss_rel_to_observed': abs(ob - b) / ob,
            'w_interval_meeting_both_bands': [min(ok), max(ok)] if ok else None}


def main():
    par = json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']
    R = {}
    R['observed'], lab, P = observed()
    seeds = list(range(1, 6)); R['seeds'] = {s: run_seed(s, par) for s in seeds}
    ks = ('L', 'P', 'W', 'Wf')
    cl = {k: {m: mean(R['seeds'][s]['exact'][k][m] for s in seeds) for m in ('share_in_text', 'len_ratio', 'len_mean', 'len_sd')} for k in ks}
    R['variant_classes_exact_mean'] = {k: {m: mean(R['seeds'][s]['exact'][k][m] for s in seeds) for m in ('share_in_text', 'len_ratio')} for k in ('W3', 'W3f', 'W12', 'W12f')}
    R['generated_text'] = {m: mean(R['seeds'][s][m] for s in seeds) for m in ('text_tokens', 'text_types', 'len_text', 'len_text_sd', 'null_share')}
    for m in ('exact_text_without_nulls', 'same_language_match', 'by_table_any_text'):
        pass
    R['sens_mean'] = {'without_nulls': {k: mean(R['seeds'][s]['exact_text_without_nulls'][k] for s in seeds) for k in ('L', 'P', 'W', 'Wf', 'W3', 'W3f')},
                      'by_text_length': {n: {k: mean(R['seeds'][s]['share_by_text_length'][n][k] for s in seeds) for k in ('L', 'P', 'W', 'Wf', 'W3')} for n in R['seeds'][1]['share_by_text_length']},
                      'same_language': {k: {l: mean(R['seeds'][s]['same_language_match'][k][l] for s in seeds) for l in 'AB'} for k in ('L', 'P', 'W', 'Wf')},
                      'by_table_any_text': {k: {l: mean(R['seeds'][s]['by_table_any_text'][k][l] for s in seeds) for l in 'AB'} for k in ('L', 'P', 'W', 'Wf')}}
    for k in ks:
        cl[k]['share_sd_over_seeds'] = statistics.stdev(R['seeds'][s]['exact'][k]['share_in_text'] for s in seeds)
        cl[k]['len_ratio_sd_over_seeds'] = statistics.stdev(R['seeds'][s]['exact'][k]['len_ratio'] for s in seeds)
    R['classes_exact_mean_seeds_1_5'] = cl
    R['classes_mc_mean_seeds_1_5'] = {k: {m: mean(R['seeds'][s]['mc_20000_script_rng'][k][m] for s in seeds) for m in ('share_in_text', 'len_ratio')} for k in ks}
    ej = json.load(open(os.path.join(_HERE, 'results', 'e8.json')))
    R['e8_json_classes'] = {k: {m: ej['classes'][k][m] for m in ('share_in_text', 'len_ratio')} for k in ks}
    R['mc_identical_to_e8_json'] = all(abs(R['seeds'][s]['mc_20000_script_rng'][k][m] - ej['seeds'][str(s)][k][m]) < 1e-12
                                       for s in seeds for k in ks for m in ('share_in_text', 'len_ratio'))
    # readings under the two observed definitions
    R['readings'] = {}; R['mixtures'] = {}
    for name, key in (('script_PCR', 'script_PCR_text__e1_clean'), ('prereg_P', 'prereg_paragraph_text__e1_clean'),
                      ('prereg_P_one_word_loci', 'one_word_loci_only__P')):
        o = R['observed'][key]; oa, ob = o['share_tokens_in_text'], o['len_ratio']
        R['readings'][name] = {'observed': [oa, ob], 'classes': {k: {'share_diff_points': oa - cl[k]['share_in_text'], 'len_diff_rel': (ob - cl[k]['len_ratio']) / cl[k]['len_ratio'],
                               'share_ok': abs(oa - cl[k]['share_in_text']) <= 0.10, 'len_ok': abs(ob - cl[k]['len_ratio']) <= 0.10 * cl[k]['len_ratio']} for k in ks}}
        R['mixtures'][name] = {'simplex_grid_0.02': mixtures(cl, oa, ob, 0.02),
                               'LP_equal_vs_W': two_way(cl, oa, ob, {'L': .5, 'P': .5}, {'W': 1}),
                               'LP_by_unit_count_vs_W': two_way(cl, oa, ob, {'L': 24 / 84, 'P': 60 / 84}, {'W': 1}),
                               'L_vs_W': two_way(cl, oa, ob, {'L': 1}, {'W': 1}), 'P_vs_W': two_way(cl, oa, ob, {'P': 1}, {'W': 1}),
                               'LP_equal_vs_Wf': two_way(cl, oa, ob, {'L': .5, 'P': .5}, {'Wf': 1}),
                               'L_vs_Wf': two_way(cl, oa, ob, {'L': 1}, {'Wf': 1}),
                               'W_vs_Wf_only': two_way(cl, oa, ob, {'W': 1}, {'Wf': 1})}
    # shape check for a mixture that meets the means: sd of label length under 40% L / 60% W, seed 1..5 pooled
    w = 0.45; m = w * cl['L']['len_mean'] + (1 - w) * cl['W']['len_mean']
    v = w * (cl['L']['len_sd'] ** 2 + (cl['L']['len_mean'] - m) ** 2) + (1 - w) * (cl['W']['len_sd'] ** 2 + (cl['W']['len_mean'] - m) ** 2)
    R['mixture_shape_45L_55W'] = {'len_mean_chars': m, 'len_sd_chars': v ** 0.5, 'sd_over_mean': v ** 0.5 / m,
                                  'observed_label_sd_over_mean': R['observed']['label_len_sd'] / R['observed']['prereg_paragraph_text__own_clean']['len_label_tokens']}
    if '--extra-seeds' in sys.argv:
        ex = {s: run_seed(s, par, full=False) for s in range(6, 16)}
        R['extra_seeds_6_15'] = {k: {'share_mean': mean(ex[s]['exact'][k]['share_in_text'] for s in ex), 'share_min': min(ex[s]['exact'][k]['share_in_text'] for s in ex),
                                     'share_max': max(ex[s]['exact'][k]['share_in_text'] for s in ex),
                                     'len_mean': mean(ex[s]['exact'][k]['len_ratio'] for s in ex), 'len_min': min(ex[s]['exact'][k]['len_ratio'] for s in ex),
                                     'len_max': max(ex[s]['exact'][k]['len_ratio'] for s in ex)} for k in ks}
    print(json.dumps(R, indent=1))


if __name__ == '__main__':
    main()
