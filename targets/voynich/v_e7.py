"""v_e7.py -- independent check of e7 (e7_PREREG.md, e7_wordcode.py, results/e7.json, results/e7_posthoc.json).

Own loader, own homophone allocation, own next-word predictability, own lag-1 MI excess, own battery items.
Imports nothing from the project.   usage: PYTHONUTF8=1 python v_e7.py   (writes results/v_e7.json);  then  python v_e7.py --supp  (adds the robustness scans)
"""
import re, os, sys, glob, json, math, random, collections
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CORP = os.path.join(HERE, 'data', 'corpora')
N = 34774; B = 7685; VCAP = 300
FIVE = ['bible_lat', 'corpus_it', 'corp_en_2701', 'corp_fr_62215', 'corp_de_50285']


# ------------------------------------------------------------------ manuscript
def load_ms():
    pages = collections.OrderedDict()
    with open(os.path.join(HERE, 'data', 'ZL3b-n.words.tsv'), encoding='utf-8') as f:
        head = f.readline().rstrip('\n').split('\t')
        for l in f:
            c = l.rstrip('\n').split('\t')
            if c[2] != 'P': continue
            ws = [w for w in c[9].split() if re.fullmatch('[a-z]+', w)]
            if ws: pages.setdefault(c[0], []).append(ws)
    return [[w for ln in p for w in ln] for p in pages.values()], head


def pour(words, sizes):
    out = []; i = 0
    for n in sizes:
        out.append(words[i:i + n]); i += n
    return out


# ------------------------------------------------------------------ measures (own)
def tok_acc(pages):
    """Bigram predictor trained on pages of one parity, tested on the other, both ways, averaged.
    Returns (accuracy with b3's tie rule = first seen, accuracy with ties split evenly)."""
    res = []; res_t = []
    for fold in (0, 1):
        succ = {}; uni = {}
        for i, p in enumerate(pages):
            if i % 2 != fold: continue
            for w in p: uni[w] = uni.get(w, 0) + 1
            for a, b in zip(p, p[1:]):
                d = succ.setdefault(a, {}); d[b] = d.get(b, 0) + 1
        # dicts keep insertion order, max() returns the first maximal key: same rule as Counter.most_common(1)
        best = {a: max(d, key=d.get) for a, d in succ.items()}
        ties = {a: {b for b, v in d.items() if v == d[best[a]]} for a, d in succ.items()}
        default = max(uni, key=uni.get)
        hit = tot = 0; hit_t = 0.0
        for i, p in enumerate(pages):
            if i % 2 == fold: continue
            for a, b in zip(p, p[1:]):
                tot += 1
                if a in best:
                    hit += best[a] == b
                    if b in ties[a]: hit_t += 1 / len(ties[a])
                else:
                    hit += default == b; hit_t += default == b
        res.append(hit / tot); res_t.append(hit_t / tot)
    return sum(res) / 2, sum(res_t) / 2


def plug_mi(x, y, k):
    j = np.bincount(x * k + y, minlength=k * k).reshape(k, k) / len(x)
    px = j.sum(1); py = j.sum(0); nz = j > 0
    return float((j[nz] * np.log2(j[nz] / np.outer(px, py)[nz])).sum())


def lag1(tokens, cap=VCAP, nshuf=40, seed=7, detail=False):
    """plug-in MI between adjacent words (top `cap` types + one class for all the rest) minus the mean over shuffles"""
    c = collections.Counter(tokens); voc = {w: i for i, (w, _) in enumerate(c.most_common(cap))}
    k = len(voc) + 1; x = np.array([voc.get(w, k - 1) for w in tokens])
    real = plug_mi(x[:-1], x[1:], k)
    rng = np.random.default_rng(seed); nul = []
    for _ in range(nshuf):
        s = rng.permutation(x); nul.append(plug_mi(s[:-1], s[1:], k))
    ex = real - float(np.mean(nul))
    if detail: return {'excess': ex, 'real': real, 'shuffle_mean': float(np.mean(nul)), 'shuffle_sd': float(np.std(nul)),
                       'oov_share': float((x == k - 1).mean())}
    return ex


def zipf(words, maxrank=1000):
    f = sorted(collections.Counter(words).values(), reverse=True)[:maxrank]
    xs = np.log10(np.arange(1, len(f) + 1)); ys = np.log10(np.array(f, float))
    return float(np.polyfit(xs, ys, 1)[0])


def items(words, sizes):
    pages = pour(words, sizes); c = collections.Counter(words)
    occ = collections.Counter()
    for p in pages: occ.update(set(p))
    ta, ta_t = tok_acc(pages)
    return {'types': len(c), 'i_tok_acc': ta, 'tok_acc_ties_split': ta_t, 'lag1': lag1(words),
            'c_hapax_types': sum(1 for v in c.values() if v == 1) / len(c), 'c_zipf': zipf(words),
            'd_adj_exact': sum(a == b for a, b in zip(words, words[1:])) / (len(words) - 1),
            'j_one_page': sum(1 for v in occ.values() if v == 1) / len(occ)}


# ------------------------------------------------------------------ the code
def allocate(counts, F):
    """F spare forms to words in proportion to frequency, largest remainder; every word keeps one form."""
    tot = sum(counts.values()); forms = {}; rem = []
    for w, n in counts.items():
        q = F * n / tot; forms[w] = 1 + math.floor(q); rem.append((q - math.floor(q), w))
    left = F - sum(v - 1 for v in forms.values())
    rem.sort(key=lambda t: -t[0])                 # stable: ties keep first-seen order
    for _, w in rem[:left]: forms[w] += 1
    assert sum(forms.values()) == len(counts) + F
    return forms


def encode(ws, phi, seed):
    c = collections.Counter(ws); F = int(phi * (B - len(c)))
    if F <= 0: return list(ws)
    forms = allocate(c, F); rng = random.Random(seed)
    return [(w, rng.randrange(forms[w])) for w in ws]     # a form is the pair (word, k): no string suffix to interact with anything


def read_words(name):
    return re.findall(r'[^\W\d_]+', open(os.path.join(CORP, name + '.txt'), encoding='utf-8', errors='replace').read().lower())


def strip_gutenberg(name):
    t = open(os.path.join(CORP, name + '.txt'), encoding='utf-8', errors='replace').read()
    a = re.search(r'\*\*\* ?START OF[^\n]*\n', t); b = re.search(r'\*\*\* ?END OF', t)
    t = t[a.end() if a else 0: b.start() if b else len(t)]
    return re.findall(r'[^\W\d_]+', t.lower())


def main():
    ms_pages, head = load_ms(); sizes = [len(p) for p in ms_pages]; ms = [w for p in ms_pages for w in p]
    assert len(ms) == N, len(ms)
    b7 = json.load(open(os.path.join(HERE, 'results', 'b7.json')))
    REAL = dict(b7['full']['voynich_ZL']); TOL = dict(b7['tol_full'])
    REAL['lag1'] = b7['h6']['voynich_ZL']['h6_lag1']; TOL['lag1'] = 0.25 * REAL['lag1']
    KEYS = ['i_tok_acc', 'lag1', 'c_hapax_types', 'c_zipf', 'd_adj_exact', 'j_one_page']
    inside = lambda k, v: abs(v - REAL[k]) <= TOL[k]
    R = {'real': {k: REAL[k] for k in KEYS}, 'tol': {k: TOL[k] for k in KEYS}}
    R['manuscript_own'] = dict(items(ms, sizes), lag1_detail=lag1(ms, detail=True))
    print('manuscript (own):', json.dumps(R['manuscript_own']), flush=True)

    # ---- (1) all texts, plain and full homophones
    R['all_texts'] = {}
    fs = sorted(glob.glob(os.path.join(CORP, 'corp_*.txt')) + glob.glob(os.path.join(CORP, 'bible_*.txt'))) + [os.path.join(CORP, 'corpus_it.txt')]
    theirs = json.load(open(os.path.join(HERE, 'results', 'e7.json')))['texts']
    cache = {}
    for f in fs:
        name = os.path.basename(f)[:-4]; w = read_words(name)
        if len(w) < N * 1.3: continue
        cache[name] = w; s = int(len(w) * 0.2); ws = w[s:s + N]
        pl = tok_acc(pour(ws, sizes)); h = encode(ws, 1.0, 1); hp = tok_acc(pour(h, sizes))
        r = {'types': len(set(ws)), 'plain_tok': pl[0], 'plain_tok_ties_split': pl[1], 'plain_lag1': lag1(ws),
             'full_types': len(set(h)), 'full_tok': hp[0], 'full_tok_ties_split': hp[1], 'full_lag1': lag1(h)}
        t = theirs.get(name)
        if t: r['theirs'] = {'types': t['types'], 'plain_tok': t['plain']['tok_acc'], 'plain_lag1': t['plain']['lag1'],
                             'full_types': t['homophones']['types'], 'full_tok': t['homophones']['tok_acc'], 'full_lag1': t['homophones']['lag1']}
        R['all_texts'][name] = r
        print(name, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items() if k != 'theirs'},
              'THEIRS', {k: round(v, 4) for k, v in r.get('theirs', {}).items()}, flush=True)

    # ---- (1b) post hoc rows
    ph = json.load(open(os.path.join(HERE, 'results', 'e7_posthoc.json')))['rows']; R['posthoc_check'] = {}
    for name, rows in ph.items():
        w = cache[name]; s = int(len(w) * 0.2); ws = w[s:s + N]; out = []
        for phi, ty, ta, l1 in rows:
            h = encode(ws, phi, 1); out.append({'phi': phi, 'types': len(set(h)), 'tok': round(tok_acc(pour(h, sizes))[0], 4), 'lag1': round(lag1(h), 3),
                                                'theirs': [ty, ta, l1]})
        R['posthoc_check'][name] = out; print('posthoc', name, out, flush=True)

    # ---- (3) phi scan, five texts, 5 seeds; joint window
    PHIS = [round(0.025 * i, 3) for i in range(0, 41)]; SEEDS = [1, 2, 3, 4, 5]
    R['scan'] = {}
    for name in FIVE:
        w = cache[name]; s = int(len(w) * 0.2); ws = w[s:s + N]; rows = []
        for phi in PHIS:
            vals = []
            for sd in SEEDS:
                h = encode(ws, phi, sd); vals.append((tok_acc(pour(h, sizes))[0], lag1(h), len(set(h))))
                if phi == 0: break
            ta = float(np.mean([v[0] for v in vals])); l1 = float(np.mean([v[1] for v in vals]))
            both = sum(inside('i_tok_acc', v[0]) and inside('lag1', v[1]) for v in vals)
            rows.append({'phi': phi, 'types': int(np.mean([v[2] for v in vals])), 'tok': ta, 'lag1': l1, 'tok_in': bool(inside('i_tok_acc', ta)),
                         'lag1_in': bool(inside('lag1', l1)), 'seeds_both_in': both, 'seeds': len(vals)})
        joint = [r for r in rows if r['tok_in'] and r['lag1_in']]
        R['scan'][name] = {'rows': rows, 'joint_phis': [r['phi'] for r in joint]}
        print('scan', name, 'tok inside at phi', [r['phi'] for r in rows if r['tok_in']], '| lag1 inside at phi', [r['phi'] for r in rows if r['lag1_in']],
              '| JOINT', [(r['phi'], r['seeds_both_in']) for r in joint], flush=True)
        # battery at the joint phi nearest the middle of the window, or, if none, at the phi minimising the larger normalised miss
        if joint: pick = joint[len(joint) // 2]
        else: pick = min(rows, key=lambda r: max(abs(r['tok'] - REAL['i_tok_acc']) / TOL['i_tok_acc'], abs(r['lag1'] - REAL['lag1']) / TOL['lag1']))
        h = encode(ws, pick['phi'], 1); it = items(h, sizes)
        it['inside'] = {k: bool(inside(k, it[k])) for k in KEYS}; it['types_inside_budget_10pct'] = bool(abs(it['types'] - 6986) <= 698.6)
        it['phi'] = pick['phi']; it['joint_exists'] = bool(joint)
        it['plain'] = items(ws, sizes)
        R['scan'][name]['battery_at_pick'] = it
        print('  battery at phi', pick['phi'], {k: (round(v, 4) if isinstance(v, float) else v) for k, v in it.items() if k != 'plain'}, flush=True)
        print('  plain', {k: (round(v, 4) if isinstance(v, float) else v) for k, v in it['plain'].items()}, flush=True)

    # ---- (2) fairness: start offset, Gutenberg boilerplate, OOV share, Italian OCR
    R['fairness'] = {}
    for name in FIVE:
        w = cache[name]; fr = {}
        for off in (0.0, 0.1, 0.2, 0.4, 0.6):
            s = int(len(w) * off)
            if s + N > len(w): continue
            ws = w[s:s + N]; fr[str(off)] = {'types': len(set(ws)), 'plain_tok': round(tok_acc(pour(ws, sizes))[0], 4), 'plain_lag1': round(lag1(ws), 3)}
        g = strip_gutenberg(name)
        R['fairness'][name] = {'by_offset': fr, 'words_file': len(w), 'words_without_gutenberg_wrapper': len(g),
                               'slice_end_fraction': round((int(len(w) * 0.2) + N) / len(w), 3)}
        print('fairness', name, R['fairness'][name], flush=True)
    w = cache['corpus_it']; s = int(len(w) * 0.2); ws = w[s:s + N]; c = collections.Counter(ws)
    LAT = set('et in ad quod non cum ut est per qui ex sed de que quam vel etiam si ab atque nec aut enim autem esse sunt eius hoc'.split())
    ITA = set('di che la il per non et a in con le si da del i della e come lo gli al un una li piu ha sono'.split())
    win = [ws[i:i + 200] for i in range(0, N, 200)]
    latw = sum(1 for x in win if sum(t in LAT for t in x) > sum(t in ITA for t in x))
    R['fairness']['corpus_it_ocr'] = {'one_letter_token_share': sum(v for k, v in c.items() if len(k) == 1) / N,
                                      'one_letter_tokens_top': [(k, v) for k, v in c.most_common() if len(k) == 1][:12],
                                      'windows_200w_more_latin_than_italian_function_words': latw, 'windows': len(win),
                                      'hapax_types': sum(1 for v in c.values() if v == 1) / len(c)}
    print('corpus_it', R['fairness']['corpus_it_ocr'], flush=True)
    R['lag1_detail'] = {}
    for name in ('bible_lat', 'corpus_it'):
        w = cache[name]; s = int(len(w) * 0.2); ws = w[s:s + N]
        R['lag1_detail'][name] = {str(phi): lag1(encode(ws, phi, 1), detail=True) for phi in (0, 0.2, 0.5, 1.0)}
        # the same with the cap raised, to see whether the 300-type cap drives the match
        R['lag1_detail'][name + '_cap1000'] = {str(phi): lag1(encode(ws, phi, 1), cap=1000, nshuf=10) for phi in (0, 0.2, 0.5, 1.0)}
    R['lag1_detail']['manuscript_cap1000'] = lag1(ms, cap=1000, nshuf=10)
    print('lag1 detail', json.dumps(R['lag1_detail'], indent=0), flush=True)
    json.dump(R, open(os.path.join(HERE, 'results', 'v_e7.json'), 'w'), indent=1)


if __name__ == '__main__' and '--supp' not in sys.argv:
    main()


def supp():
    """--supp: is the joint window robust to the lag-1 vocabulary cap and to where the slice starts?  (adds 'supp' to results/v_e7.json)"""
    ms_pages, _ = load_ms(); sizes = [len(p) for p in ms_pages]; ms = [w for p in ms_pages for w in p]
    b7 = json.load(open(os.path.join(HERE, 'results', 'b7.json')))
    rt = b7['full']['voynich_ZL']['i_tok_acc']; tt = b7['tol_full']['i_tok_acc']
    S = {'manuscript_lag1_by_cap': {str(c): lag1(ms, cap=c, nshuf=10) for c in (300, 1000, 3000)}}
    print(S, flush=True)
    PHIS = [round(0.05 * i, 2) for i in range(0, 21)]
    S['cap_scan'] = {}
    for name in FIVE:
        w = read_words(name); s = int(len(w) * 0.2); ws = w[s:s + N]; out = {}
        enc = {phi: encode(ws, phi, 1) for phi in PHIS}; tok = {phi: tok_acc(pour(enc[phi], sizes))[0] for phi in PHIS}
        for cap in (300, 1000, 3000):
            real = S['manuscript_lag1_by_cap'][str(cap)]
            l = {phi: lag1(enc[phi], cap=cap, nshuf=10) for phi in PHIS}
            out[str(cap)] = {'lag1_in': [phi for phi in PHIS if abs(l[phi] - real) <= 0.25 * real],
                             'joint': [phi for phi in PHIS if abs(l[phi] - real) <= 0.25 * real and abs(tok[phi] - rt) <= tt],
                             'lag1_at_phi1': l[1.0]}
        out['tok_in'] = [phi for phi in PHIS if abs(tok[phi] - rt) <= tt]
        S['cap_scan'][name] = out; print('cap scan', name, out, flush=True)
    S['offset_scan'] = {}
    real = b7['h6']['voynich_ZL']['h6_lag1']
    for name in FIVE:
        w = read_words(name); out = {}
        for off in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
            s = int(len(w) * off)
            if s + N > len(w): continue
            ws = w[s:s + N]; ty = len(set(ws))
            if ty > B: out[str(off)] = {'types': ty, 'over_budget': True}; continue
            j = []
            for phi in PHIS:
                h = encode(ws, phi, 1)
                if abs(tok_acc(pour(h, sizes))[0] - rt) <= tt and abs(lag1(h, nshuf=10) - real) <= 0.25 * real: j.append(phi)
            out[str(off)] = {'types': ty, 'joint_phis': j}
        S['offset_scan'][name] = out; print('offset scan', name, out, flush=True)
    p = os.path.join(HERE, 'results', 'v_e7.json'); R = json.load(open(p)); R['supp'] = S; json.dump(R, open(p, 'w'), indent=1)


if __name__ == '__main__' and '--supp' in sys.argv:
    supp()
