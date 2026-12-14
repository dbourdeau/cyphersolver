"""v_e5.py -- independent check of e5 (e5_PREREG.md, e5_label_capacity.py, results/e5.json).  13 Dec 2026.
Re-implemented from the pre-registration; imports nothing from the e-series.
usage: PYTHONUTF8=1 python v_e5.py      (writes results/v_e5.json)
"""
import os, re, csv, json, collections, statistics
_HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(_HERE, 'data', 'external', 'herbal_comparator')
csv.field_size_limit(10 ** 9)
LETTERS = set('abcdefghijklmnopqrstuvwxyz')
REF_TOKENS, REF_TYPES = 34774, 6986            # the text the author's flagged variant refers to


def fold(w): return w.replace('v', 'u').replace('j', 'i')


def read(name):
    out = []
    with open(os.path.join(D, name), encoding='utf-8', newline='') as f:
        rd = csv.reader(f, delimiter='\t'); head = next(rd)
        assert head == ['chapter_no', 'heading', 'text'], head
        for no, heading, text in rd:
            out.append((no, [fold(w) for w in heading.split()], [fold(w) for w in text.split()]))
    return out


def min_units(w, pairs):
    """fewest letters-or-listed-pairs that spell w (dynamic programme, not greedy)"""
    best = [0] + [10 ** 9] * len(w)
    for i in range(1, len(w) + 1):
        best[i] = best[i - 1] + 1
        if i >= 2 and w[i - 2:i] in pairs: best[i] = min(best[i], best[i - 2] + 1)
    return best[-1]


def inventory(words):
    pc = collections.Counter()
    for w in words:
        for i in range(len(w) - 1): pc[w[i:i + 2]] += 1
    pairs = {p for p, _ in pc.most_common(60)}
    wc = collections.Counter(words)
    ranked = [w for w, _ in wc.most_common()]       # ties in order of first occurrence, as the author's Counter gives
    return pairs, wc, ranked


def analyse(rows, N_list, text_words=None, label=''):
    text = text_words if text_words is not None else [w for _, _, t in rows for w in t]
    pairs, wc, ranked = inventory(text)
    names = [[w for w in h if w != 'herba'] for _, h, _ in rows]
    name_words = [w for nm in names for w in nm]
    R = {'chapters': len(rows), 'name_words': len(name_words), 'tokens': len(text), 'types': len(wc),
         'name_words_absent_from_text': sum(1 for w in name_words if w not in wc),
         'name_words_single_letter_or_pair': sum(1 for w in name_words if len(w) == 1 or (len(w) == 2 and w in pairs)),
         'chapters_multiword_name': sum(1 for nm in names if len(nm) > 1), 'chapters_empty_name': sum(1 for nm in names if not nm)}
    for N in N_list:
        nomen = set(ranked[:N])
        cut = wc[ranked[N - 1]] if N <= len(ranked) else 0
        need = [1 if w in nomen else min_units(w, pairs) for w in name_words]
        sure = sum(1 for w in name_words if wc[w] > cut)                 # in whatever way ties at the cut are broken
        tied = sum(1 for w in name_words if wc[w] == cut and cut > 0)
        n_tied_types = sum(1 for v in wc.values() if v == cut); slots = N - sum(1 for v in wc.values() if v > cut)
        per_ch = [sum(1 if w in nomen else min_units(w, pairs) for w in nm) for nm in names if nm]
        first = [nm[0] for nm in names if nm]
        R[f'N{N}'] = {'one_unit': sum(x == 1 for x in need), 'share': sum(x == 1 for x in need) / len(need),
                      'in_nomenclator': sum(w in nomen for w in name_words),
                      'cut_frequency': cut, 'types_at_cut_frequency': n_tied_types, 'nomenclator_places_left_for_them': slots,
                      'name_words_above_cut': sure, 'name_words_at_cut': tied,
                      'one_unit_min': sure, 'one_unit_max': sure + min(tied, slots),
                      'one_unit_expected_random_ties': sure + (tied * slots / n_tied_types if n_tied_types else 0),
                      'words_needed_median': statistics.median(need), 'words_needed_min': min(need), 'words_needed_max': max(need),
                      'whole_name_one_word': sum(x == 1 for x in per_ch), 'whole_names': len(per_ch),
                      'whole_name_words_median': statistics.median(per_ch), 'whole_name_words_min': min(per_ch), 'whole_name_words_max': max(per_ch),
                      'first_word_one_unit': sum(1 for w in first if w in nomen), 'first_words': len(first),
                      'one_unit_words': sorted(collections.Counter(w for w in name_words if w in nomen).items()) if N <= 300 else None}
    return R


def voynich():
    """label loci of ZL3b-n.txt: locus type L*, words counted after removing comments and taking the first reading of
    alternatives; a word counts only if purely alphabetic (as e1 does)."""
    n_loci = 0; counts = []; empty = 0; with_uncertain = 0
    for raw in open(os.path.join(_HERE, 'data', 'ZL3b-n.txt'), encoding='utf-8', errors='replace'):
        m = re.match(r'<([^.>]+)\.(\d+),(.)(L\w*)>\s*(.*)$', raw.rstrip('\n'))
        if not m: continue
        n_loci += 1
        t = m.group(5)
        t = re.sub(r'<![^>]*>', '', t)                # inline comments
        t = t.replace('<->', '.')                     # a drawing interrupts the label: still a word break
        t = re.sub(r'<[^>]*>', '', t)
        t = re.sub(r'\[([^\]:]*):[^\]]*\]', r'\1', t)  # alternatives: first reading
        t = t.replace('{', '').replace('}', '')
        toks = [w for w in re.split(r'[.,]', t) if w]
        strict = [w for w in toks if re.fullmatch(r'[A-Za-z]+', w)]
        if len(strict) != len(toks): with_uncertain += 1
        if not strict: empty += 1; continue
        counts.append((len(strict), len(toks)))
    n = [a for a, _ in counts]; loose = [b for _, b in counts]
    return {'label_loci_in_file': n_loci, 'loci_with_no_clean_word': empty, 'loci': len(n),
            'one_word': sum(x == 1 for x in n), 'at_most_two': sum(x <= 2 for x in n),
            'share_one': sum(x == 1 for x in n) / len(n), 'share_le2': sum(x <= 2 for x in n) / len(n),
            'loci_where_a_word_was_dropped_as_unclear': with_uncertain,
            'counting_unclear_words_too': {'loci': len(loose), 'one_word': sum(x == 1 for x in loose), 'at_most_two': sum(x <= 2 for x in loose)},
            'distribution': dict(sorted(collections.Counter(n).items()))}


def main():
    E5 = json.load(open(os.path.join(_HERE, 'results', 'e5.json')))
    R = {}
    for key, fn in (('macer', 'macer.chapters.tsv'), ('pseudo_apuleius', 'pseudo_apuleius.chapters.tsv')):
        rows = read(fn)
        types = len({w for _, _, t in rows for w in t})
        Nlo = round(227 / REF_TYPES * types); Nhi = round(2000 / REF_TYPES * types)
        base = analyse(rows, [227, 2000, Nlo, Nhi])
        base['rescaled'] = {'share_low': 227 / REF_TYPES, 'share_high': 2000 / REF_TYPES, 'N_low': Nlo, 'N_high': Nhi}
        # same token coverage instead of same share of types is not computable without the reference text; not run
        # does the text column contain its own heading as a first line?
        base['chapters_text_starts_with_heading'] = sum(1 for _, h, t in rows if t[:len(h)] == h)
        base['chapters_name_word_in_own_text'] = sum(1 for _, h, t in rows if any(w in set(t) for w in h if w != 'herba'))
        # variants
        text_plus_head = [w for _, h, t in rows for w in h + t]
        base['variant_headings_added_to_text'] = {k: v for k, v in analyse(rows, [227, 2000], text_plus_head).items() if k.startswith('N')}
        # the formula "herba <name>" inside recipes: how much of each name word's frequency is that formula
        wc = collections.Counter(w for _, _, t in rows for w in t)
        after_herba = collections.Counter()
        for _, _, t in rows:
            for a, b in zip(t, t[1:]):
                if a in ('herba', 'herbae', 'herbam') : after_herba[b] += 1
        nw = [w for _, h, _ in rows for w in h if w != 'herba']
        base['name_word_text_frequency'] = {'median': statistics.median(wc[w] for w in nw), 'max': max(wc[w] for w in nw),
                                            'zero': sum(1 for w in nw if wc[w] == 0), 'once': sum(1 for w in nw if wc[w] == 1),
                                            'share_of_occurrences_right_after_herba': (sum(min(after_herba[w], wc[w]) for w in set(nw)) / max(1, sum(wc[w] for w in set(nw))))}
        # headings: multiword and suspicious forms
        qual = collections.Counter(w for _, h, _ in rows for w in [x for x in h if x != 'herba'][1:])
        base['second_and_later_name_words'] = sorted(qual.items())
        base['headings_with_non_letters'] = [' '.join(h) for _, h, _ in rows if any(set(w) - LETTERS for w in h)]
        base['heading_first_words_absent_from_whole_text'] = [h for h in ([x for x in hh if x != 'herba'][0] for _, hh, _ in rows) if wc[h] == 0]
        cmp = {}
        for N in (227, 2000):
            a = E5[key][f'N{N}']; b = base[f'N{N}']
            cmp[f'N{N}'] = {k: (a[k], b[k]) for k in ('one_unit', 'in_nomenclator', 'words_needed_median', 'words_needed_min', 'words_needed_max')}
        cmp['counts'] = {k: (E5[key][k], base[k]) for k in ('chapters', 'name_words', 'tokens', 'types')}
        pc = E5[key]['per_chapter_name_words_needed_N227']; b = base['N227']
        cmp['per_chapter_N227'] = {'median': (pc['median'], b['whole_name_words_median']), 'min': (pc['min'], b['whole_name_words_min']),
                                   'max': (pc['max'], b['whole_name_words_max']), 'one_word': (pc['one_word'], b['whole_name_one_word'])}
        base['against_e5_json'] = cmp
        R[key] = base
    R['voynich_labels'] = voynich()
    R['voynich_labels']['against_e5_json'] = {k: (E5['voynich_labels'][k], R['voynich_labels'][k]) for k in ('loci', 'one_word', 'at_most_two')}
    json.dump(R, open(os.path.join(_HERE, 'results', 'v_e5.json'), 'w', encoding='utf-8'), indent=1)
    print(json.dumps(R, indent=1))


if __name__ == '__main__':
    main()
