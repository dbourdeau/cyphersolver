"""e1_labels.py -- do the labels and the drawings connect to the text?  Pre-registered in e1_PREREG.md.

T1 same-page label-to-text link, calibrated against ordinary words (pseudo-labels, split halves)
T2 repeated drawings: herbal page against the pharmaceutical page said to redraw its plant ("Same plant as")
T3 herbal first words against pharmaceutical labels
usage: python e1_labels.py        (writes results/e1.json and results/e1.md)
"""
import re, json, random, hashlib, pathlib, collections, math
_HERE = pathlib.Path(__file__).resolve().parent
SRC = _HERE / 'data' / 'ZL3b-n.txt'
NPERM = 10000; NBOOT = 2000; SEED = 1
OK = re.compile(r'^[A-Za-z]+$')


def clean(text):
    t = re.sub(r'<![^>]*>', '', text)
    t = t.replace('<->', '.')
    t = re.sub(r'<[^>]*>', '', t)
    t = re.sub(r'\{([^}]*)\}', r'\1', t)
    t = re.sub(r'\[([^\]:]*):[^\]]*\]', r'\1', t)
    t = t.replace(',', '.')
    return [w for w in t.split('.') if w and OK.match(w)]


def load():
    meta = {}; pages = collections.OrderedDict(); same = []; cur = None
    for raw in SRC.read_text(encoding='utf-8', errors='replace').splitlines():
        if raw.startswith('#'):
            m = re.search(r'Same plant as (f\d+[rv]\d?)(\[[^\]]*\])?\s*(\?)?', raw)
            if m and cur: same.append((cur, m.group(1), bool(m.group(3)), raw.strip()))
            continue
        if not raw.strip(): continue
        m = re.match(r'<(f\d+[rv]\d?|[a-z]\w*)>\s*<!([^>]*)>', raw)
        if m and '.' not in m.group(1):
            cur = m.group(1); meta[cur] = dict(re.findall(r'\$(\w)=(\w+)', m.group(2)))
            pages[cur] = {'labels': [], 'lines': [], 'label_types': collections.Counter()}; continue
        m = re.match(r'<(f\d+[rv]\d?|\w+)\.(\d+),([@+*=&~/])([A-Za-z])(\w*)>\s*(.*)$', raw)
        if not m: continue
        folio, ln, tag, lt, sub, text = m.groups()
        ws = clean(text)
        if lt == 'L':
            pages[folio]['labels'] += ws; pages[folio]['label_types'][lt + sub] += len(ws)
        elif lt in 'PCR':
            if ws: pages[folio]['lines'].append(ws)
    return meta, pages, same


def lev1(a, b):
    """True if Levenshtein(a, b) <= 1."""
    if a == b: return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1: return False
    if la > lb: a, b, la, lb = b, a, lb, la
    i = 0
    while i < la and a[i] == b[i]: i += 1
    if la == lb: return a[i + 1:] == b[i + 1:]
    return a[i:] == b[i + 1:]


def hits(labels, types, near=False):
    if not near: return sum(1 for w in labels if w in types)
    return sum(1 for w in labels if w in types or any(lev1(w, t) for t in types))


def perm_test(own, mat, strata, rng):
    """own[i] = hits on own page, mat[i][j] = hits of labels i on text j, strata = lists of page indexes."""
    S = sum(own[i] for s in strata for i in s)
    ge = 0; tot = 0.0
    for _ in range(NPERM):
        sp = 0
        for s in strata:
            p = s[:]; rng.shuffle(p)
            sp += sum(mat[i][j] for i, j in zip(s, p))
        tot += sp; ge += sp >= S
    mean = tot / NPERM
    return {'S': S, 'null_mean': round(mean, 3), 'R': round(S / mean, 3) if mean else None, 'p': round((ge + 1) / (NPERM + 1), 5)}


def t1(meta, pages, rng):
    freq = collections.Counter(w for p in pages.values() for l in p['lines'] for w in l)
    elig = [f for f, p in pages.items() if p['labels'] and sum(map(len, p['lines'])) >= 20]
    out = {'eligible_pages': len(elig)}
    # pseudo-labels, fixed once
    half = {}; pseudo = {}
    for f in elig:
        L = pages[f]['lines']; A = [w for l in L[0::2] for w in l]; B = [w for l in L[1::2] for w in l]
        half[f] = (set(A), set(B)); pool = sorted(set(A)); used = set(); ps = []
        for w in pages[f]['labels']:
            if len(w) < 2: continue
            cand = [t for t in pool if t not in used]
            if not cand: break
            rng.shuffle(cand)
            cand.sort(key=lambda t: (abs(freq[t] - freq[w]), abs(len(t) - len(w))))
            used.add(cand[0]); ps.append(cand[0])
        pseudo[f] = ps
    full = {f: set(w for l in pages[f]['lines'] for w in l) for f in elig}

    def run(sel, minlen, near):
        fs = [f for f in elig if sel(meta[f].get('I'))]
        by = collections.defaultdict(list)
        for i, f in enumerate(fs): by[(meta[f].get('I'), meta[f].get('L'), meta[f].get('H'))].append(i)
        strata = [v for v in by.values() if len(v) > 1]; single = [fs[v[0]] for v in by.values() if len(v) == 1]
        if not strata: return None
        res = {'pages': sum(map(len, strata)), 'strata': len(strata), 'single_page_strata_left_out': single}
        variants = {'label_full': (lambda f: [w for w in pages[f]['labels'] if len(w) >= minlen], lambda f: full[f]),
                    'label_halfB': (lambda f: [w for w in pages[f]['labels'] if len(w) >= minlen], lambda f: half[f][1]),
                    'pseudo_halfB': (lambda f: [w for w in pseudo[f] if len(w) >= minlen], lambda f: half[f][1])}
        keep = {}
        for name, (lab, txt) in variants.items():
            n = len(fs); mat = [[0] * n for _ in range(n)]
            for s in strata:
                for i in s:
                    li = lab(fs[i])
                    for j in s: mat[i][j] = hits(li, txt(fs[j]), near)
            own = [mat[i][i] for i in range(n)]
            r = perm_test(own, mat, strata, rng)
            r['label_tokens'] = sum(len(lab(fs[i])) for s in strata for i in s)
            res[name] = r; keep[name] = (own, [sum(mat[i][j] for j in s) / len(s) for s in strata for i in s], [i for s in strata for i in s])
        # bootstrap over pages of log R_label(B) - log R_pseudo
        ol, nl, idx = keep['label_halfB']; op, np_, _ = keep['pseudo_halfB']
        k = len(idx); diffs = []
        def lr(o, nn, pick): return math.log((sum(o[idx[q]] for q in pick) + 0.5) / (sum(nn[q] for q in pick) + 0.5))
        allp = list(range(k)); point = lr(ol, nl, allp) - lr(op, np_, allp)
        for _ in range(NBOOT):
            pick = [rng.randrange(k) for _ in range(k)]
            diffs.append(lr(ol, nl, pick) - lr(op, np_, pick))
        diffs.sort()
        res['log_diff_label_minus_pseudo'] = {'point': round(point, 3), 'ci95': [round(diffs[int(0.025 * NBOOT)], 3), round(diffs[int(0.975 * NBOOT) - 1], 3)]}
        return res
    sections = {'all': lambda i: True, 'pharma_P': lambda i: i == 'P', 'bio_B': lambda i: i == 'B', 'zodiac_Z': lambda i: i == 'Z',
                'astro_cosmo_AC': lambda i: i in ('A', 'C'), 'herbal_text_HT': lambda i: i in ('H', 'T')}
    for sname, sel in sections.items():
        out[sname] = {'primary_len2_exact': run(sel, 2, False), 'len5_exact': run(sel, 5, False), 'len2_ld1': run(sel, 2, True)}
    return out


def t2(meta, pages, same, rng):
    txt = {f: set(w for l in p['lines'] for w in l) for f, p in pages.items()}
    pairs = []; dropped = []
    for h, q, unc, raw in same:
        qs = [q] if q in pages else [x for x in (q + '1', q + '2') if x in pages]
        labs = [w for x in qs for w in pages[x]['labels'] if len(w) >= 3]
        qt = set().union(*[txt[x] for x in qs]) if qs else set()
        if not qs or not labs: dropped.append({'herbal': h, 'target': q, 'reason': 'no such page' if not qs else 'no labels', 'comment': raw}); continue
        cands = [f for f in pages if f != h and meta[f].get('I') == 'H' and meta[f].get('L') == meta[h].get('L')
                 and meta[f].get('H') == meta[h].get('H') and txt[f]]
        pairs.append({'h': h, 'q': qs, 'uncertain': unc, 'labs': labs, 'qt': qt, 'cands': cands})

    def jac(a, b): return len(a & b) / len(a | b) if a | b else 0.0
    def A(p, f, near=False): return hits(p['labs'], txt[f], near)
    def B(p, f): return jac(txt[f], p['qt'])
    def test(sub, fn):
        obs = sum(fn(p, p['h']) for p in sub); ge = 0; tot = 0.0
        table = [[fn(p, f) for f in p['cands']] for p in sub]
        for _ in range(NPERM):
            s = sum(rng.choice(t) for t in table); tot += s; ge += s >= obs - 1e-12
        return {'pairs': len(sub), 'observed': round(obs, 4), 'null_mean': round(tot / NPERM, 4), 'p': round((ge + 1) / (NPERM + 1), 5)}
    subsets = {'all': pairs, 'certain': [p for p in pairs if not p['uncertain']],
               'without_f90v_f96v': [p for p in pairs if p['h'] not in ('f90v1', 'f90v2', 'f96v')]}
    out = {'dropped': dropped, 'pairs': [{'herbal': p['h'], 'pharma': p['q'], 'uncertain': p['uncertain'], 'n_labels': len(p['labs']),
                                           'n_candidates': len(p['cands']), 'A_exact': A(p, p['h']), 'A_ld1': A(p, p['h'], True),
                                           'A_exact_words': [w for w in p['labs'] if w in txt[p['h']]],
                                           'B_jaccard': round(B(p, p['h']), 4),
                                           'B_null_mean': round(sum(B(p, f) for f in p['cands']) / len(p['cands']), 4)} for p in pairs]}
    for name, sub in subsets.items():
        if sub: out[name] = {'A_exact': test(sub, A), 'A_ld1': test(sub, lambda p, f: A(p, f, True)), 'B_jaccard': test(sub, B)}
    return out


def t3(meta, pages):
    first = {k: [] for k in (1, 2, 3, 4)}
    for f, p in pages.items():
        if meta[f].get('I') != 'H' or not p['lines']: continue
        l = p['lines'][0]
        for k in first:
            if len(l) >= k and len(l[k - 1]) >= 3: first[k].append(l[k - 1])
    lab = collections.defaultdict(set)
    for f, p in pages.items():
        for w in p['labels']: lab[meta[f].get('I')].add(w)
    Lp = lab['P']
    def cnt(ws, L, near=False): return sum(1 for w in ws if w in L or (near and any(lev1(w, t) for t in L)))
    F = first[1]; Fs = [w[1:] if w[0] in 'ptkf' and len(w) >= 4 else w for w in F]
    out = {'n_first_words': len(F), 'pharma_label_types': len(Lp),
           'F_in_L': cnt(F, Lp), 'F_in_L_words': sorted(set(w for w in F if w in Lp)), 'F_in_L_ld1': cnt(F, Lp, True),
           'Fstripped_in_L': cnt(Fs, Lp), 'Fstripped_in_L_words': sorted(set(w for w in Fs if w in Lp)), 'Fstripped_in_L_ld1': cnt(Fs, Lp, True),
           'control_positions': {str(k): {'n': len(first[k]), 'in_L': cnt(first[k], Lp), 'in_L_ld1': cnt(first[k], Lp, True)} for k in (2, 3, 4)},
           'control_other_sections': {}}
    for sec in ('P', 'B', 'Z', 'A', 'C'):
        n = len(lab[sec]); c = cnt(F, lab[sec]); cs = cnt(Fs, lab[sec])
        out['control_other_sections'][sec] = {'label_types': n, 'F_in': c, 'Fstripped_in': cs,
                                              'rate_per_1000_types': round(1000 * c / n, 2) if n else None,
                                              'rate_stripped_per_1000_types': round(1000 * cs / n, 2) if n else None}
    return out


def main():
    rng = random.Random(SEED)
    meta, pages, same = load()
    res = {'prereg_sha256': hashlib.sha256((_HERE / 'e1_PREREG.md').read_bytes()).hexdigest(),
           'source_sha256': hashlib.sha256(SRC.read_bytes()).hexdigest(),
           'counts': {'pages': len(pages), 'label_tokens': sum(len(p['labels']) for p in pages.values()),
                      'text_tokens': sum(len(l) for p in pages.values() for l in p['lines']),
                      'same_plant_comments': len(same)},
           'T1': t1(meta, pages, rng), 'T2': t2(meta, pages, same, rng), 'T3': t3(meta, pages)}
    (_HERE / 'results').mkdir(exist_ok=True)
    (_HERE / 'results' / 'e1.json').write_text(json.dumps(res, indent=1), encoding='utf-8')
    L = ['# e1: labels and drawings against the text', '', f"pre-registration sha256 {res['prereg_sha256']}", '',
         f"counts: {res['counts']}", '', '## T1', '', '| section | variant | set | pages | tokens | S | null mean | R | p |', '|---|---|---|---|---|---|---|---|---|']
    for sec, d in res['T1'].items():
        if not isinstance(d, dict): continue
        for var, r in d.items():
            if not r: continue
            for k in ('label_full', 'label_halfB', 'pseudo_halfB'):
                x = r[k]; L.append(f"| {sec} | {var} | {k} | {r['pages']} | {x['label_tokens']} | {x['S']} | {x['null_mean']} | {x['R']} | {x['p']} |")
            L.append(f"| {sec} | {var} | log R_label(B) - log R_pseudo | | | | | {r['log_diff_label_minus_pseudo']['point']} | CI {r['log_diff_label_minus_pseudo']['ci95']} |")
    L += ['', '## T2', '', '```', json.dumps(res['T2'], indent=1), '```', '', '## T3', '', '```', json.dumps(res['T3'], indent=1), '```']
    (_HERE / 'results' / 'e1.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
