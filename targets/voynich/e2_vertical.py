"""e2_vertical.py -- does a word resemble the word written directly above it?  Pre-registered in e2_PREREG.md.

usage: PYTHONUTF8=1 python e2_vertical.py     (writes results/e2.json and results/e2.md; about 15 minutes)
"""
import os, re, sys, json, time, random, hashlib, pathlib, collections
import numpy as np
_HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE))
SRC = _HERE / 'data' / 'ZL3b-n.txt'
NBOOT = 2000; NSHUF = 200; SEED = 1
OK = re.compile(r'^[A-Za-z]+$')
CATS = ('k1', 'k2', 'k3', 'dist'); WINS = ('0', 'R', 'L'); KINDS = ('ld1', 'exact', 'ld1only')
T0 = time.time()
def log(*a): print('[%6.1fs]' % (time.time() - T0), *a, flush=True)


def load():
    """pages: list of {folio, lang, lines:[{'words':[...], 'valid':[...], 'para_start':bool, 'interrupt':bool}]}"""
    meta = {}; pages = collections.OrderedDict()
    for raw in SRC.read_text(encoding='utf-8', errors='replace').splitlines():
        if raw.startswith('#') or not raw.strip(): continue
        m = re.match(r'<(f\d+[rv]\d?|[a-z]\w*)>\s*<!([^>]*)>', raw)
        if m and '.' not in m.group(1):
            meta[m.group(1)] = dict(re.findall(r'\$(\w)=(\w+)', m.group(2))); continue
        m = re.match(r'<(f\d+[rv]\d?|\w+)\.(\d+),([@+*=&~/])([A-Za-z])(\w*)>\s*(.*)$', raw)
        if not m or m.group(4) != 'P': continue
        folio, text = m.group(1), m.group(6)
        ps = '<%>' in text; t = re.sub(r'<![^>]*>', '', text); inter = '<->' in t
        t = t.replace('<->', '.'); t = re.sub(r'<[^>]*>', '', t); t = re.sub(r'\{([^}]*)\}', r'\1', t)
        t = re.sub(r'\[([^\]:]*):[^\]]*\]', r'\1', t).replace(',', '.')
        ws = [w for w in t.split('.') if w]
        if not ws: continue
        pages.setdefault(folio, []).append({'words': ws, 'valid': [bool(OK.match(w)) for w in ws], 'para_start': ps, 'interrupt': inter})
    return [{'folio': f, 'lang': meta.get(f, {}).get('L', '?'), 'lines': ls} for f, ls in pages.items()]


def sim_matrix(types):
    """bool matrix S[i, j] = Levenshtein(types[i], types[j]) <= 1."""
    n = len(types); S = np.zeros((n, n), dtype=bool); idx = {t: i for i, t in enumerate(types)}
    sub = collections.defaultdict(list)
    for i, t in enumerate(types):
        S[i, i] = True
        for k in range(len(t)):
            d = t[:k] + t[k + 1:]
            sub[(k, d)].append(i)
            j = idx.get(d)
            if j is not None: S[i, j] = S[j, i] = True
    for g in sub.values():
        if len(g) > 1:
            a = np.array(g); S[np.ix_(a, a)] = True
    return S, idx


def count(pages, S, idx):
    """returns C[page, cat, win, 1 + kinds] (pairs, similar by kind)."""
    C = np.zeros((len(pages), len(CATS), 3, 4), dtype=np.int64)
    for pi, p in enumerate(pages):
        L = []
        for ln in p['lines']:
            ws = ln['words']; pos = []; x = 0
            for w in ws: pos.append(x + len(w) / 2); x += len(w) + 1
            keep = [i for i in range(1, len(ws) - 1) if ln['valid'][i] and len(ws[i]) >= 3]
            L.append((np.array([idx[ws[i]] for i in keep], dtype=np.int64), np.array([pos[i] for i in keep]), ln['para_start'], ln['interrupt']))
        for n in range(len(L)):
            iw, pw, _, bad = L[n]
            if bad or not len(iw): continue
            for k in range(1, 9):
                m = n - k
                if m < 0: break
                iv, pv, _, badv = L[m]
                if badv or not len(iv): continue
                if k <= 3:
                    if any(L[q][2] for q in range(m + 1, n + 1)): continue
                    c = k - 1
                elif k >= 4: c = 3
                D = pv[None, :] - pw[:, None]
                Sm = S[np.ix_(iw, iv)]; Ex = iw[:, None] == iv[None, :]
                for wi, M in enumerate((np.abs(D) <= 3, (D >= 6) & (D <= 18), (D <= -6) & (D >= -18))):
                    C[pi, c, wi, 0] += M.sum(); C[pi, c, wi, 1] += (M & Sm).sum(); C[pi, c, wi, 2] += (M & Ex).sum(); C[pi, c, wi, 3] += (M & Sm & ~Ex).sum()
    return C


def rates(T, kind=1):
    """T[cat, win, 4] summed over pages -> dict of p0/pR/pL per cat and V."""
    out = {}
    for ci, c in enumerate(CATS):
        out[c] = {w: (T[ci, wi, kind] / T[ci, wi, 0] if T[ci, wi, 0] else float('nan')) for wi, w in enumerate(WINS)}
        out[c]['n0'] = int(T[ci, 0, 0]); out[c]['nR'] = int(T[ci, 1, 0])
    out['V'] = (out['k1']['0'] - out['k1']['R']) - (out['dist']['0'] - out['dist']['R'])
    return out


def analyse(pages, rng, boot=True):
    types = sorted({w for p in pages for ln in p['lines'] for w, v in zip(ln['words'], ln['valid']) if v})
    S, idx = sim_matrix(types)
    C = count(pages, S, idx)
    res = {}
    for ki, kn in enumerate(KINDS, start=1):
        r = rates(C.sum(0), ki)
        if boot:
            vs = []
            for _ in range(NBOOT):
                pick = rng.integers(0, len(pages), len(pages)); vs.append(rates(C[pick].sum(0), ki)['V'])
            vs = np.sort(np.array(vs)); r['V_ci95'] = [float(vs[int(0.025 * NBOOT)]), float(vs[int(0.975 * NBOOT) - 1])]
        res[kn] = r
    return res, (S, idx)


def pour(words, pages):
    it = iter(words); out = []
    for p in pages:
        ls = []
        for ln in p['lines']:
            ws = [next(it) for _ in ln['words']]
            ls.append({'words': ws, 'valid': [True] * len(ws), 'para_start': ln['para_start'], 'interrupt': ln['interrupt']})
        out.append({'folio': p['folio'], 'lang': p['lang'], 'lines': ls})
    return out


def adopt(gen_pages, pages):
    """generator output (a4 format) -> e2 format, carrying the interrupt flags over when the line counts agree."""
    out = []; matched = 0
    for gp, p in zip(gen_pages, pages):
        same = len(gp['lines']) == len(p['lines']); matched += same
        ls = []
        for i, ln in enumerate(gp['lines']):
            ws = list(ln['words'])
            ls.append({'words': ws, 'valid': [bool(OK.match(w)) for w in ws], 'para_start': ln['para_start'],
                       'interrupt': p['lines'][i]['interrupt'] if same else False})
        out.append({'folio': p['folio'], 'lang': p['lang'], 'lines': ls})
    return out, matched


def main():
    rng = np.random.default_rng(SEED); prng = random.Random(SEED)
    pages = load()
    nl = sum(len(p['lines']) for p in pages); ni = sum(ln['interrupt'] for p in pages for ln in p['lines'])
    ntok = sum(len(ln['words']) for p in pages for ln in p['lines'])
    out = {'prereg_sha256': hashlib.sha256((_HERE / 'e2_PREREG.md').read_bytes()).hexdigest(),
           'counts': {'pages': len(pages), 'lines': nl, 'lines_with_interrupt_excluded': int(ni), 'tokens': ntok}}
    log('voynich'); out['voynich'], (S, idx) = analyse(pages, rng)
    for lg in ('A', 'B'):
        out['voynich_' + lg], _ = analyse([p for p in pages if p['lang'] == lg], rng)
    log('in-line shuffles')
    vs = {k: [] for k in KINDS}
    for s in range(NSHUF):
        sp = []
        for p in pages:
            ls = []
            for ln in p['lines']:
                o = list(range(len(ln['words']))); prng.shuffle(o)
                ls.append({'words': [ln['words'][i] for i in o], 'valid': [ln['valid'][i] for i in o], 'para_start': ln['para_start'], 'interrupt': ln['interrupt']})
            sp.append({'folio': p['folio'], 'lang': p['lang'], 'lines': ls})
        T = count(sp, S, idx).sum(0)
        for ki, kn in enumerate(KINDS, start=1): vs[kn].append(rates(T, ki)['V'])
        if s % 20 == 0: log('  shuffle', s)
    out['voynich_inline_shuffle'] = {kn: {'V_mean': float(np.mean(v)), 'V_p2.5': float(np.percentile(v, 2.5)), 'V_p97.5': float(np.percentile(v, 97.5)),
                                          'share_ge_observed': float(np.mean(np.array(v) >= out['voynich'][kn]['V']))} for kn, v in vs.items()}
    import b2_longrange as b2
    for nm in ('latin', 'english', 'italian'):
        log(nm); out[nm], _ = analyse(pour(b2.load_corpus(nm, ntok), pages), rng)
    try:
        import a4_selfcitation as a4, b5_generators as g5
        P = json.load(open(_HERE / 'b5_params.json'))
        real = g5.real_pages(); skel = a4.skeleton(real)
        fol = {p['folio']: p for p in pages}; ref = [fol[r['folio']] for r in real]
        for nm, gen in (('autocopist_a4', lambda: a4.Autocopist(19).generate(skel)), ('G_b5', lambda: g5.make_G(1, **P['G']['params'])),
                        ('C_b5', lambda: g5.make_C(1, **P['C']['params']))):
            log(nm); gp, matched = adopt(gen(), ref)
            out[nm], _ = analyse(gp, rng); out[nm]['pages_with_interrupt_flags_carried'] = matched
    except Exception as e:
        out['generators_error'] = repr(e); log('generators failed', e)
    (_HERE / 'results' / 'e2.json').write_text(json.dumps(out, indent=1), encoding='utf-8')
    L = ['# e2: similarity to the word directly above', '', f"pre-registration sha256 {out['prereg_sha256']}", '', f"counts: {out['counts']}", '']
    for kn in KINDS:
        L += [f'## similar = {kn}', '', '| text | p0 adj | pR adj | pL adj | p0 k2 | p0 k3 | p0 dist | pR dist | V | 95% | pairs n0 adj |', '|---|---|---|---|---|---|---|---|---|---|---|']
        for nm, r in out.items():
            if not isinstance(r, dict) or kn not in r or 'k1' not in r[kn]: continue
            x = r[kn]; f = lambda v: '%.4f' % v
            L.append(f"| {nm} | {f(x['k1']['0'])} | {f(x['k1']['R'])} | {f(x['k1']['L'])} | {f(x['k2']['0'])} | {f(x['k3']['0'])} | {f(x['dist']['0'])} | {f(x['dist']['R'])} | {f(x['V'])} | {[round(v, 4) for v in x.get('V_ci95', [])]} | {x['k1']['n0']} |")
        s = out['voynich_inline_shuffle'][kn]
        L += ['', f"in-line shuffle of Voynich: V mean {s['V_mean']:.4f}, 2.5-97.5% [{s['V_p2.5']:.4f}, {s['V_p97.5']:.4f}], share >= observed {s['share_ge_observed']:.3f}", '']
    (_HERE / 'results' / 'e2.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
