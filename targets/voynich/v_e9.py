"""v_e9.py -- independent check of e9 (e9_PREREG.md).  Written without reusing e9_cost.py.

Prints a JSON report.  Period side: own parse of targets/*/profile.json.  C7 side: own measurements on the
generator object b7_generators.SlotCipher7 (the object under test), with token() re-implemented to log which
table entry each word came from; the logged run is checked to equal the unlogged run word for word.
"""
import collections, glob, json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGETS = os.path.dirname(HERE)
sys.path.insert(0, HERE)


# ------------------------------------------------------------------------------------------------ period side
def load_profiles():
    out = []; bad = []
    for f in sorted(glob.glob(os.path.join(TARGETS, '*', 'profile.json'))):
        name = os.path.basename(os.path.dirname(f))
        try:
            d = json.load(open(f, encoding='utf-8'))
        except Exception as e:
            bad.append((name, str(e))); continue
        s = d.get('system') or {}
        docs = d.get('documents') or []
        yrs = [x.get('year') for x in docs if isinstance(x.get('year'), int) and not isinstance(x.get('year'), bool)]
        nom = s.get('nomenclator')
        ne = nom.get('entries') if isinstance(nom, dict) else None
        dd = [(x.get('length') or {}).get('distinct') for x in docs if isinstance(x.get('length'), dict)]
        dd = [v for v in dd if isinstance(v, int)]
        ds = s.get('distinct_symbols')
        out.append({'t': name, 'year': min(yrs) if yrs else None, 'ymax': max(yrs) if yrs else None,
                    'ds': ds if isinstance(ds, int) and not isinstance(ds, bool) else None, 'ds_raw': ds,
                    'ne': ne if isinstance(ne, int) else None, 'docdist': max(dd) if dd else None,
                    'types': s.get('types') or [], 'summary': s.get('summary', ''),
                    'text': ' '.join(str(s.get(k, '')) for k in ('summary', 'notes', 'sibling_key'))})
    return out, bad


def stats(v):
    """v: list of (value, name, year)"""
    v = sorted(v)
    if not v: return {'n': 0}
    x = [a for a, _, _ in v]
    return {'n': len(x), 'median': statistics.median(x), 'p95': x[int(0.95 * (len(x) - 1))], 'max': x[-1],
            'top5': [list(r) for r in v[-5:][::-1]]}


RANGE = re.compile(r'(?:numbered|numbers|groups|codes?|nomenclator)\s+(?:\w+\s)?\d{1,3}\s*(?:-|–|to)\s*(\d{1,2},\d{3}|\d{3,5})', re.I)


def period():
    P, bad = load_profiles()
    R = {'profiles': len(P), 'unparsable': bad, 'with_numeric_year': sum(p['year'] is not None for p in P),
         'no_numeric_year': sum(p['year'] is None for p in P)}
    for ymax in (1500, 1700):
        B = [p for p in P if p['year'] is not None and p['year'] <= ymax]
        r = {'profiles_in_band': len(B)}
        r['distinct_symbols'] = stats([(p['ds'], p['t'], p['year']) for p in B if p['ds'] is not None])
        r['nomenclator_entries'] = stats([(p['ne'], p['t'], p['year']) for p in B if p['ne'] is not None])
        drop = [p for p in B if p['ds'] is None]
        r['dropped_ds_not_number'] = len(drop)
        r['dropped_with_doc_distinct'] = sorted(((p['docdist'], p['t'], p['year']) for p in drop if p['docdist']), reverse=True)[:8]
        r['dropped_with_entries'] = sorted(((p['ne'], p['t'], p['year']) for p in drop if p['ne']), reverse=True)[:8]
        r['dropped_code_type'] = [p['t'] for p in drop if 'code' in p['types']]
        # alternatives
        r['alt_ds_or_docdist'] = stats([(max(v for v in (p['ds'], p['docdist']) if v is not None), p['t'], p['year'])
                                        for p in B if p['ds'] is not None or p['docdist'] is not None])
        r['alt_best_recorded'] = stats([(max(v for v in (p['ds'], p['docdist'], p['ne']) if v is not None), p['t'], p['year'])
                                        for p in B if any(v is not None for v in (p['ds'], p['docdist'], p['ne']))])
        r['ds_zero'] = [p['t'] for p in B if p['ds'] == 0]
        r['not_cipher_or_unknown_with_ds'] = [p['t'] for p in B if p['ds'] is not None and
                                              set(p['types']) & {'not a cipher', 'unknown', 'undetermined'}]
        clean = [(p['ds'], p['t'], p['year']) for p in B if p['ds'] and not set(p['types']) & {'not a cipher'}]
        r['distinct_symbols_clean'] = stats(clean)
        both = [(p['ds'], p['ne'], p['t']) for p in B if p['ds'] and p['ne']]
        r['both_ds_and_entries'] = {'n': len(both), 'entries_gt_ds': sum(b > a for a, b, _ in both),
                                    'cases_entries_gt_ds': sorted(((b, a, t) for a, b, t in both if b > a), reverse=True)[:8]}
        rng = []
        for p in B:
            tops = [int(m.group(1).replace(',', '')) for m in RANGE.finditer(p['text'])]
            tops = [t for t in tops if t >= 300 and not 1100 <= t <= 1100 + 0] if tops else []
            if tops and max(tops) > 1.15 * (p['ds'] or 0): rng.append((max(tops), p['ds'], p['t'], p['year']))
        r['stated_number_range_above_ds'] = sorted(rng, key=lambda x: -x[0])[:12]
        r['year_span_crosses_band'] = [(p['t'], p['year'], p['ymax']) for p in B if p['ymax'] > ymax]
        R['le%d' % ymax] = r
    # undated profiles that could matter
    R['undated_large'] = sorted(((p['ds'], p['t']) for p in P if p['year'] is None and p['ds'] and p['ds'] >= 100), reverse=True)
    # the Puebla code: highest number in the key excerpt kept in the repository
    px = os.path.join(TARGETS, 'puebla1495', 'key_excerpt.tsv'); nums = []
    if os.path.exists(px):
        for l in open(px, encoding='utf-8'):
            c = l.split('\t')
            if c and c[0].isdigit(): nums.append((int(c[0]), c[2]))
    R['puebla_key_excerpt_highest'] = max(nums) if nums else None
    return R


# ---------------------------------------------------------------------------------------------------- C7 side
def c7(seed, par):
    import b7_generators as g7
    skel, metas = g7._real()
    c = g7.SlotCipher7(seed, **par)
    A, B = c.table['A'], c.table['B']
    units = list(A)
    R = {'seed': seed, 'units': len(units), 'units_1letter': sum(len(u) == 1 for u in units),
         'units_2letter': sum(len(u) == 2 for u in units), 'units_word': sum(len(u) > 2 for u in units),
         'nomen_words': len(c.nomen), 'nomen_words_len_le2': sum(len(w) <= 2 for w in c.nomen),
         'forms_per_unit': sorted(set(len(v) for v in A.values()))}
    R['T_entries_A'] = sum(len(v) for v in A.values())
    fa = collections.Counter(f for v in A.values() for f in v)
    R['distinct_forms_A'] = len(fa)
    owner = collections.defaultdict(set)
    for u, v in A.items():
        for f in v: owner[f].add(u)
    R['A_forms_shared_by_2plus_units'] = sum(len(s) > 1 for s in owner.values())
    R['A_entries_on_ambiguous_forms'] = sum(fa[f] for f, s in owner.items() if len(s) > 1)
    R['A_distinct_forms_short_units'] = len({f for u, v in A.items() if len(u) <= 2 for f in v})
    R['A_entries_short_units'] = sum(len(v) for u, v in A.items() if len(u) <= 2)
    R['B_units_sharing_A_row'] = sum(B[u] is A[u] or B[u] == A[u] for u in units)
    R['entries_A_plus_ownB'] = R['T_entries_A'] + sum(len(B[u]) for u in units if B[u] != A[u])
    fb = {f for v in B.values() for f in v}
    R['distinct_forms_B'] = len(fb); R['T2_distinct_A_or_B'] = len(set(fa) | fb)
    ownerB = collections.defaultdict(set)
    for u, v in B.items():
        for f in v: ownerB[f].add(u)
    R['B_forms_shared_by_2plus_units'] = sum(len(s) > 1 for s in ownerB.values())

    # plain run
    plain = [w for p in c.generate(skel, metas) for ln in p['lines'] for w in ln['words']]

    # logged run: same class, token() restated with a log (same rng calls in the same order)
    log = []
    class L(g7.SlotCipher7):
        def token(self, unit, lang):
            rng = self.rng
            if rng.random() < self.p['p_null']:
                row = rng.choice(list(self.table[lang].values())); t = rng.choice(row)
                log.append((lang, None, t)); return t
            key = (lang, unit)
            if self.q['p_sticky'] > 0 and key in self.last_h and rng.random() < self.q['p_sticky']:
                log.append((lang, unit, self.last_h[key])); return self.last_h[key]
            t = rng.choice(self.table[lang][unit]); self.last_h[key] = t
            log.append((lang, unit, t)); return t
    c2 = L(seed, **par)
    logged = [w for p in c2.generate(skel, metas) for ln in p['lines'] for w in ln['words']]
    R['logged_run_equals_plain_run'] = logged == plain
    R['tokens'] = len(plain); R['types'] = len(set(plain))
    R['U_types_in_table'] = len(set(plain) & (set(fa) | fb))
    real = [(l, u, t) for l, u, t in log if u is not None]; nul = [(l, t) for l, u, t in log if u is None]
    R['null_tokens'] = len(nul); R['null_share'] = len(nul) / len(log)
    ent = set(real)
    R['entries_used_by_real_units'] = len(ent)
    R['entries_used_A'] = len({e for e in ent if e[0] == 'A'}); R['entries_used_B'] = len({e for e in ent if e[0] == 'B'})
    R['forms_used_by_real_units'] = len({t for _, _, t in ent})
    R['forms_seen_only_as_null'] = len({t for _, t in nul} - {t for _, _, t in ent})
    R['units_used_A'] = len({u for l, u, _ in ent if l == 'A'}); R['units_used_B'] = len({u for l, u, _ in ent if l == 'B'})
    R['units_never_used'] = sorted(set(units) - {u for _, u, _ in ent})
    R['tokens_A'] = sum(l == 'A' for l, _, _ in log); R['tokens_B'] = sum(l == 'B' for l, _, _ in log)
    # is every entry reachable?  null draws pick any row of the page's table, so yes in principle; by a real unit
    # only if the unit occurs in the plaintext streams.
    occurs = set()
    for st in c.streams.values():
        for w in st:
            if w in c.nomen: occurs.add(w)
            else:
                occurs.update(w); occurs.update(a + b for a, b in zip(w, w[1:]))
    R['units_absent_from_plaintext'] = sorted(set(units) - occurs)
    # token share carried by each kind of unit, and what a letters-and-pairs table would be
    kind = collections.Counter(('word' if len(u) > 2 else 'pair' if len(u) == 2 else 'letter') for _, u, _ in real)
    R['real_tokens_by_unit_kind'] = dict(kind)
    short = [u for u in units if len(u) <= 2]
    R['letters_pairs_units'] = len(short); R['letters_pairs_entries'] = sum(len(A[u]) for u in short)
    R['entries_used_letters_pairs'] = len({e for e in ent if len(e[1]) <= 2})
    R['entries_used_words'] = len({e for e in ent if len(e[1]) > 2})
    return R


def reading(T, m15, m17):
    return ('within period practice' if T <= 2 * m15 else 'large, but within later practice' if T <= m17
            else 'outside recorded practice' if T >= 10 * m15 else 'between')


def main():
    R = {'period': period()}
    par = json.load(open(os.path.join(HERE, 'b7_params_C.json')))['params']
    S = [c7(s, par) for s in range(1, 6)]
    R['c7_seeds'] = S
    num = [k for k, v in S[0].items() if isinstance(v, (int, float)) and not isinstance(v, bool) and k != 'seed']
    R['c7_mean'] = {k: statistics.mean(x[k] for x in S) for k in num}
    M = R['c7_mean']; p15 = R['period']['le1500']; p17 = R['period']['le1700']
    m15 = p15['distinct_symbols']['max']; m17 = p17['distinct_symbols']['max']
    Ts = {'T (A entries)': M['T_entries_A'], 'distinct forms A': M['distinct_forms_A'], 'T2': M['T2_distinct_A_or_B'],
          'U forms used': M['U_types_in_table'], 'entries used A': M['entries_used_A'],
          'letters+pairs entries': M['letters_pairs_entries'], 'one form per unit': M['units']}
    P = {'registered (ds max)': (m15, m17),
         'ds or doc distinct': (p15['alt_ds_or_docdist']['max'], p17['alt_ds_or_docdist']['max']),
         'with esp318 key 683+21+alphabet>=704': (704, max(m17, 704)),
         'with Puebla code >=1885 (key excerpt)': (1885, max(m17, 1885)),
         'with Puebla code 2400 (literature, not checked here)': (2400, 2400),
         'Puebla 2400 pre-1500, falkenberg range 3999 to 1700': (2400, 3999)}
    R['reading_grid'] = {pn: {tn: [round(T / a, 1), round(T / b, 2), reading(T, a, b)] for tn, T in Ts.items()} for pn, (a, b) in P.items()}
    print(json.dumps(R, indent=1, ensure_ascii=False, default=str))


if __name__ == '__main__':
    main()
