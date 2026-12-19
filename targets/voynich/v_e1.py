#!/usr/bin/env python3
"""v_e1.py - independent re-implementation of the e1 pre-registration (T1, T2, T3).

Written from e1_PREREG.md and data/ZL3b-n.txt only, before e1_labels.py was read.
Run:  PYTHONUTF8=1 python v_e1.py [n_perm]
Writes results/v_e1.json and results/v_e1.md (and prints the .md).
"""
import hashlib
import json
import math
import os
import re
import sys
from collections import Counter, OrderedDict, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'data', 'ZL3b-n.txt')
NPERM = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
NBOOT = 2000
SEED = 1

HDR = re.compile(r'^<(f\w+)>\s+<!(.*)>')
LOC = re.compile(r'^<(f\w+)\.(\w+),(.)(\w)(\w)>\s*(.*)$')
SAME = re.compile(r'^#\s*Same plant as\s+(f\w+?)(\[[\d,]+\])?\s*(\?)?\s*\((.*)\)')


# ----------------------------------------------------------------- parsing
def clean(txt, o):
    txt = re.sub(r'<![^>]*>', '', txt)
    txt = re.sub(r'<@[^>]*>', '', txt)
    txt = txt.replace('<%>', '').replace('<$>', '')
    txt = txt.replace('<->', '.' if o['dash_break'] else '').replace('<~>', '.' if o['tilde_break'] else '')

    def alt(m):
        parts = m.group(1).split(':')
        k = o['reading']
        return parts[k] if k < len(parts) else parts[0]
    txt = re.sub(r'\[([^\]]*)\]', alt, txt)
    txt = txt.replace(',', '.' if o['comma_break'] else '')
    if o['strip_braces']:
        txt = txt.replace('{', '').replace('}', '')
    words = []
    for w in txt.split('.'):
        w = w.strip()
        if not w:
            continue
        if ('?' in w or '@' in w) and not o['keep_uncertain']:
            continue
        if o['letters_only'] and not re.match(r'^[A-Za-z]+$', w):
            continue
        words.append(w)
    return words


def glen(w, brace_one=False):
    if brace_one:
        return len(re.sub(r'\{[^}]*\}', 'X', w))
    return len(w.replace('{', '').replace('}', ''))


BASE = dict(reading=0, comma_break=True, dash_break=True, strip_braces=False, keep_uncertain=False,
            brace_one=False, tilde_break=True, letters_only=False, elig_any_label=False, skip_empty=False,
            boot_cont=0.0)


def parse(o):
    pages = OrderedDict()
    cur = None
    for raw in open(SRC, encoding='utf-8'):
        line = raw.rstrip('\n')
        m = HDR.match(line)
        if m:
            meta = dict(re.findall(r'\$(\w)=(\w+)', m.group(2)))
            cur = dict(name=m.group(1), I=meta.get('I', '?'), L=meta.get('L', '?'), H=meta.get('H', '?'),
                       Q=meta.get('Q', '?'), loci=[], same=[])
            pages[cur['name']] = cur
            continue
        if line.startswith('#'):
            m = SAME.match(line)
            if m and cur is not None:
                cur['same'].append(dict(target=m.group(1), cell=m.group(2), uncertain=bool(m.group(3)),
                                        credit=m.group(4), raw=line))
            continue
        m = LOC.match(line)
        if m:
            assert m.group(1) == cur['name'], line
            cur['loci'].append(dict(num=m.group(2), mark=m.group(3), t1=m.group(4), t2=m.group(5),
                                    raw=m.group(6), words=clean(m.group(6), o)))
    for p in pages.values():
        p['lines'] = [l['words'] for l in p['loci'] if l['t1'] in 'PCR' and (l['words'] or not o['skip_empty'])]
        p['run'] = [w for ln in p['lines'] for w in ln]
        p['types'] = frozenset(p['run'])
        p['halfA'] = [w for ln in p['lines'][0::2] for w in ln]
        p['halfB'] = [w for ln in p['lines'][1::2] for w in ln]
        p['typesB'] = frozenset(p['halfB'])
        p['labels'] = [w for l in p['loci'] if l['t1'] == 'L' for w in l['words']]
        p['stratum'] = (p['I'], p['L'], p['H'])
    return pages


# ------------------------------------------------------- distance-1 index
class D1:
    def __init__(self, types):
        self.s0 = set(types)
        self.s1 = set()
        self.s2 = set()
        for t in types:
            for i in range(len(t)):
                d = t[:i] + t[i + 1:]
                self.s1.add(d)
                self.s2.add((i, d))

    def hit(self, w):
        if w in self.s0 or w in self.s1:
            return True
        for i in range(len(w)):
            d = w[:i] + w[i + 1:]
            if d in self.s0 or (i, d) in self.s2:
                return True
        return False


_d1cache = {}


def hits(tokens, types, d1=False):
    if not d1:
        return sum(1 for w in tokens if w in types)
    ix = _d1cache.get(types)
    if ix is None:
        ix = _d1cache[types] = D1(types)
    return sum(1 for w in tokens if ix.hit(w))


# ----------------------------------------------------------------- T1 core
def strata_of(names, pages):
    st = defaultdict(list)
    for n in names:
        st[pages[n]['stratum']].append(n)
    return st


def hit_matrices(names, pages, toks, textkey, d1=False):
    """For every stratum with 2+ pages: matrix M[i][j] = hits of page i's tokens in page j's text."""
    out = {}
    for s, ns in strata_of(names, pages).items():
        if len(ns) < 2:
            continue
        M = np.zeros((len(ns), len(ns)))
        for i, a in enumerate(ns):
            for j, b in enumerate(ns):
                M[i, j] = hits(toks[a], pages[b][textkey], d1)
        out[s] = (ns, M)
    return out


def perm_sums(mats, nperm, seed):
    """Per-stratum array of S_perm under random permutation within stratum."""
    rng = np.random.default_rng(seed)
    out = {}
    for s in sorted(mats):
        ns, M = mats[s]
        n = len(ns)
        P = rng.permuted(np.tile(np.arange(n), (nperm, 1)), axis=1)
        out[s] = M[np.arange(n)[None, :], P].sum(axis=1)
    return out


def other_sums(mats, nperm, seed):
    """Null 'each page gets a random OTHER page of its stratum' (independent draws)."""
    rng = np.random.default_rng(seed + 1000)
    out = {}
    for s in sorted(mats):
        ns, M = mats[s]
        n = len(ns)
        J = rng.integers(0, n - 1, size=(nperm, n))
        J = J + (J >= np.arange(n)[None, :])
        out[s] = M[np.arange(n)[None, :], J].sum(axis=1)
    return out


def summarise(mats, psum, osum, sel):
    ss = [s for s in mats if sel(s)]
    if not ss:
        return None
    S = float(sum(np.trace(mats[s][1]) for s in ss))
    perm = sum(psum[s] for s in ss)
    oth = sum(osum[s] for s in ss)
    npages = sum(len(mats[s][0]) for s in ss)
    exp_perm = float(sum(mats[s][1].mean(axis=1).sum() for s in ss))            # exact E under permutation
    exp_other = float(sum((mats[s][1].sum(axis=1) - np.diag(mats[s][1])).sum() / (len(mats[s][0]) - 1)
                          for s in ss))                                          # exact E, other pages only
    r = dict(pages=npages, S=S,
             null_mean=float(perm.mean()), R=(S / perm.mean() if perm.mean() > 0 else None),
             p=float((perm >= S).mean()),
             exact_perm_mean=exp_perm,
             other_mean=exp_other, R_other=(S / exp_other if exp_other > 0 else None),
             p_other=float((oth >= S).mean()))
    return r


SECTIONS = OrderedDict([
    ('all', lambda s: True),
    ('pharmaceutical (P)', lambda s: s[0] == 'P'),
    ('biological (B)', lambda s: s[0] == 'B'),
    ('zodiac (Z)', lambda s: s[0] == 'Z'),
    ('astro+cosmo (A,C)', lambda s: s[0] in 'AC'),
    ('herbal+text (H,T)', lambda s: s[0] in 'HT'),
])


def make_pseudo(pages, names, labs, corpus, rng, mode='nearest'):
    """Pseudo-labels from half A. mode 'nearest' = pre-registration; 'pm20' = frequency within +-20%,
    labels with no match dropped. Returns (pseudo tokens per page, kept real labels per page)."""
    pseudo, kept = {}, {}
    for n in names:
        pool = sorted(set(pages[n]['halfA']))
        pool_f = {t: corpus[t] for t in pool}
        avail = set(pool)
        ps, kp = [], []
        for w in labs[n]:
            f = corpus.get(w, 0)
            cands = list(avail)
            if mode == 'pm20':
                cands = [t for t in cands if 0.8 * f <= pool_f[t] <= 1.2 * f]
            if not cands:
                continue
            cands.sort()
            keys = [(abs(pool_f[t] - f), abs(len(t) - len(w)), rng.random()) for t in cands]
            best = cands[min(range(len(cands)), key=lambda i: keys[i])]
            avail.discard(best)
            ps.append(best)
            kp.append(w)
        pseudo[n] = ps
        kept[n] = kp
    return pseudo, kept


def bootstrap(matsL, matsP, sel, rng, nboot=NBOOT, cont=0.0):
    """Bootstrap over pages of log R_label(B) - log R_pseudo. R = sum S_i / sum E_i, E_i = the page's exact
    expectation under permutation within its stratum (row mean)."""
    rows = []
    for s in matsL:
        if not sel(s) or s not in matsP:
            continue
        ML, MP = matsL[s][1], matsP[s][1]
        for i in range(len(matsL[s][0])):
            rows.append((ML[i, i], ML[i].mean(), MP[i, i], MP[i].mean()))
    A = np.array(rows)
    if len(A) == 0:
        return None

    def stat(a):
        sl, el, sp, ep = a.sum(axis=0) + cont
        if min(sl, el, sp, ep) <= 0:
            return None
        return math.log(sl / el) - math.log(sp / ep)
    point = stat(A)
    vals, undefined = [], 0
    for _ in range(nboot):
        v = stat(A[rng.integers(0, len(A), len(A))])
        if v is None:
            undefined += 1
        else:
            vals.append(v)
    if len(vals) < 100:
        return dict(point=point, lo=None, hi=None, undefined=undefined)
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return dict(point=point, lo=float(lo), hi=float(hi), undefined=undefined)


def reading(lb, ps, bs):
    if lb is None or ps is None or bs is None or bs.get('lo') is None:
        return 'none (not computable)'
    if bs['lo'] > 0:
        return 'O3'
    if lb['p'] > 0.05 and ps['p'] < 0.05 and bs['hi'] < 0:
        return 'O1'
    if lb['p'] < 0.05 and ps['p'] < 0.05 and bs['lo'] <= 0 <= bs['hi']:
        return 'O2'
    return 'none'


def t1(pages, o, minlen=2, d1=False, nperm=NPERM, pseudo_mode='nearest', do_boot=True):
    bo = o['brace_one']
    corpus = Counter(w for p in pages.values() for w in p['run'])
    labs = {n: [w for w in p['labels'] if glen(w, bo) >= minlen] for n, p in pages.items()}
    elig = [n for n, p in pages.items()
            if (len(p['labels']) if o['elig_any_label'] else len(labs[n])) >= 1 and len(p['run']) >= 20]
    st = strata_of(elig, pages)
    single = sorted(ns[0] for ns in st.values() if len(ns) == 1)
    rng = np.random.default_rng(SEED)
    pseudo, kept = make_pseudo(pages, elig, labs, corpus, rng, pseudo_mode)
    real_for_B = kept if pseudo_mode == 'pm20' else labs

    mA = hit_matrices(elig, pages, labs, 'types', d1)
    mB = hit_matrices(elig, pages, real_for_B, 'typesB', d1)
    mP = hit_matrices(elig, pages, pseudo, 'typesB', d1)
    out = dict(eligible_pages=len(elig), singleton_strata_pages=single,
               strata={'/'.join(s): len(ns) for s, ns in sorted(st.items())}, sections={})
    pa, oa = perm_sums(mA, nperm, SEED), other_sums(mA, nperm, SEED)
    pb, ob = perm_sums(mB, nperm, SEED), other_sums(mB, nperm, SEED)
    pp, op = perm_sums(mP, nperm, SEED), other_sums(mP, nperm, SEED)
    brng = np.random.default_rng(SEED)
    for sec, sel in SECTIONS.items():
        a = summarise(mA, pa, oa, sel)
        if a is None:
            continue
        b = summarise(mB, pb, ob, sel)
        c = summarise(mP, pp, op, sel)
        ns = [n for s in mA if sel(s) for n in mA[s][0]]
        a['label_tokens'] = sum(len(labs[n]) for n in ns)
        b['label_tokens'] = sum(len(real_for_B[n]) for n in ns)
        c['label_tokens'] = sum(len(pseudo[n]) for n in ns)
        fl = [corpus.get(w, 0) for n in ns for w in real_for_B[n]]
        fp = [corpus.get(w, 0) for n in ns for w in pseudo[n]]
        freq = dict(real_mean=float(np.mean(fl)) if fl else None, real_median=float(np.median(fl)) if fl else None,
                    real_zero_share=float(np.mean([f == 0 for f in fl])) if fl else None,
                    pseudo_mean=float(np.mean(fp)) if fp else None,
                    pseudo_median=float(np.median(fp)) if fp else None,
                    pseudo_hapax_share=float(np.mean([f == 1 for f in fp])) if fp else None)
        bs = bootstrap(mB, mP, sel, brng, cont=o['boot_cont']) if do_boot else None
        out['sections'][sec] = dict(labels_full=a, labels_B=b, pseudo_B=c, boot=bs, freq=freq,
                                    reading=reading(b, c, bs) if do_boot else None)
    out['_mats'] = (mA, mB, mP)
    return out


# ----------------------------------------------------------------- T2
def t2(pages, o, nperm=NPERM):
    bo = o['brace_one']
    pairs, dropped = [], []
    for h, p in pages.items():
        for c in p['same']:
            tgt = c['target']
            if tgt == 'f89v':
                qs = ['f89v1', 'f89v2']
            else:
                qs = [tgt]
            rec = dict(h=h, q=tgt + (c['cell'] or ''), q_pages=qs, uncertain=c['uncertain'], credit=c['credit'])
            missing = [q for q in qs if q not in pages]
            if missing:
                rec['why'] = 'no page named ' + ','.join(missing)
                dropped.append(rec)
                continue
            if not any(pages[q]['labels'] for q in qs):
                rec['why'] = 'target has no labels (I=%s)' % ','.join(pages[q]['I'] for q in qs)
                dropped.append(rec)
                continue
            rec['q_I'] = ','.join(pages[q]['I'] for q in qs)
            pairs.append(rec)

    herbal = [n for n, p in pages.items() if p['I'] == 'H']

    def stats(hn, rec):
        qlab = [w for q in rec['q_pages'] for w in pages[q]['labels'] if glen(w, bo) >= 3]
        qtypes = frozenset(w for q in rec['q_pages'] for w in pages[q]['run'])
        ht = pages[hn]['types']
        u = len(ht | qtypes)
        return (hits(qlab, ht), hits(qlab, ht, True), (len(ht & qtypes) / u) if u else 0.0)

    rng = np.random.default_rng(SEED)
    for rec in pairs:
        hp = pages[rec['h']]
        pool = [n for n in herbal if n != rec['h'] and pages[n]['L'] == hp['L'] and pages[n]['H'] == hp['H']]
        rec['pool'] = len(pool)
        rec['obs'] = stats(rec['h'], rec)
        rec['n_labels3'] = len([w for q in rec['q_pages'] for w in pages[q]['labels'] if glen(w, bo) >= 3])
        rec['hit_words'] = [w for q in rec['q_pages'] for w in pages[q]['labels']
                            if glen(w, bo) >= 3 and w in hp['types']]
        ps = np.array([stats(n, rec) for n in pool])
        rec['null_exact'] = ps.mean(axis=0).tolist()
        rec['_draws'] = ps[rng.integers(0, len(pool), nperm)]
    res = {}
    subsets = OrderedDict([
        ('all pairs', lambda r: True),
        ('certain only', lambda r: not r['uncertain']),
        ('without f90v1, f90v2, f96v', lambda r: r['h'] not in ('f90v1', 'f90v2', 'f96v')),
    ])
    for name, sel in subsets.items():
        rs = [r for r in pairs if sel(r)]
        if not rs:
            res[name] = dict(n=0)
            continue
        obs = np.sum([r['obs'] for r in rs], axis=0)
        dr = sum(r['_draws'] for r in rs)
        ex = np.sum([r['null_exact'] for r in rs], axis=0)
        res[name] = dict(n=len(rs))
        for k, key in enumerate(['A_exact', 'A_d1', 'B_jaccard']):
            res[name][key] = dict(obs=float(obs[k]), null_mean=float(dr[:, k].mean()), null_exact=float(ex[k]),
                                  p=float((dr[:, k] >= obs[k] - 1e-12).mean()))
    for r in pairs:
        del r['_draws']
    return dict(pairs=pairs, dropped=dropped, results=res)


# ----------------------------------------------------------------- T3
def t3(pages, o):
    bo = o['brace_one']
    lab_types = defaultdict(set)
    for p in pages.values():
        for w in p['labels']:
            lab_types[p['I']].add(w)
    LP = frozenset(lab_types['P'])
    F, later, firstloc = [], [], []
    for n, p in pages.items():
        if p['I'] != 'H':
            continue
        run_loci = [l for l in p['loci'] if l['t1'] in 'PCR']
        if not run_loci:
            continue
        l0 = run_loci[0]
        before = [l for l in p['loci'][:p['loci'].index(l0)]]
        firstloc.append(dict(page=n, locus=l0['num'], type=l0['mark'] + l0['t1'] + l0['t2'],
                             starts_par=l0['raw'].lstrip().startswith('<%>'), loci_before=len(before),
                             raw_first=re.split(r'[.,<]', re.sub(r'^(<[%!][^>]*>)+', '', l0['raw'].lstrip()))[0],
                             first_word=l0['words'][0] if l0['words'] else None))
        if l0['words'] and glen(l0['words'][0], bo) >= 3:
            F.append(l0['words'][0])
        later.extend(w for w in l0['words'][1:4] if glen(w, bo) >= 3)

    def strip(w):
        return w[1:] if w[0] in 'ptkf' else None
    Fp_only = [strip(w) for w in F if strip(w)]
    Fp_all = [strip(w) or w for w in F]

    def cnt(ws, types):
        return dict(n=len(ws), exact=hits(ws, types), d1=hits(ws, types, True),
                    exact_words=sorted(w for w in ws if w in types))
    out = dict(n_herbal=sum(1 for p in pages.values() if p['I'] == 'H'), n_F=len(F), n_F_types=len(set(F)),
               n_LP=len(LP), n_LP_3plus=len([w for w in LP if glen(w, bo) >= 3]),
               F=cnt(F, LP), Fprime_gallows_only=cnt(Fp_only, LP), Fprime_all=cnt(Fp_all, LP),
               control_i=cnt(later, LP), control_ii={})
    out['F']['rate_per_word'] = out['F']['exact'] / len(F)
    out['F']['rate_per_label_type'] = out['F']['exact'] / len(LP)
    out['control_i']['rate_per_word'] = out['control_i']['exact'] / max(1, len(later))
    for sec in 'BZAC':
        T = frozenset(lab_types[sec])
        c = cnt(F, T)
        c2 = cnt(Fp_only, T)
        out['control_ii'][sec] = dict(label_types=len(T), F_exact=c['exact'], F_d1=c['d1'],
                                      rate=c['exact'] / len(T) if T else None,
                                      rate_d1=c['d1'] / len(T) if T else None,
                                      Fp_exact=c2['exact'], Fp_d1=c2['d1'])
    out['F']['rate_d1_per_label_type'] = out['F']['d1'] / len(LP)
    odd = [f for f in firstloc if not (f['type'] in ('@P0', '*P0') and f['starts_par'] and f['loci_before'] == 0)]
    out['first_locus_types'] = dict(Counter(f['type'] for f in firstloc))
    out['first_locus_odd'] = odd
    out['first_word_dropped'] = [f for f in firstloc if '@' in f['raw_first'] or '?' in f['raw_first']]
    return out


# ----------------------------------------------------------------- post hoc
def posthoc(pages, o):
    bo = o['brace_one']
    corpus = Counter(w for p in pages.values() for w in p['run'])
    agg = defaultdict(lambda: [0, 0, 0, 0])
    for p in pages.values():
        own = Counter(p['run'])
        for w in p['labels']:
            if glen(w, bo) < 2:
                continue
            for key in (p['I'], 'all'):
                a = agg[key]
                a[0] += 1
                a[1] += w in corpus
                a[2] += w in p['types']
                a[3] += (corpus.get(w, 0) - own.get(w, 0)) > 0
    return {k: dict(tokens=v[0], anywhere=v[1], own_page=v[2], other_page=v[3],
                    share_anywhere=v[1] / v[0], share_own=v[2] / v[0], share_other=v[3] / v[0])
            for k, v in sorted(agg.items())}


# ----------------------------------------------------------------- report
def f(x, d=3):
    if x is None:
        return 'n/a'
    return ('%.' + str(d) + 'f') % x


def strip_mats(t):
    return {k: v for k, v in t.items() if k != '_mats'}


def t1_table(t, title):
    L = ['', '**%s** (eligible pages %d; pages in one-page strata, left out: %s)' % (
        title, t['eligible_pages'], ', '.join(t['singleton_strata_pages']) or 'none'), '',
        '| section | pages | score | tokens | S | null mean | R | p | null "other page" mean | R other | p other |',
        '|---|---|---|---|---|---|---|---|---|---|---|']
    for sec, r in t['sections'].items():
        for key, nm in (('labels_full', '(a) labels vs full page'), ('labels_B', '(b) labels vs half B'),
                        ('pseudo_B', '(c) pseudo-labels vs half B')):
            x = r[key]
            L.append('| %s | %d | %s | %d | %d | %s | %s | %s | %s | %s | %s |' % (
                sec, x['pages'], nm, x['label_tokens'], x['S'], f(x['null_mean'], 2), f(x['R'], 2), f(x['p'], 4),
                f(x['other_mean'], 2), f(x['R_other'], 2), f(x['p_other'], 4)))
    L += ['', '| section | log R_label(B) - log R_pseudo | 95% bootstrap interval | undefined resamples | reading |',
          '|---|---|---|---|---|']
    for sec, r in t['sections'].items():
        b = r['boot']
        if b is None:
            continue
        L.append('| %s | %s | %s to %s | %d | %s |' % (sec, f(b['point']), f(b['lo']), f(b['hi']), b['undefined'],
                                                      r['reading']))
    return L


def main():
    sha = hashlib.sha256(open(SRC, 'rb').read()).hexdigest()
    o = dict(BASE)
    pages = parse(o)
    R = dict(source_sha256=sha, n_perm=NPERM, n_boot=NBOOT, seed=SEED, n_pages=len(pages))
    md = ['# v_e1: independent check of e1 (labels and drawings against the text)', '',
          'Own implementation from `e1_PREREG.md` and `data/ZL3b-n.txt`, written before `e1_labels.py` was read.',
          'Source SHA-256 `%s`. %d permutations, %d bootstrap resamples, seed %d (numpy generator, so the' % (
              sha, NPERM, NBOOT, SEED),
          'random draws differ from the original run; S values are deterministic).', '']
    run_tokens = sum(len(p['run']) for p in pages.values())
    lab_tokens = sum(len(p['labels']) for p in pages.values())
    R['running_tokens'] = run_tokens
    R['label_tokens_all'] = lab_tokens
    md += ['Pages %d, running-text tokens %d, label tokens (any length) %d.' % (len(pages), run_tokens, lab_tokens)]

    # ---- T1
    md += ['', '## 1. T1']
    T = {}
    for key, title, kw in [
        ('primary', 'Primary: labels of 2+ glyphs, exact hits', dict(minlen=2)),
        ('d1', 'Secondary: labels of 2+ glyphs, distance-1 hits', dict(minlen=2, d1=True)),
        ('len5', 'Secondary: labels of 5+ glyphs, exact hits', dict(minlen=5)),
    ]:
        T[key] = t1(pages, o, **kw)
        md += t1_table(T[key], title)
    R['T1'] = {k: strip_mats(v) for k, v in T.items()}
    md += ['', 'Strata of the eligible pages (I/L/H: pages): ' +
           ', '.join('%s: %d' % kv for kv in T['primary']['strata'].items())]
    md += ['', 'Pre-registered reading from the primary line (all sections): **%s**.' %
           T['primary']['sections']['all']['reading']]

    # ---- T2
    md += ['', '## 2. T2']
    t2r = t2(pages, o)
    R['T2'] = t2r
    md += ['', '| herbal page h | target q | pages used | certain | label tokens 3+ | A exact | A dist-1 | B Jaccard | null pool | hit words |',
           '|---|---|---|---|---|---|---|---|---|---|']
    for r in t2r['pairs']:
        md.append('| %s | %s | %s | %s | %d | %d | %d | %s | %d | %s |' % (
            r['h'], r['q'], '+'.join(r['q_pages']), 'no' if r['uncertain'] else 'yes', r['n_labels3'],
            r['obs'][0], r['obs'][1], f(r['obs'][2], 4), r['pool'], ' '.join(r['hit_words']) or '-'))
    md += ['', 'Dropped: ' + ('; '.join('%s -> %s (%s)' % (d['h'], d['q'], d['why']) for d in t2r['dropped'])
                            or 'none'), '',
           '| set | pairs | statistic | observed | null mean (draws) | null mean (exact) | p |', '|---|---|---|---|---|---|---|']
    for name, r in t2r['results'].items():
        for key in ('A_exact', 'A_d1', 'B_jaccard'):
            x = r[key]
            md.append('| %s | %d | %s | %s | %s | %s | %s |' % (name, r['n'], key, f(x['obs'], 4), f(x['null_mean'], 4),
                                                             f(x['null_exact'], 4), f(x['p'], 4)))

    # ---- T3
    md += ['', '## 3. T3']
    t3r = t3(pages, o)
    R['T3'] = t3r
    md += ['', 'Herbal pages %d; first words of 3+ glyphs (F) %d tokens, %d types; pharmaceutical label types %d '
           '(%d of 3+ glyphs).' % (t3r['n_herbal'], t3r['n_F'], t3r['n_F_types'], t3r['n_LP'], t3r['n_LP_3plus']), '',
           '| set | words | exact in L | within distance 1 | exact matches |', '|---|---|---|---|---|']
    for key, nm in (('F', 'F'), ('Fprime_gallows_only', "F' (only words that had an initial p/t/k/f)"),
                    ('Fprime_all', "F' (all of F, gallows stripped where present)"),
                    ('control_i', 'control (i): words 2-4 of the first lines')):
        x = t3r[key]
        md.append('| %s | %d | %d | %d | %s |' % (nm, x['n'], x['exact'], x['d1'], ' '.join(x['exact_words']) or '-'))
    md += ['', 'Rate per word: F %s, control (i) %s. Rate per label type: F against P %s (distance 1: %s).' % (
        f(t3r['F']['rate_per_word'], 4), f(t3r['control_i']['rate_per_word'], 4),
        f(t3r['F']['rate_per_label_type'], 5), f(t3r['F']['rate_d1_per_label_type'], 5)), '',
        '| control (ii) section | label types | F exact | rate per label type | F dist-1 | rate | F\' exact | F\' dist-1 |',
        '|---|---|---|---|---|---|---|---|']
    for sec, x in t3r['control_ii'].items():
        md.append('| %s | %d | %d | %s | %d | %s | %d | %d |' % (sec, x['label_types'], x['F_exact'], f(x['rate'], 5),
                                                                x['F_d1'], f(x['rate_d1'], 5), x['Fp_exact'],
                                                                x['Fp_d1']))
    md += ['', 'First running-text locus of the herbal pages, by type: %s.' % t3r['first_locus_types'],
           'Pages where it is not an `@P0`/`*P0` locus opening with `<%>` as the first locus of the page: ' +
           (', '.join('%s (%s.%s %s%s%s)' % (x['page'], x['page'], x['locus'], x['type'],
                                              '' if x['starts_par'] else ', no <%>',
                                              ', %d loci before' % x['loci_before'] if x['loci_before'] else '')
                      for x in t3r['first_locus_odd']) or 'none') + '.',
           'Pages whose raw first word holds `?` or `@nnn;` and is dropped, so that F takes the next word of the line (%d pages): ' % len(t3r['first_word_dropped']) +
           (', '.join('%s (raw `%s`, used `%s`)' % (x['page'], x['raw_first'], x['first_word'])
                      for x in t3r['first_word_dropped']) or 'none') + '.']

    # ---- 4. sensitivity
    md += ['', '## 4. Checks on the design', '', '### (i) Parsing choices', '',
           'T1 primary line, all sections, %d permutations; T2 A exact (all pairs); T3 F exact.' % min(NPERM, 2000), '',
           '| variant | pages | label tokens | S full | R full | S label B | R label B | p | S pseudo B | R pseudo | p | log diff (interval) | T2 A | T3 F |',
           '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    variants = OrderedDict([
        ('pre-registration', {}),
        ('keep words with ? / @nnn;', dict(keep_uncertain=True)),
        ('[a:b] second reading', dict(reading=1)),
        ('comma joins (not a word break)', dict(comma_break=False)),
        ('<-> joins (not a word break)', dict(dash_break=False)),
        ('{..} braces stripped', dict(strip_braces=True)),
        ('{..} counted as one glyph', dict(brace_one=True)),
        ("words with ' dropped too", dict(letters_only=True)),
        ('eligible = any label, even 1 glyph', dict(elig_any_label=True)),
        ('bootstrap with +0.5 added to every sum', dict(boot_cont=0.5)),
        ('all rules of e1_labels.py together', dict(strip_braces=True, letters_only=True, tilde_break=False,
                                                     elig_any_label=True, skip_empty=True, boot_cont=0.5)),
    ])
    R['sensitivity'] = {}
    sens_extra = []
    for vn, vo in variants.items():
        oo = dict(BASE)
        oo.update(vo)
        pg = parse(oo)
        tt = t1(pg, oo, minlen=2, nperm=min(NPERM, 2000))
        s = tt['sections']['all']
        a2 = t2(pg, oo, nperm=200)['results']['all pairs']['A_exact']['obs']
        f3 = t3(pg, oo)['F']['exact']
        R['sensitivity'][vn] = dict(t1=strip_mats(tt)['sections']['all'], eligible=tt['eligible_pages'], T2_A=a2,
                                    T3_F=f3, pharma_boot=tt['sections']['pharmaceutical (P)']['boot'],
                                    bio_boot=tt['sections']['biological (B)']['boot'])
        sens_extra.append((vn, tt['sections']['pharmaceutical (P)']['boot'], tt['sections']['biological (B)']['boot']))
        b = s['boot']
        md.append('| %s | %d | %d | %d | %s | %d | %s | %s | %d | %s | %s | %s (%s to %s) | %d | %d |' % (
            vn, s['labels_full']['pages'], s['labels_full']['label_tokens'], s['labels_full']['S'],
            f(s['labels_full']['R'], 2), s['labels_B']['S'], f(s['labels_B']['R'], 2), f(s['labels_B']['p'], 4),
            s['pseudo_B']['S'], f(s['pseudo_B']['R'], 2), f(s['pseudo_B']['p'], 4),
            f(b['point'], 2), f(b['lo'], 2), f(b['hi'], 2), a2, f3))

    md += ['', 'Section intervals of the log difference under the same variants:', '',
           '| variant | pharmaceutical: point (interval) | biological: point (interval) |', '|---|---|---|']
    for vn, bp, bb in sens_extra:
        md.append('| %s | %s (%s to %s) | %s (%s to %s) |' % (vn, f(bp['point'], 2), f(bp['lo'], 2), f(bp['hi'], 2),
                                                             f(bb['point'], 2), f(bb['lo'], 2), f(bb['hi'], 2)))
    allw = [w for p in pages.values() for w in p['run'] + p['labels']]
    apo = sum(1 for w in allw if "'" in w)
    brc = sum(1 for w in allw if '{' in w)
    rawq = 0
    oo = dict(BASE); oo['keep_uncertain'] = True
    pk = parse(oo)
    allk = [w for p in pk.values() for w in p['run'] + p['labels']]
    R['token_counts'] = dict(kept=len(allw), dropped_uncertain=len(allk) - len(allw), with_apostrophe=apo, with_braces=brc)
    md += ['', 'Tokens (running text and labels) kept under the pre-registered rules: %d; dropped for `?` or `@nnn;`: %d; '
           "kept tokens that contain `'`: %d; kept tokens that contain `{..}`: %d." % (len(allw), len(allk) - len(allw), apo, brc)]

    md += ['', '### (ii) Is the pseudo-label a fair match?', '',
           'Corpus frequency = count in all running text. "pm20" = pseudo-label must be within +-20% of the',
           "label's frequency; labels with no such half-A word are dropped from both sides.", '',
           '| section | construction | real labels | mean freq | median | share freq 0 | pseudo | mean freq | median | share freq 1 | S label B | R label B | p | S pseudo | R pseudo | p | log diff (interval) |',
           '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    tpm = t1(pages, o, minlen=2, pseudo_mode='pm20')
    R['T1_pm20'] = strip_mats(tpm)
    for sec in T['primary']['sections']:
        for nm, tt in (('nearest (pre-reg)', T['primary']), ('pm20', tpm)):
            if sec not in tt['sections']:
                continue
            s = tt['sections'][sec]
            q = s['freq']
            b = s['boot'] or {}
            md.append('| %s | %s | %d | %s | %s | %s | %d | %s | %s | %s | %d | %s | %s | %d | %s | %s | %s (%s to %s) |' % (
                sec, nm, s['labels_B']['label_tokens'], f(q['real_mean'], 1), f(q['real_median'], 1),
                f(q['real_zero_share'], 3), s['pseudo_B']['label_tokens'], f(q['pseudo_mean'], 1),
                f(q['pseudo_median'], 1), f(q['pseudo_hapax_share'], 3), s['labels_B']['S'],
                f(s['labels_B']['R'], 2), f(s['labels_B']['p'], 4), s['pseudo_B']['S'], f(s['pseudo_B']['R'], 2),
                f(s['pseudo_B']['p'], 4), f(b.get('point'), 2), f(b.get('lo'), 2), f(b.get('hi'), 2)))

    # halves swapped: pseudo-labels from the even lines, everything scored against the odd lines
    psw = parse(o)
    for p in psw.values():
        p['halfA'], p['halfB'] = p['halfB'], p['halfA']
        p['typesB'] = frozenset(p['halfB'])
    tsw = t1(psw, o, minlen=2)
    R['T1_halves_swapped'] = strip_mats(tsw)
    md += ['', 'Halves swapped (not in the pre-registration, post hoc): pseudo-labels drawn from the even lines, labels and',
           'pseudo-labels scored against the odd lines (1st, 3rd, ...). Nothing else changed.', '',
           '| section | S label vs odd lines | null mean | R | p | S pseudo | null mean | R | p | log diff (interval) | reading |',
           '|---|---|---|---|---|---|---|---|---|---|---|']
    for sec, s_ in tsw['sections'].items():
        b_ = s_['boot'] or {}
        md.append('| %s | %d | %s | %s | %s | %d | %s | %s | %s | %s (%s to %s) | %s |' % (
            sec, s_['labels_B']['S'], f(s_['labels_B']['null_mean'], 2), f(s_['labels_B']['R'], 2),
            f(s_['labels_B']['p'], 4), s_['pseudo_B']['S'], f(s_['pseudo_B']['null_mean'], 2),
            f(s_['pseudo_B']['R'], 2), f(s_['pseudo_B']['p'], 4), f(b_.get('point'), 2), f(b_.get('lo'), 2),
            f(b_.get('hi'), 2), s_['reading']))

    # how good is the nearest match, label by label
    corpus = Counter(w for p in pages.values() for w in p['run'])
    labs = {n: [w for w in p['labels'] if glen(w) >= 2] for n, p in pages.items()}
    elig = [n for n, p in pages.items() if labs[n] and len(p['run']) >= 20]
    elig = [n for ns in strata_of(elig, pages).values() if len(ns) > 1 for n in ns]
    ps, _ = make_pseudo(pages, elig, labs, corpus, np.random.default_rng(SEED))
    n_tot = n_exact = n_pm20 = n_short = 0
    hap_for_zero = zero = 0
    for n in elig:
        n_short += len(labs[n]) - len(ps[n])
        for w, q in zip(labs[n], ps[n]):
            fw, fq = corpus.get(w, 0), corpus[q]
            n_tot += 1
            n_exact += fw == fq
            n_pm20 += 0.8 * fw <= fq <= 1.2 * fw
            if fw == 0:
                zero += 1
                hap_for_zero += fq == 1
    R['pseudo_match_quality'] = dict(pairs=n_tot, same_freq=n_exact, within_pm20=n_pm20, labels_without_pseudo=n_short,
                                     labels_freq0=zero, freq0_matched_to_hapax=hap_for_zero)
    md += ['', 'Nearest-frequency matching, label by label (eligible pages): %d label/pseudo pairs, %d with the same '
           'corpus frequency, %d within +-20%%; %d labels got no pseudo-label because half A ran out of types. '
           '%d labels have corpus frequency 0 (never in running text); %d of them were paired with a hapax (frequency 1), '
           'the nearest possible.' % (n_tot, n_exact, n_pm20, n_short, zero, hap_for_zero)]

    md += ['', '### (iii) The permutation null in small strata', '',
           'A random permutation within a stratum of n pages leaves a page on its own text with probability 1/n, so',
           'mean(S_perm) contains S/n and R is pulled towards 1; in a stratum of two pages half of all permutations',
           'are the identity. The columns "other page" in the T1 tables use the exact expectation over every OTHER',
           'page of the stratum, and a p from independent draws of another page.', '',
           '| stratum (I/L/H) | pages | labels | S full | perm. mean (exact) | other-page mean | S label B | perm. | other | S pseudo B | perm. | other |',
           '|---|---|---|---|---|---|---|---|---|---|---|---|']
    mA, mB, mP = T['primary']['_mats']
    strat = {}
    for s in sorted(mA):
        row = []
        for M in (mA[s][1], mB[s][1], mP[s][1]):
            n = len(M)
            row += [float(np.trace(M)), float(M.mean(axis=1).sum()), float((M.sum() - np.trace(M)) / (n - 1))]
        nl = sum(len(labs[n]) for n in mA[s][0])
        strat['/'.join(s)] = dict(pages=len(mA[s][0]), labels=nl, full=row[0:3], labelB=row[3:6], pseudoB=row[6:9])
        md.append('| %s | %d | %d | %d | %s | %s | %d | %s | %s | %d | %s | %s |' % (
            '/'.join(s), len(mA[s][0]), nl, row[0], f(row[1], 2), f(row[2], 2), row[3], f(row[4], 2), f(row[5], 2),
            row[6], f(row[7], 2), f(row[8], 2)))
    R['T1_by_stratum'] = strat

    # ---- 5. post hoc
    md += ['', '## 5. Post hoc (not in the pre-registration): where do label words occur at all?', '',
           'Label tokens of 2+ glyphs, all pages (no eligibility filter). "Other page" = in the running text of some',
           'page other than its own.', '',
           '| section (I) | label tokens | in running text anywhere | share | on own page | share | on another page | share |',
           '|---|---|---|---|---|---|---|---|']
    ph = posthoc(pages, o)
    R['posthoc'] = ph
    for k, v in ph.items():
        md.append('| %s | %d | %d | %s | %d | %s | %d | %s |' % (k, v['tokens'], v['anywhere'], f(v['share_anywhere']),
                                                                v['own_page'], f(v['share_own']), v['other_page'],
                                                                f(v['share_other'])))

    md += ['', COMPARISON.strip(), '']
    json.dump(R, open(os.path.join(HERE, 'results', 'v_e1.json'), 'w', encoding='utf-8'), indent=1, default=str)
    text = '\n'.join(md)
    open(os.path.join(HERE, 'results', 'v_e1.md'), 'w', encoding='utf-8').write(text + '\n')
    print(text)


# Filled in after the numbers above were compared with results/e1.json and e1_labels.py was read.
COMPARISON = """
## 6. Comparison with the original run (results/e1.json, e1_labels.py)

**What reproduces.** Every observed count of the original run reproduces, or differs by a named parsing rule.
T1 primary, all sections: labels against the full page S = 103 (original 103), labels against half B 59 (59),
pseudo-labels against half B 75 (74; random tie-breaks). Sections: pharmaceutical 18 / 5 / 13 (original 18 / 5 / 12),
biological 25 / 17 / 26 (25 / 17 / 26), zodiac 38 / 22 / 22 (38 / 22 / 21). T2: the same 12 pairs, the same drop
(f39r -> f95r2, a herbal page with no labels), A exact 3, A distance-1 23 in both runs, B 0.694 here against 0.698
(the original strips braces, so a few more types coincide); p 0.77 / 0.34 / 0.87 in both. T3: 126 first words,
226 pharmaceutical label types, F in L = 0, F' in L = 13, F' within distance 1 = 62 in both; F within distance 1 is
25 here and 26 in the original. Run with the original's own rules ("all rules of e1_labels.py together" in 4 (i))
this script gives the original's 50 pages and 895 label tokens.

**Which reading.** On the primary line (2+ glyphs, exact, all sections) neither run meets O1, O2 or O3 exactly:
R_label(B) is not above 1 (p 0.21 here, 0.20 original), R_pseudo is (p 0.003 here, 0.006 original), but the interval
of the log difference includes 0 (-0.41 to 0.10 here, -0.41 to 0.11 original). O1 fails on its third clause, O2 on
its first. The honest label is "none; nearest to O1". The biological section alone meets O1 in both runs. The
pharmaceutical section does not: its interval is below 0, but its pseudo-labels are not above 1 (p 0.35 here, 0.40
original), which O1 requires. The secondary distance-1 line gives O2.

**Where the original departs from the pre-registration text.**

1. Words holding an apostrophe are dropped (`OK = ^[A-Za-z]+$`). The pre-registration drops only words with `?`
   or `@nnn;`. 95 tokens. Effect: label tokens 1,159 instead of 1,164, running tokens 37,458 instead of 37,554; no
   S changes.
2. `{..}` braces are stripped, so `{ck}eo` is matched as `ckeo`. The text says "kept as glyphs", which can be read
   either way. 374 tokens; no T1 number changes, T2 Jaccard moves in the third decimal.
3. `<~>` is deleted, not treated as a break, so six lines of f34r have two words fused each. A bug; no effect on
   any reported number.
4. Eligibility is "any label token" and not "any label of the length under test", so f49v and f76r, whose labels
   are all single glyphs, count as eligible (55 pages, not 53). f76r is alone in its stratum and drops out. f49v
   joins the herbal stratum with no labels and only serves as a permutation target: the herbal+text null mean is
   0.25 on 4 pages there and 0.33 on 3 pages here. The 5+ glyph variant has the same fault.
5. The 5+ glyph pseudo-labels are not rebuilt for the 5+ glyph labels: the original keeps the pseudo-labels of
   the 2+ run that happen to be 5+ glyphs long (680 pseudo-labels for 667 labels). Matched properly (665 for 670)
   R_pseudo is 1.33, p 0.021, where the original has 1.246, p 0.049. Secondary line only.
6. The bootstrap adds 0.5 to every sum before taking logs. This is not in the pre-registration, and the "point"
   values are therefore not the log ratio of the R values printed beside them: pharmaceutical -0.767 printed,
   log(0.488 / 1.102) = -0.815. With S_pseudo = 0 the herbal+text line "0.693, CI 0.0 to 1.03" is produced by the
   0.5 alone and means nothing. On the sections with real counts the effect is small (table in 4 (i)).
7. p is (count + 1) / (N + 1), the text says the plain share. Immaterial.
8. T3: F' strips the gallows only from words of 4+ glyphs and leaves the 14 non-gallows words in F'. Neither is in
   the text; both give 13 matches. `Fstripped_in_L_words` lists 8 types for a count of 13 tokens.
9. T3: on 11 herbal pages the true first word holds an `@nnn;` code and is dropped, so "the first word" is the
   second word of the line (list in section 3), and the control positions shift with it. It cannot change F in L,
   which is 0 of 126 either way.
10. Empty loci are skipped before the odd/even split. No effect found.

None of these moves a headline number. The original is not wrong on any count it prints.

**Where the design, not the code, is weak.**

- (i) Parsing. Dropping or keeping `?` words, commas as joins, braces, apostrophes: R_label(B) stays 1.11 to 1.15,
  R_pseudo 1.26 to 1.35, the interval always includes 0. Reading commas as joins removes 29 of 103 full-page hits
  but leaves R at 1.16. The one choice that matters is the reading of `[a:b]`: with the second reading R_pseudo
  falls to 1.20 (p 0.03) and the biological interval becomes -0.26 to 0.16, so the one section that met O1 no
  longer does.
- (ii) Pseudo-labels. The frequency match is good on average: real labels mean 35.2, median 2, 41% never in
  running text; pseudo-labels mean 35.7, median 3, 40% hapax. But only 249 of 890 pairs have the same frequency
  and 423 are within +-20%. Restricted to those (467 labels, none of frequency 0): R_pseudo 1.27 (p 0.010),
  R_label(B) 1.05 (p 0.36), log difference -0.18 (-0.43 to 0.03). Same picture, still not O1.
  The real weakness is the split itself. With the halves swapped (pseudo-labels from the even lines, scoring
  against the odd lines) the primary line reads R_label 1.21 (p 0.029), R_pseudo 1.23 (p 0.007), log difference
  -0.01 (-0.18 to 0.17): O2, not "nearest to O1". The pharmaceutical section turns round completely: labels
  against the even lines S = 5 for 10.3 expected (R 0.48, p 0.98), against the odd lines S = 14 for 9.3 expected
  (R 1.51, p 0.045). The biological section no longer meets O1 (label p 0.07, interval -0.36 to 0.19). So the
  "labels are detached on the pharmaceutical pages" figure, and the biological O1, are properties of which lines
  were called half B. The only split-free number is labels against the full page: S 103 for 90.3 expected,
  R 1.14, p 0.038 (0.035 original), a weak same-page link, with no section significant on its own.
- (iii) The null. A permutation leaves a page on its own text with probability 1/n, so R is biased towards 1.
  Against "every other page of the stratum" the primary line is R 1.18 (full page), 1.17 (labels, half B), 1.34
  (pseudo), from 1.14, 1.11, 1.28: all three move together and no reading changes. The big strata (P 15, B 11,
  Z 12 pages) carry the result; strata of 3 (C/?/4, H/A/1) and 5 (A/?/4) pages add 22 of the 103 hits. In the
  cosmological stratum of 3 pages the labels score 14 against 9.0 from the other two pages; the p values of the
  "other page" null in the A,C and H,T rows (0.0000) are artefacts of a null with a handful of possible values
  and should not be quoted. The zodiac, astronomical and cosmological pages carry no language, so their strata
  are (I, none, hand) only.
- (iv) T3 first locus. On all 129 herbal pages the first running-text locus is the first paragraph line (it opens
  with `<%>`). On f41v and f49v it is coded `+P0` / `=P0` and follows a label locus, but it is still the first
  line of the paragraph. The fault is in the first word, not the first line (point 9 above). Also: 112 of the 126
  first words begin with p, t, k or f, so F in L = 0 says only that pharmaceutical labels do not start with a
  gallows; with it stripped, F' matches at 13 of 126 (10.3%), the same as words 2 to 4 of the line (33 of 351,
  9.4%). The pre-registered criterion (twice every control, 5+ matches) is not met; that conclusion stands.
- T2. The three "certain" pairs all point at f102r1 or f102r2, which have 4 label tokens of 3+ glyphs each, and
  none of those occurs on any Language A, hand 1 herbal page: the null for A is identically 0 and the test cannot
  detect anything there. f48r and f48v have a null pool of 5 pages. The cell reference is ignored, so A counts
  every label on the target page, not the label of the matched plant. T2 is a null with almost no power, as the
  pre-registration says it would be.

**Post hoc (section 5).** 59% of label tokens of 2+ glyphs (639 of 1,080) occur somewhere in the running text and
12.5% (135) on their own page; pharmaceutical labels are the lowest on both counts (49% and 7.5%), biological the
highest (73% and 21%).
"""

if __name__ == '__main__':
    main()
