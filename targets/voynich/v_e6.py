"""v_e6.py -- independent check of e6 (e6_PREREG.md, e6_cells.py, results/e6.json).

Own parser, own cleaning, own edit-distance, exact Poisson-binomial p instead of simulation.
Imports nothing from the project.   usage: PYTHONUTF8=1 python v_e6.py   (writes results/v_e6.json)
"""
import re, json, pathlib, collections

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / 'data' / 'ZL3b-n.txt'


def words_of(text, comma_breaks=True):
    """word list of one locus; a word with any unread glyph is dropped, as in e1_labels.clean."""
    t = re.sub(r'<![^>]*>', '', text)            # inline comments
    t = t.replace('<->', '.')                     # drawing intrusion = word break
    t = re.sub(r'<[^>]*>', '', t)                 # <%> <$> etc.
    t = re.sub(r'\[([^\]:]*):[^\]]*\]', r'\1', t)  # alternative readings: first
    t = t.replace('{', '').replace('}', '')
    t = t.replace(',', '.' if comma_breaks else '')
    return [w for w in t.split('.') if w and re.fullmatch(r'[A-Za-z]+', w)]


def lev(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def parse(comma_breaks=True):
    meta = {}; text = collections.defaultdict(list); loci = collections.defaultdict(list); same = []; cur = None
    for n, raw in enumerate(SRC.read_text(encoding='utf-8', errors='replace').splitlines(), 1):
        if raw.startswith('#'):
            m = re.search(r'Same plant as (f\d+[rv]\d?)\s*(?:\[(\d+),(\d+)\])?\s*(\?)?', raw)
            if m: same.append({'line': n, 'herbal': cur, 'pharma': m.group(1), 'r': int(m.group(2)) if m.group(2) else None,
                               'c': int(m.group(3)) if m.group(3) else None, 'unsure': bool(m.group(4))})
            continue
        m = re.match(r'<(f\d+[rv]\d?)>\s+<!([^>]*)>', raw)
        if m:
            cur = m.group(1); meta[cur] = dict(re.findall(r'\$(\w)=(\w+)', m.group(2))); continue
        m = re.match(r'<(f\d+[rv]\d?)\.(\d+),(.)([A-Z])(\w)>\s*(.*)$', raw)
        if not m: continue
        fo, ln, tag, lt, sub, body = m.groups()
        pid = re.match(r'\s*<!(\d+)', body)
        loci[fo].append({'n': int(ln), 'type': lt + sub, 'tag': tag, 'pet': pid.group(1) if pid else None,
                         'raw': body.strip(), 'words': words_of(body, comma_breaks)})
        if lt == 'P': text[fo] += words_of(body, comma_breaks)
    return meta, text, loci, same


def runs(loci):
    """rows = runs of consecutive label loci, broken by any non-label locus"""
    out = []; open_ = False
    for l in loci:
        if l['type'][0] == 'L':
            if not open_: out.append([]); open_ = True
            out[-1].append(l)
        else: open_ = False
    return out


def cell(loci, r, c, rule, merge_trailing=False):
    """label words of cell [r,c] under a rule, or None if the cell does not exist, [] if it exists but is unread."""
    rr = runs(loci)
    if merge_trailing and len(rr) >= 2 and all(l['type'] == 'Lf' for l in rr[-1]) and not any(l['type'] == 'Lf' for l in rr[-2]):
        rr = rr[:-2] + [rr[-2] + rr[-1]]          # a last run of plant labels listed after the last paragraph joins the row above
    if r > len(rr): return None
    row = rr[r - 1]
    if rule == 'primary': lst = [l['words'] for l in row if l['type'] == 'Lf']
    elif rule == 'secondary': lst = [l['words'] for l in row]
    elif rule == 'row': return [w for l in row for w in l['words']]
    elif rule == 'petersen':                       # c-th distinct Petersen number in the row; all loci carrying it
        ids = []
        for l in row:
            if l['pet'] is None: return None
            if l['pet'] not in ids: ids.append(l['pet'])
        if c > len(ids): return None
        return [w for l in row if l['pet'] == ids[c - 1] for w in l['words']]
    return lst[c - 1] if c <= len(lst) else None


def hit(ws, txt, near):
    S = set(txt)
    return any(w in S for w in ws) if not near else any(lev(w, t) <= 1 for w in ws for t in S)


def pb_tail(rates, k):
    """P(X >= k) for a sum of independent Bernoulli(rates)"""
    d = [1.0]
    for p in rates:
        d = [(d[i] if i < len(d) else 0) * (1 - p) + (d[i - 1] * p if i else 0) for i in range(len(d) + 1)]
    return sum(d[k:])


def test(pairs, meta, text):
    herbal = [f for f in meta if meta[f].get('I') == 'H' and text[f]]
    out = {'mapped': len(pairs), 'detail': []}
    for near in (False, True):
        obs = 0; rates = []
        for hp, ws in pairs:
            h = hit(ws, text[hp], near); obs += h
            pool = [f for f in herbal if f != hp and meta[f].get('L') == meta[hp].get('L') and meta[f].get('H') == meta[hp].get('H')]
            rate = sum(hit(ws, text[f], near) for f in pool) / len(pool) if pool else 0.0
            rates.append(rate)
            if near: out['detail'].append({'herbal': hp, 'label': ws, 'ld1_hit': bool(h), 'null_rate_ld1': round(rate, 3), 'pool': len(pool)})
        out['ld1' if near else 'exact'] = {'hits': obs, 'expected': round(sum(rates), 3), 'p': round(pb_tail(rates, obs), 4)}
    return out


def main():
    R = {}
    for cb in (True, False):
        meta, text, loci, same = parse(cb)
        key = 'comma_breaks_word' if cb else 'comma_joined'
        R[key] = {}
        cells = [s for s in same if s['r'] is not None]
        if cb:
            R['comments'] = same
            R['n_comments'] = len(same); R['n_with_cell'] = len(cells)
            R['bad_page_ids'] = [s['pharma'] for s in cells if s['pharma'] not in meta]
            R['pharma_loci'] = {p: [{'run': i + 1, 'labels': [(l['n'], l['type'], l['pet'], l['raw']) for l in run]} for i, run in enumerate(runs(loci[p]))]
                                for p in ('f102r1', 'f102r2', 'f102v1', 'f89v1', 'f89v2', 'f100r', 'f99r')}
            R['pool_sizes'] = {s['herbal']: sum(1 for f in meta if meta[f].get('I') == 'H' and text[f] and f != s['herbal'] and meta[f].get('L') == meta[s['herbal']].get('L') and meta[f].get('H') == meta[s['herbal']].get('H')) for s in cells}
        variants = {}
        for f89 in ('as_written', 'f89v1', 'f89v2'):
            for rule in ('primary', 'secondary', 'row', 'petersen'):
                for mt in (False, True):
                    pairs = []; listing = []
                    for s in cells:
                        pp = s['pharma'] if (s['pharma'] != 'f89v' or f89 == 'as_written') else f89
                        ws = cell(loci[pp], s['r'], s['c'], rule, mt) if pp in loci else None
                        listing.append({'herbal': s['herbal'], 'pharma': pp, 'cell': [s['r'], s['c']], 'label': ws})
                        if ws: pairs.append((s['herbal'], ws))
                    name = f"{rule}|f89v={f89}|trailingLf={'joined' if mt else 'own_row'}"
                    variants[name] = dict(test(pairs, meta, text), cells=listing,
                                          empty_but_existing=[x['herbal'] for x in listing if x['label'] == []])
        R[key] = variants
    json.dump(R, open(HERE / 'results' / 'v_e6.json', 'w'), indent=1)
    for key in ('comma_breaks_word', 'comma_joined'):
        print('==', key)
        for name, v in R[key].items():
            print(f"{name:55s} mapped {v['mapped']:2d}  exact {v['exact']['hits']}/{v['exact']['expected']} p {v['exact']['p']}   "
                  f"LD1 {v['ld1']['hits']}/{v['ld1']['expected']} p {v['ld1']['p']}  empty {v['empty_but_existing']}")
    print('comments', R['n_comments'], 'with cell', R['n_with_cell'], 'bad ids', R['bad_page_ids'])
    print('pools', R['pool_sizes'])
    v = R['comma_breaks_word']
    for name in ('primary|f89v=as_written|trailingLf=own_row', 'petersen|f89v=f89v2|trailingLf=joined', 'primary|f89v=f89v2|trailingLf=joined', 'row|f89v=as_written|trailingLf=own_row'):
        print('--', name)
        for c in v[name]['cells']: print('   ', c)
        for d in v[name]['detail']: print('   ', d)


if __name__ == '__main__':
    main()
