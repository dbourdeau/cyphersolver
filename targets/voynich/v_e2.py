"""v_e2: independent re-implementation of the e2 pre-registration (vertical alignment test).

Written from e2_PREREG.md and data/ZL3b-n.txt only, before reading e2_vertical.py.
Run: PYTHONUTF8=1 python v_e2.py
Writes results/v_e2.json and prints the tables. Does not touch any other file.

Choices made where the pre-registration is silent (each has a switch, see VARIANTS):
- A dropped word (contains ? or an @nnn; code) still occupies its place on the line: it counts toward the
  character positions of the words after it and toward "first / last word of the line". It never forms a pair.
- An @nnn; code counts as one glyph.
- A paragraph starts at a line carrying <%>.
- Line numbers are the physical order of the P loci on the page; a line with <-> leaves a hole (the line below
  it is NOT made adjacent to the line above it).
- k = 2, 3 and k = 4..8: no paragraph rule (the text puts the rule on adjacent pairs only).
"""
import json, os, re, random, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'data', 'ZL3b-n.txt')
NBOOT = 500
NSHUF = 50
KMAX = 8

# ---------------------------------------------------------------- parsing

def clean_text(t, orig=False):
    """Return (list of (word, ok)), interrupted, parstart).
    orig=True: the cleaning e2_vertical.py uses (added after reading it, to reproduce its figures): an @nnn; code
    keeps its full written length, and a word is usable only if it is all ASCII letters (so words with an
    apostrophe are dropped too)."""
    interrupted = '<->' in t
    parstart = '<%>' in t
    t = re.sub(r'<![^>]*>', '', t)          # inline comments
    if not orig:
        t = re.sub(r'@\d+;', '*', t)        # rare-glyph code -> one placeholder glyph
    # alternative readings: first reading; innermost first, repeat
    while True:
        t2 = re.sub(r'\[([^\[\]:]*):[^\[\]]*\]', r'\1', t)
        if t2 == t:
            break
        t = t2
    t = t.replace('<->', '.')               # only matters for variants that keep interrupted lines
    t = re.sub(r'<[^>]*>', '', t)           # <%> <$> <~> <@H=2>
    t = t.replace('{', '').replace('}', '')
    t = t.strip()
    toks = [w for w in re.split(r'[.,\s]+', t) if w]
    if orig:
        return [(w, bool(re.match(r'^[A-Za-z]+$', w))) for w in toks], interrupted, parstart
    return [(w, ('?' not in w and '*' not in w)) for w in toks], interrupted, parstart


def parse(orig=False):
    pages = []
    cur = None
    for raw in open(SRC, encoding='utf-8', errors='replace'):
        line = raw.rstrip('\n')
        if not line or line.startswith('#'):
            continue
        m = re.match(r'^<(f\w+)>\s+<!(.*)>', line)
        if m:
            attrs = dict(re.findall(r'\$(\w)=(\S+)', m.group(2)))
            cur = {'name': m.group(1), 'I': attrs.get('I', '?'), 'L': attrs.get('L', '?'), 'lines': []}
            pages.append(cur)
            continue
        m = re.match(r'^<(f\w+)\.(\w+),(.)(\w+)>\s*(.*)$', line)
        if not m:
            continue
        if not m.group(4).startswith('P'):
            continue
        toks, interrupted, parstart = clean_text(m.group(5), orig)
        cur['lines'].append({'loc': m.group(1) + '.' + m.group(2), 'type': m.group(4), 'toks': toks,
                             'int': interrupted, 'par': parstart})
    return [p for p in pages if p['lines']]

# ---------------------------------------------------------------- similarity (plain brute force)

def lev(a, b):
    if a == b:
        return 0
    la, lb = len(a), len(b)
    prev = list(range(lb + 1))
    for i in range(1, la + 1):
        curr = [i] + [0] * lb
        ca = a[i - 1]
        for j in range(1, lb + 1):
            c = prev[j - 1] + (ca != b[j - 1])
            if prev[j] + 1 < c:
                c = prev[j] + 1
            if curr[j - 1] + 1 < c:
                c = curr[j - 1] + 1
            curr[j] = c
        prev = curr
    return prev[lb]

_cache = {}

def simcat(a, b):
    """0 exact, 1 distance exactly 1, 2 farther."""
    if a == b:
        return 0
    if abs(len(a) - len(b)) > 1:
        return 2
    key = (a, b) if a < b else (b, a)
    r = _cache.get(key)
    if r is None:
        r = 1 if lev(a, b) == 1 else 2
        _cache[key] = r
    return r

# ---------------------------------------------------------------- layout and pair table

def layout(toks, dropmode):
    """Per usable word: (word, charpos, index, is_edge). dropmode 'physical': dropped words keep their place.
    'removed': dropped words are taken out before positions and edges are worked out."""
    if dropmode == 'removed':
        toks = [t for t in toks if t[1]]
    out = []
    before = 0
    n = len(toks)
    for i, (w, ok) in enumerate(toks):
        if ok:
            out.append((w, before + len(w) / 2.0, i, i == 0 or i == n - 1))
        before += len(w) + 1
    return out


def build(pages, ks=range(1, KMAX + 1), dropmode='physical', keep_int=False, adjacency='physical', minlen=3):
    """Pair table as numpy arrays. One row per (w in line n, v in line n-k), both usable and >= minlen glyphs.
    adjacency 'physical': n-k counts every P line of the page. 'compact': lines with <-> are removed first,
    so the lines either side of one become adjacent."""
    P, K, D, DI, EW, EV, SP, PF, S = [], [], [], [], [], [], [], [], []
    ks = list(ks)
    for pi, pg in enumerate(pages):
        lines = pg['lines']
        if adjacency == 'compact' and not keep_int:
            lines = [l for l in lines if not l['int']]
        lay = [None if (l['int'] and not keep_int) else
               [x for x in layout(l['toks'], dropmode) if len(x[0]) >= minlen] for l in lines]
        par = [l['par'] for l in lines]
        for n in range(len(lines)):
            if not lay[n]:
                continue
            for k in ks:
                m = n - k
                if m < 0:
                    break
                if not lay[m]:
                    continue
                samepar = not any(par[m + 1:n + 1])
                pf = par[n]
                for (w, pw, iw, ew) in lay[n]:
                    for (v, pv, iv, ev) in lay[m]:
                        P.append(pi); K.append(k); D.append(pv - pw); DI.append(iv - iw)
                        EW.append(ew); EV.append(ev); SP.append(samepar); PF.append(pf)
                        S.append(simcat(w, v))
    return {'p': np.array(P, dtype=np.int32), 'k': np.array(K, dtype=np.int8), 'd': np.array(D, dtype=np.float32),
            'di': np.array(DI, dtype=np.int16), 'ew': np.array(EW, dtype=bool), 'ev': np.array(EV, dtype=bool),
            'sp': np.array(SP, dtype=bool), 'pf': np.array(PF, dtype=bool), 's': np.array(S, dtype=np.int8)}

# ---------------------------------------------------------------- statistics

def windows(T, pos='char', w0=3.0, rlo=6.0, rhi=18.0, inclusive=True):
    if pos == 'char':
        d = T['d']
        if inclusive:
            return np.abs(d) <= w0, (d >= rlo) & (d <= rhi), (d <= -rlo) & (d >= -rhi)
        return np.abs(d) < w0, (d > rlo) & (d < rhi), (d < -rlo) & (d > -rhi)
    d = T['di']
    return d == 0, (d >= 2) & (d <= 5), (d <= -2) & (d >= -5)


def base_mask(T, edges='both', sim='lev1'):
    if edges == 'both':
        e = ~T['ew'] & ~T['ev']
    elif edges == 'w':
        e = ~T['ew']
    elif edges == 'v':
        e = ~T['ev']
    else:
        e = np.ones(len(T['k']), dtype=bool)
    return e


def simvec(T, sim):
    if sim == 'lev1':
        return T['s'] <= 1
    if sim == 'exact':
        return T['s'] == 0
    return T['s'] == 1


def rate(s, mask):
    n = int(mask.sum())
    return (float(s[mask].sum()) / n if n else float('nan')), n


def analyse(T, npages, pagesel=None, pos='char', w0=3.0, edges='both', sim='lev1', inclusive=True,
            k23par=False, adjpar=True, distpar=False, nboot=NBOOT, seed=1, full=True):
    """pagesel: boolean array over pages (subset), or None."""
    base = base_mask(T, edges)
    if pagesel is not None:
        base = base & pagesel[T['p']]
    s = simvec(T, sim)
    W0, WR, WL = windows(T, pos, w0, inclusive=inclusive)
    k = T['k']
    adj = base & (k == 1)
    if adjpar:
        adj = adj & ~T['pf']
    dist = base & (k >= 4)
    if distpar:
        dist = dist & T['sp']
    out = {}
    for name, sel in (('adj', adj), ('dist', dist)):
        for wn, wm in (('p0', W0), ('pR', WR), ('pL', WL)):
            r, n = rate(s, sel & wm)
            out[name + '_' + wn] = r; out[name + '_' + wn + '_n'] = n
        r, n = rate(s, sel)
        out[name + '_all'] = r; out[name + '_all_n'] = n
    if full:
        for kk in (2, 3):
            sel = base & (k == kk)
            if k23par:
                sel = sel & T['sp']
            for wn, wm in (('p0', W0), ('pR', WR), ('pL', WL)):
                r, n = rate(s, sel & wm)
                out['k%d_%s' % (kk, wn)] = r; out['k%d_%s_n' % (kk, wn)] = n
            r, n = rate(s, sel)
            out['k%d_all' % kk] = r; out['k%d_all_n' % kk] = n
    out['V'] = (out['adj_p0'] - out['adj_pR']) - (out['dist_p0'] - out['dist_pR'])
    out['adj_diff'] = out['adj_p0'] - out['adj_pR']
    out['dist_diff'] = out['dist_p0'] - out['dist_pR']
    if nboot:
        # per-page counts: 4 cells x (similar, total)
        cells = [adj & W0, adj & WR, dist & W0, dist & WR]
        C = np.zeros((npages, 8))
        for i, c in enumerate(cells):
            C[:, 2 * i] = np.bincount(T['p'][c & s], minlength=npages)
            C[:, 2 * i + 1] = np.bincount(T['p'][c], minlength=npages)
        ids = np.arange(npages) if pagesel is None else np.nonzero(pagesel)[0]
        rng = np.random.RandomState(seed)
        vs = []
        for _ in range(nboot):
            pick = ids[rng.randint(0, len(ids), len(ids))]
            t = C[pick].sum(axis=0)
            with np.errstate(divide='ignore', invalid='ignore'):
                vs.append((t[0] / t[1] - t[2] / t[3]) - (t[4] / t[5] - t[6] / t[7]))
        vs = np.array(vs)
        vs = vs[~np.isnan(vs)]
        out['V_lo'], out['V_hi'] = float(np.percentile(vs, 2.5)), float(np.percentile(vs, 97.5))
        out['n_pages'] = int(len(ids))
    return out

# ---------------------------------------------------------------- controls

def shuffled(pages, rng):
    out = []
    for pg in pages:
        ls = []
        for l in pg['lines']:
            t = list(l['toks'])
            rng.shuffle(t)
            e = dict(l); e['toks'] = t
            ls.append(e)
        e = dict(pg); e['lines'] = ls
        out.append(e)
    return out


def pour(pages, tokens):
    out, i = [], 0
    for pg in pages:
        ls = []
        for l in pg['lines']:
            n = len(l['toks'])
            e = dict(l); e['toks'] = [(w, True) for w in tokens[i:i + n]]
            i += n
            ls.append(e)
        e = dict(pg); e['lines'] = ls
        out.append(e)
    return out

# ---------------------------------------------------------------- main

def pc(x):
    return 'nan' if x != x else '%.2f%%' % (100 * x)


def row(label, r):
    return ('| %s | %s (%d) | %s (%d) | %s (%d) | %s (%d) | %s (%d) | %s (%d) | %s (%d) | %+.2f [%+.2f, %+.2f] |' % (
        label, pc(r['adj_p0']), r['adj_p0_n'], pc(r['adj_pR']), r['adj_pR_n'], pc(r['adj_pL']), r['adj_pL_n'],
        pc(r['k2_p0']), r['k2_p0_n'], pc(r['k3_p0']), r['k3_p0_n'],
        pc(r['dist_p0']), r['dist_p0_n'], pc(r['dist_pR']), r['dist_pR_n'],
        100 * r['V'], 100 * r['V_lo'], 100 * r['V_hi']))


def vline(label, r):
    excl = 'excludes 0 (%s)' % ('V > 0' if r['V_lo'] > 0 else 'V < 0') if (r['V_lo'] > 0 or r['V_hi'] < 0) else 'includes 0'
    return '| %s | %s (%d) | %s (%d) | %s (%d) | %s (%d) | %+.2f [%+.2f, %+.2f] | %s |' % (
        label, pc(r['adj_p0']), r['adj_p0_n'], pc(r['adj_pR']), r['adj_pR_n'], pc(r['dist_p0']), r['dist_p0_n'],
        pc(r['dist_pR']), r['dist_pR_n'], 100 * r['V'], 100 * r['V_lo'], 100 * r['V_hi'], excl)


def main():
    t0 = time.time()
    pages = parse()
    NP = len(pages)
    res = {'source': 'data/ZL3b-n.txt', 'nboot': NBOOT, 'nshuf': NSHUF}
    nlines = sum(len(p['lines']) for p in pages)
    nint = sum(l['int'] for p in pages for l in p['lines'])
    ntok = sum(len(l['toks']) for p in pages for l in p['lines'])
    ndrop = sum(1 for p in pages for l in p['lines'] for t in l['toks'] if not t[1])
    npar = sum(l['par'] for p in pages for l in p['lines'])
    res['counts'] = {'pages': NP, 'P_lines': nlines, 'lines_with_interruption': int(nint), 'tokens': ntok,
                     'dropped_tokens': ndrop, 'paragraph_starts': int(npar)}
    print('pages %d, P lines %d (with <->: %d), tokens %d (dropped %d), paragraph starts %d' %
          (NP, nlines, nint, ntok, ndrop, npar))
    isA = np.array([p['L'] == 'A' for p in pages]); isB = np.array([p['L'] == 'B' for p in pages])
    isH = np.array([p['I'] == 'H' for p in pages]); isSBT = np.array([p['I'] in ('S', 'B', 'T') for p in pages])

    T = build(pages)
    print('pair table: %d rows  (%.0fs)' % (len(T['k']), time.time() - t0))

    H = '| text | adj p0 | adj pR | adj pL | k=2 p0 | k=3 p0 | dist p0 | dist pR | V x100 [95%] |\n|---|---|---|---|---|---|---|---|---|'
    out = []
    out.append('## 1. Primary (my reading of the pre-registration)\n')
    out.append(H)
    main_res = {}
    for label, sel in (('Voynich all', None), ('Currier A', isA), ('Currier B', isB)):
        r = analyse(T, NP, sel)
        main_res[label] = r
        out.append(row(label, r))

    # Latin
    sys.path.insert(0, HERE)
    import b2_longrange as b2
    lat = b2.load_corpus('latin', ntok)
    assert len(lat) >= ntok, 'Latin corpus too short: %d < %d' % (len(lat), ntok)
    Lp = pour(pages, lat)
    TL = build(Lp)
    rl = analyse(TL, NP, None)
    main_res['Latin poured'] = rl
    out.append(row('Latin poured', rl))
    res['primary'] = main_res
    print('\n'.join(out)); sys.stdout.flush()

    # in-line shuffle
    rng = random.Random(1)
    vs, vsA, vsB = [], [], []
    for i in range(NSHUF):
        Ts = build(shuffled(pages, rng), ks=[1, 4, 5, 6, 7, 8])
        vs.append(analyse(Ts, NP, None, nboot=0, full=False)['V'])
        vsA.append(analyse(Ts, NP, isA, nboot=0, full=False)['V'])
        vsB.append(analyse(Ts, NP, isB, nboot=0, full=False)['V'])
    sh = {}
    for nm, x in (('all', vs), ('A', vsA), ('B', vsB)):
        x = np.array(x)
        sh[nm] = {'mean': float(x.mean()), 'sd': float(x.std(ddof=1)), 'p2.5': float(np.percentile(x, 2.5)),
                  'p97.5': float(np.percentile(x, 97.5)), 'min': float(x.min()), 'max': float(x.max()), 'n': len(x)}
    res['shuffle'] = sh
    o2 = ['\nIn-line shuffle of V x100 (%d shuffles; dropped words shuffled with the rest):' % NSHUF]
    for nm in ('all', 'A', 'B'):
        s = sh[nm]
        o2.append('- %s: mean %+.2f, sd %.2f, 2.5%% %+.2f, 97.5%% %+.2f, min %+.2f, max %+.2f' % (
            nm, 100 * s['mean'], 100 * s['sd'], 100 * s['p2.5'], 100 * s['p97.5'], 100 * s['min'], 100 * s['max']))
    print('\n'.join(o2)); sys.stdout.flush()
    out += o2

    # ---- ambiguity variants
    HV = '| variant | adj p0 | adj pR | dist p0 | dist pR | V x100 [95%] | interval |\n|---|---|---|---|---|---|---|'
    o3 = ['\n## 2. Ambiguities: other reasonable readings of the text (Voynich all)\n', HV]
    amb = {}
    def add(store, lines, label, r):
        store[label] = r
        lines.append(vline(label, r))
    add(amb, o3, 'primary', main_res['Voynich all'])
    Trem = build(pages, dropmode='removed')
    add(amb, o3, '(i) dropped words removed before positions/edges', analyse(Trem, NP))
    add(amb, o3, '(ii) adjacent: no paragraph rule', analyse(T, NP, adjpar=False))
    add(amb, o3, '(ii) distant pairs within one paragraph only', analyse(T, NP, distpar=True))
    add(amb, o3, '(iii) edge rule on w only', analyse(T, NP, edges='w'))
    add(amb, o3, '(iii) edge rule on v only', analyse(T, NP, edges='v'))
    add(amb, o3, '(iv) windows exclusive (|d|<3, 6<d<18)', analyse(T, NP, inclusive=False))
    Tc = build(pages, adjacency='compact')
    add(amb, o3, '(v) <-> lines deleted, neighbours made adjacent', analyse(Tc, NP))
    Tk = build(pages, keep_int=True)
    add(amb, o3, '(v) <-> lines kept (as a word space)', analyse(Tk, NP))
    Tcr = build(pages, adjacency='compact', dropmode='removed')
    add(amb, o3, '(i)+(v) dropped removed and <-> lines deleted', analyse(Tcr, NP))
    # k=2,3 with and without paragraph rule
    r0 = main_res['Voynich all']; r1 = analyse(T, NP, k23par=True, nboot=0)
    o3.append('\nk=2 and k=3 p0, no paragraph rule: %s (%d), %s (%d); same paragraph only: %s (%d), %s (%d)' % (
        pc(r0['k2_p0']), r0['k2_p0_n'], pc(r0['k3_p0']), r0['k3_p0_n'],
        pc(r1['k2_p0']), r1['k2_p0_n'], pc(r1['k3_p0']), r1['k3_p0_n']))
    amb['k23_same_paragraph'] = r1
    To = build(parse(orig=True))
    ro = analyse(To, NP, k23par=True)
    add(amb, o3, 'cleaning as e2_vertical.py (letters-only words; @nnn; at written length)', ro)
    add(amb, o3, 'same, Currier A', analyse(To, NP, isA, k23par=True))
    add(amb, o3, 'same, Currier B', analyse(To, NP, isB, k23par=True))
    add(amb, o3, 'same, distant pairs within one paragraph only', analyse(To, NP, k23par=True, distpar=True))
    o3.append('\nReproduction of e2_vertical.py (its cleaning, k=2,3 same paragraph): p0 k=1,2,3 = %s (%d), %s (%d), %s (%d); '
              'pR = %s, %s, %s; pooled = %s, %s, %s; distant p0 %s (%d) pR %s pooled %s' % (
        pc(ro['adj_p0']), ro['adj_p0_n'], pc(ro['k2_p0']), ro['k2_p0_n'], pc(ro['k3_p0']), ro['k3_p0_n'],
        pc(ro['adj_pR']), pc(ro['k2_pR']), pc(ro['k3_pR']), pc(ro['adj_all']), pc(ro['k2_all']), pc(ro['k3_all']),
        pc(ro['dist_p0']), ro['dist_p0_n'], pc(ro['dist_pR']), pc(ro['dist_all'])))
    napo = sum(1 for p in pages for l in p['lines'] for t in l['toks'] if t[1] and "'" in t[0])
    o3.append('usable words with an apostrophe (kept here, dropped by e2_vertical.py): %d' % napo)
    res['ambiguities'] = amb
    print('\n'.join(o3)); sys.stdout.flush()
    out += o3

    # ---- robustness (post hoc)
    o4 = ['\n## 3. Robustness (post hoc, not pre-registered)\n', HV]
    rob = {}
    for tag, TT, sel in (('Voynich', T, None), ('Currier A', T, isA), ('Currier B', T, isB), ('Latin', TL, None)):
        add(rob, o4, '%s: primary' % tag, analyse(TT, NP, sel))
        add(rob, o4, '%s: (a) word index (same index vs +2..+5)' % tag, analyse(TT, NP, sel, pos='index'))
        add(rob, o4, '%s: (b) |d| <= 2' % tag, analyse(TT, NP, sel, w0=2.0))
        add(rob, o4, '%s: (b) |d| <= 5' % tag, analyse(TT, NP, sel, w0=5.0))
        add(rob, o4, '%s: (c) first and last words kept' % tag, analyse(TT, NP, sel, edges='none'))
        add(rob, o4, '%s: (d) exact match only' % tag, analyse(TT, NP, sel, sim='exact'))
        add(rob, o4, '%s: (d2) distance exactly 1 only' % tag, analyse(TT, NP, sel, sim='d1'))
        if sel is None:
            add(rob, o4, '%s: (e) herbal pages left out' % tag, analyse(TT, NP, ~isH))
            add(rob, o4, '%s: (e) only $I in S, B, T' % tag, analyse(TT, NP, isSBT))
            add(rob, o4, '%s: (e) herbal pages only' % tag, analyse(TT, NP, isH))
    res['robustness'] = rob
    print('\n'.join(o4)); sys.stdout.flush()
    out += o4

    # ---- decay
    o5 = ['\n## 4. Decay over lines (Voynich all; k=1 with the paragraph rule, k=2,3 without)\n',
          '| lines apart | p0 (|d|<=3) | pR (6..18) | pL (-18..-6) | all offsets pooled |', '|---|---|---|---|---|']
    dec = {}
    for tag, TT, sel in (('Voynich all', T, None), ('Currier A', T, isA), ('Currier B', T, isB), ('Latin', TL, None)):
        r = analyse(TT, NP, sel, nboot=0)
        rp = analyse(TT, NP, sel, nboot=0, k23par=True, distpar=True)
        dec[tag] = r; dec[tag + ' same paragraph'] = rp
        for lab, rr in ((tag, r), (tag + ', same paragraph only', rp)):
            o5.append('| **%s** | | | | |' % lab)
            for nm, key in (('1', 'adj'), ('2', 'k2'), ('3', 'k3'), ('4..8', 'dist')):
                o5.append('| %s | %s (%d) | %s (%d) | %s (%d) | %s (%d) |' % (
                    nm, pc(rr[key + '_p0']), rr[key + '_p0_n'], pc(rr[key + '_pR']), rr[key + '_pR_n'],
                    pc(rr[key + '_pL']), rr[key + '_pL_n'], pc(rr[key + '_all']), rr[key + '_all_n']))
    # per-k pooled for k = 1..8
    base = base_mask(T); s = simvec(T, 'lev1')
    W0, WR, WL = windows(T)
    o5.append('\nPer k, Voynich all, no paragraph rule at any k (p0 / pR / all offsets):')
    perk = {}
    for kk in range(1, KMAX + 1):
        sel = base & (T['k'] == kk)
        a, an = rate(s, sel & W0); b, bn = rate(s, sel & WR); c, cn = rate(s, sel)
        perk[kk] = {'p0': a, 'p0_n': an, 'pR': b, 'pR_n': bn, 'all': c, 'all_n': cn}
        o5.append('- k=%d: %s (%d) / %s (%d) / %s (%d)' % (kk, pc(a), an, pc(b), bn, pc(c), cn))
    dec['per_k'] = perk
    res['decay'] = dec
    print('\n'.join(o5))
    out += o5

    res['tables_md'] = '\n'.join(out)
    os.makedirs(os.path.join(HERE, 'results'), exist_ok=True)
    json.dump(res, open(os.path.join(HERE, 'results', 'v_e2.json'), 'w', encoding='utf-8'), indent=1, default=float)
    print('\nwrote results/v_e2.json  (%.0fs)' % (time.time() - t0))


if __name__ == '__main__':
    main()
