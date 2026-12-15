"""v_e10.py -- independent check of e10 (C7 re-tuned under a cap on table size).  Read-only on everything else.
usage: python v_e10.py repro|tables|c7|null|search <TAG> [n]      (appends JSON lines to the file in V_E10_OUT)
Does not import e10_tune.py or b7_tune.py: the objective is rebuilt here from b6_tune.reference().
"""
import sys, os, json, random, time, collections
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import b5_tune as t5, b6_tune as t6, b7_generators as g7, b6_generators as g6, b5_generators as g5
import a4_selfcitation as a4, b3_bakeoff as b3

OUT = os.environ.get('V_E10_OUT', os.path.join(_HERE, 'v_e10_out.jsonl'))
CAPS = {'K15': 150, 'K17': 1456, 'K19': 1885, 'K40': 3999}
RANGES = {'nomen': (0, 2000), 'p_single': (0, 1), 'homo': (1, 40), 'overlap': (0, 1), 'p_null': (0, 0.3),
          'p_pool': (0, 0.6), 'p_sticky': (0, 0.9), 'ab_rot': (0, 6), 'p_jump': (0, 1)}
ITEMS = list(t6.TARGET) + list(t5.FIT)
_REF = None


def ref():
    global _REF
    if _REF is None: _REF = t6.reference()
    return _REF


def emit(rec):
    with open(OUT, 'a', encoding='utf-8') as f: f.write(json.dumps(rec) + '\n')
    print(json.dumps({k: v for k, v in rec.items() if k not in ('values', 'dist')}), flush=True)


def make(seed, par):
    for attempt in range(5):
        try: return g7.make_C7(seed, **par)
        except (EOFError, OSError, Exception) as e:      # another process may be half-way through writing a cached table
            if attempt == 4: raise
            time.sleep(5)


def evaluate(par, seed=101):
    real_t, tol_t, real_f, tol_f = ref()
    pages = make(seed, dict(par)); V = dict(t6.target_items(pages), **t5.fit_items(pages))
    real = dict(real_t, **real_f); tol = dict(tol_t, **tol_f)
    d = {k: abs(V[k] - real[k]) / tol[k] for k in ITEMS}
    return {'fit': sum(v <= 1 for v in d.values()), 'distance': sum(min(v, 6) for v in d.values()),
            'missed': sorted(k for k, v in d.items() if v > 1), 'values': V, 'dist': d}


def size(par): return (73 + int(round(par['nomen']))) * max(1, int(round(par['homo'])))


def stored(tag): return json.load(open(os.path.join(_HERE, 'results', f'e10_{tag}.json')))


def repro():
    real_t, tol_t, real_f, tol_f = ref()
    emit({'kind': 'reference', 'real': dict(real_t, **real_f), 'tol': dict(tol_t, **tol_f)})
    for tag in CAPS:
        S = stored(tag)
        for seed in (101, 1, 2, 3, 4, 5):
            r = evaluate(S['params'], seed)
            if seed == 101:
                want_fit, want_miss = S['fit_matches'], S['missed']
                dv = max(abs(r['values'][k] - S['fit_values'][k]) for k in ITEMS)
            else:
                want_fit, want_miss = S['seeds'][str(seed)]['fit'], S['seeds'][str(seed)]['missed']; dv = None
            emit(dict(r, kind='repro', tag=tag, seed=seed, stored_fit=want_fit, same_fit=r['fit'] == want_fit,
                      same_missed=r['missed'] == want_miss, max_value_diff=dv,
                      stored_distance=S['fit_distance'] if seed == 101 else None))


def tables():
    P = {tag: stored(tag)['params'] for tag in CAPS}
    P['C7'] = json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']
    for tag, par in P.items():
        c = g7.SlotCipher7(101, **par); A, B = c.table['A'], c.table['B']
        letters = [u for u in A if len(u) == 1]; pairs = [u for u in A if len(u) == 2]; longer = [u for u in A if len(u) > 2]
        nomen_short = sorted(w for w in c.nomen if len(w) <= 2)
        base_only = set('abcdefghiklmnopqrstuvxyz') | set(c.bigrams)
        fa = [f for v in A.values() for f in v]; fb = [f for u, v in B.items() if v is not A[u] for f in v]
        words = b3.words_of(make(101, par))
        emit({'kind': 'table', 'tag': tag, 'nomen_param': par['nomen'], 'homo_param': par['homo'], 'overlap': par['overlap'],
              'formula_size': size(par), 'units': len(A), 'letters': len(letters), 'pairs': len(pairs), 'units_len_gt2': len(longer),
              'base_units_letters_plus_pairs': len(base_only), 'nomen_words': len(c.nomen), 'nomen_words_len_le2': len(nomen_short),
              'nomen_len_le2_already_base': len([w for w in nomen_short if w in base_only]),
              'slots_A': len(fa), 'slots_B_own': len(fb), 'slots_total': len(fa) + len(fb),
              'distinct_forms_A': len(set(fa)), 'distinct_forms_B_all': len({f for v in B.values() for f in v}),
              'distinct_forms_total': len(set(fa) | set(fb)), 'units_B_shared_with_A': sum(B[u] is A[u] for u in A),
              'word_types_in_text_seed101': len(set(words)), 'tokens': len(words)})


class Flagged(g7.SlotCipher7):
    """SlotCipher7 with the same random calls, recording whether each token was a null"""
    def token(self, unit, lang):
        rng = self.rng
        if rng.random() < self.p['p_null']:
            t = rng.choice(rng.choice(list(self.table[lang].values()))); self.flags.append(1); return t
        key = (lang, unit)
        if self.q['p_sticky'] > 0 and key in self.last_h and rng.random() < self.q['p_sticky']:
            self.flags.append(0); return self.last_h[key]
        t = rng.choice(self.table[lang][unit]); self.last_h[key] = t; self.flags.append(0)
        return t


def null():
    P = {'C7': json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']}
    P.update({tag: stored(tag)['params'] for tag in CAPS})
    skel, metas = g7._real()
    for tag, par in P.items():
        c = Flagged(101, **par); c.flags = []; pages = c.generate(skel, metas)
        words = b3.words_of(pages); assert len(words) == len(c.flags)
        assert words == b3.words_of(make(101, par))
        cnt = collections.Counter(words); nulls_of = collections.Counter(w for w, f in zip(words, c.flags) if f)
        hap = [w for w, n in cnt.items() if n == 1]
        emit({'kind': 'null_share', 'tag': tag, 'p_null': par['p_null'], 'tokens': len(words), 'null_tokens': sum(c.flags),
              'types': len(cnt), 'types_only_from_nulls': sum(1 for w in cnt if nulls_of[w] == cnt[w]),
              'hapax': len(hap), 'hapax_that_are_nulls': sum(1 for w in hap if nulls_of[w] == 1)})
        for pn in (0.0,):
            q = dict(par, p_null=pn); r = evaluate(q)
            emit({'kind': 'null_off', 'tag': tag, 'p_null': pn, 'fit': r['fit'], 'missed': r['missed'],
                  'c_ttr': r['values']['c_ttr'], 'c_hapax_types': r['values']['c_hapax_types'],
                  'c_hapax_tokens': r['values']['c_hapax_tokens'], 'c_heaps': r['values']['c_heaps']})
        if tag != 'C7':
            for pn in (0.3,):
                q = dict(par, p_null=pn); r = evaluate(q)
                emit({'kind': 'null_max', 'tag': tag, 'p_null': pn, 'fit': r['fit'], 'missed': r['missed'],
                      'c_ttr': r['values']['c_ttr'], 'c_hapax_types': r['values']['c_hapax_types'],
                      'c_hapax_tokens': r['values']['c_hapax_tokens']})


def c7():
    par = json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']
    for seed in (101, 1, 2, 3, 4, 5):
        emit(dict(evaluate(par, seed), kind='c7', seed=seed))


def search(tag, n=30):
    """extra settings under the cap: (a) the unconstrained C7 with homo cut down and nomen filling the cap,
    (b) the stored best with homo forced to 3-6, (c) small perturbations of the best seen so far (sigma 0.04 of range)"""
    cap = CAPS[tag]; rng = random.Random(900 + cap); S = stored(tag)
    c7p = json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']
    best = ((-S['fit_matches'], S['fit_distance']), S['params'])
    cands = []
    for h in (1, 2, 3, 4, 5, 6, 8, 12):
        room = cap // h - 73
        if room < 0: continue
        cands.append(('c7_cut', dict(c7p, homo=h, nomen=min(c7p['nomen'], room))))
        cands.append(('c7_cut_fill', dict(c7p, homo=h, nomen=min(2000, room))))
        if h >= 3: cands.append(('best_h', dict(S['params'], homo=h, nomen=min(2000, room))))
    seen = set(); done = 0
    def run(label, par):
        nonlocal best, done
        key = json.dumps(par, sort_keys=True)
        if key in seen or size(par) > cap: return
        seen.add(key); r = evaluate(par); done += 1; L = (-r['fit'], r['distance'])
        better = L < best[0]
        if better: best = (L, par)
        emit({'kind': 'search', 'tag': tag, 'label': label, 'fit': r['fit'], 'distance': r['distance'], 'size': size(par),
              'missed': r['missed'], 'params': par, 'beats_stored_count': r['fit'] > S['fit_matches'], 'new_best': better})
    for label, par in cands:
        if done >= n: break
        run(label, par)
    while done < n:
        for _ in range(500):
            par = {}
            for k, (a, b) in RANGES.items():
                v = min(max(best[1][k] + rng.gauss(0, 0.04 * (b - a)), a), b); par[k] = int(round(v)) if k == 'ab_rot' else v
            if rng.random() < 0.3:                          # sometimes move homo to a small whole number and refill nomen
                h = rng.choice([1, 2, 3, 4, 5, 6]); room = cap // h - 73
                if room >= 0: par['homo'] = h; par['nomen'] = min(2000, room) if rng.random() < 0.5 else min(par['nomen'], room)
            if size(par) <= cap: break
        else: break
        run('perturb', par)
    emit({'kind': 'search_done', 'tag': tag, 'evaluated': done, 'best_fit': -best[0][0], 'best_distance': best[0][1],
          'best_params': best[1], 'stored_fit': S['fit_matches']})
    if -best[0][0] > S['fit_matches'] or best[1] is not S['params']:
        for seed in range(1, 6):
            r = evaluate(best[1], seed); emit({'kind': 'search_best_seed', 'tag': tag, 'seed': seed, 'fit': r['fit'], 'missed': r['missed']})


def replay(tag):
    """the registered procedure as e10_tune.py coded it (same search seed, same order of random calls), re-run with
    this file's objective: does it land on the stored parameters, and how many settings were really evaluated?"""
    cap, sseed, h0 = {'K17': (1456, 7074, 6), 'K15': (150, 7075, 1), 'K19': (1885, 7076, 6), 'K40': (3999, 7077, 6)}[tag]
    rng = random.Random(sseed); S = stored(tag); INT = {'ab_rot'}; best = None; evaluated = 0; skipped = 0; hist = collections.Counter()
    def draw():
        while True:
            par = {k: (int(round(rng.uniform(a, b))) if k in INT else rng.uniform(a, b)) for k, (a, b) in RANGES.items()}
            if tag == 'K15': par['homo'] = rng.uniform(1, 2.49); par['nomen'] = rng.uniform(0, 80)
            else: par['homo'] = rng.uniform(1, 20)
            if size(par) <= cap: return par
    first = dict(json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']); first['homo'] = h0
    first['nomen'] = min(first['nomen'], cap // h0 - 73)
    trials = [first] + [draw() for _ in range(150)]
    for par in trials: hist[max(1, int(round(par['homo'])))] += 1
    for i, par in enumerate(trials):
        r = evaluate(par); evaluated += 1; L = (-r['fit'], r['distance'])
        if best is None or L < best[0]: best = (L, par, 'trial %d' % i)
    for i in range(75):
        for _ in range(200):
            par = {}
            for k, (a, b) in RANGES.items():
                v = min(max(best[1][k] + rng.gauss(0, 0.08 * (b - a)), a), b); par[k] = int(round(v)) if k in INT else v
            if size(par) <= cap: break
        else:
            skipped += 1; continue
        r = evaluate(par); evaluated += 1; L = (-r['fit'], r['distance'])
        if L < best[0]: best = (L, par, 'refine %d' % i)
    emit({'kind': 'replay', 'tag': tag, 'evaluated': evaluated, 'refinements_skipped': skipped, 'best_from': best[2],
          'best_fit': -best[0][0], 'best_distance': best[0][1], 'best_params': best[1], 'same_params_as_stored': best[1] == S['params'],
          'random_trials_by_rounded_homo': dict(sorted(hist.items())),
          'random_trials_nomen_quartiles': sorted(p['nomen'] for p in trials)[::max(1, len(trials) // 4)]})


def extra():
    """a fixed list of further settings, written after the first search: (K40) the forms-per-unit range 16 to 40 that
    e10_tune.py's draws excluded; (K40) both languages fully separate with different null rates, aimed at the hapax
    items; (K17) the two nearest misses of the stored best, f_irrev and d_adj_ld1, by way of p_single / p_pool / p_sticky"""
    c7p = json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']; L = []
    S40 = stored('K40')['params']; S17 = stored('K17')['params']
    for h in (16, 20, 28, 36, 40):
        room = 3999 // h - 73
        L.append(('K40', 'c7_high_homo', dict(c7p, homo=h, nomen=min(c7p['nomen'], room))))
        L.append(('K40', 'best_high_homo', dict(S40, homo=h, nomen=room)))
    for ov, pn, h, nm in ((0, 0.12, 3, 1260), (0, 0.15, 3, 1260), (0, 0.15, 2, 1926), (0, 0.10, 2, 1926), (0, 0.19, 3, 1260), (0, 0.24, 3, 1260)):
        L.append(('K40', 'sep_tables', dict(S40, overlap=ov, p_null=pn, homo=h, nomen=nm)))
    for ps, pp, pk in ((0.6, 0.17, 0.89), (0.9, 0.17, 0.89), (0.27, 0.45, 0.89), (0.27, 0.6, 0.5), (0.27, 0.17, 0.3), (0.6, 0.45, 0.5)):
        L.append(('K17', 'near_miss', dict(S17, homo=4, nomen=291, p_single=ps, p_pool=pp, p_sticky=pk)))
        L.append(('K17', 'near_miss_h1', dict(S17, p_single=ps, p_pool=pp, p_sticky=pk)))
    for tag, label, par in L:
        assert size(par) <= CAPS[tag], (tag, par)
        r = evaluate(par); S = stored(tag)
        emit({'kind': 'extra', 'tag': tag, 'label': label, 'fit': r['fit'], 'distance': r['distance'], 'size': size(par), 'missed': r['missed'],
              'params': par, 'beats_stored_count': r['fit'] > S['fit_matches'],
              'near': {k: round(r['dist'][k], 2) for k in ('c_hapax_tokens', 'c_hapax_types', 'f_irrev', 'd_adj_ld1', 'c_heaps', 'c_ttr')}})


def extra2():
    """follow-up to extra(): the two K40 settings that reached 16 at seed 101, on seeds 1 to 5; and K17 with the two
    language tables fully separate (overlap 0) and a high p_single, the one route that brought c_heaps inside"""
    S40 = stored('K40')['params']; S17 = stored('K17')['params']
    for label, par in (('K40_h2_n1926_ov0_pn.15', dict(S40, overlap=0, p_null=0.15, homo=2, nomen=1926)),
                       ('K40_h3_n1260_ov0_pn.19', dict(S40, overlap=0, p_null=0.19, homo=3, nomen=1260))):
        for seed in (1, 2, 3, 4, 5):
            r = evaluate(par, seed); emit({'kind': 'extra2_seed', 'tag': 'K40', 'label': label, 'seed': seed, 'fit': r['fit'], 'missed': r['missed']})
    for h, nm in ((4, 291), (3, 412), (2, 655), (1, 1383)):
        for ps, pk in ((0.9, 0.89), (0.9, 0.5), (0.75, 0.89)):
            par = dict(S17, homo=h, nomen=nm, overlap=0, p_single=ps, p_sticky=pk); assert size(par) <= 1456
            r = evaluate(par)
            emit({'kind': 'extra2', 'tag': 'K17', 'fit': r['fit'], 'distance': r['distance'], 'size': size(par), 'missed': r['missed'], 'params': par,
                  'beats_stored_count': r['fit'] > 13})


def extra3():
    """the K17 setting that reached 14 in extra2(), on seeds 1 to 5, and eight neighbours at seed 101"""
    S17 = stored('K17')['params']; base = dict(S17, homo=4, nomen=291, overlap=0, p_single=0.9, p_sticky=0.5)
    for seed in (101, 1, 2, 3, 4, 5):
        r = evaluate(base, seed); emit({'kind': 'extra3_seed', 'tag': 'K17', 'seed': seed, 'fit': r['fit'], 'missed': r['missed'], 'params': base})
    for ch in ({'p_sticky': 0.4}, {'p_sticky': 0.6}, {'p_single': 0.85}, {'p_single': 1.0}, {'overlap': 0.1}, {'homo': 5, 'nomen': 218},
               {'homo': 3, 'nomen': 412, 'p_sticky': 0.4}, {'p_null': 0.25}):
        par = dict(base, **ch); assert size(par) <= 1456
        r = evaluate(par); emit({'kind': 'extra3', 'tag': 'K17', 'change': ch, 'fit': r['fit'], 'distance': r['distance'], 'missed': r['missed']})


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'extra3': extra3(); sys.exit()
    if cmd == 'extra2': extra2(); sys.exit()
    if cmd == 'extra': extra(); sys.exit()
    if cmd == 'replay': replay(sys.argv[2]); sys.exit()
    if cmd == 'search': search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 30)
    else: {'repro': repro, 'tables': tables, 'c7': c7, 'null': null}[cmd]()
