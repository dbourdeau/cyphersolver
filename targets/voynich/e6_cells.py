"""e6_cells.py -- same plant drawn twice: the cell label of the pharmaceutical drawing against the herbal page's text.
e6_PREREG.md.   usage: PYTHONUTF8=1 python e6_cells.py   (writes results/e6.json)
"""
import re, sys, json, random, hashlib, collections, pathlib
H = pathlib.Path(__file__).parent; sys.path.insert(0, str(H))
import e1_labels as e1


def load():
    meta = {}; text = collections.defaultdict(list); rows = collections.defaultdict(list); same = []; cur = None; open_row = False
    for raw in e1.SRC.read_text(encoding='utf-8', errors='replace').splitlines():
        if raw.startswith('#'):
            m = re.search(r'Same plant as (f\d+[rv]\d?)\[(\d+),(\d+)\]\s*(\?)?', raw)
            if m and cur: same.append((cur, m.group(1), int(m.group(2)), int(m.group(3)), bool(m.group(4))))
            continue
        if not raw.strip(): continue
        m = re.match(r'<(f\d+[rv]\d?|[a-z]\w*)>\s*<!([^>]*)>', raw)
        if m and '.' not in m.group(1):
            cur = m.group(1); meta[cur] = dict(re.findall(r'\$(\w)=(\w+)', m.group(2))); open_row = False; continue
        m = re.match(r'<(f\d+[rv]\d?|\w+)\.(\d+),([@+*=&~/])([A-Za-z])(\w*)>\s*(.*)$', raw)
        if not m: continue
        folio, ln, tag, lt, sub, t = m.groups(); ws = e1.clean(t)
        if lt == 'L':
            if not open_row: rows[folio].append([]); open_row = True
            rows[folio][-1].append((lt + sub, ws))
        else:
            open_row = False
            if lt == 'P': text[folio] += ws
    return meta, text, rows, same


def hit(words, txt, near):
    S = set(txt)
    return any((w in S) if not near else any(e1.lev1(w, t) for t in S) for w in words)


def main():
    meta, text, rows, same = load(); rng = random.Random(1)
    herbal = [f for f in meta if meta[f].get('I') == 'H' and text[f]]
    R = {'prereg_sha256': hashlib.sha256(open(H / 'e6_PREREG.md', 'rb').read()).hexdigest(), 'pairs': [], 'rules': {}}
    cells = {'primary': [], 'secondary': [], 'row': []}
    for hp, pp, r, c, unsure in same:
        rr = rows.get(pp, []); rec = {'herbal': hp, 'pharma': pp, 'cell': [r, c], 'uncertain': unsure}
        row = rr[r - 1] if r <= len(rr) else None
        lf = [ws for t, ws in row if t == 'Lf'] if row else []
        al = [ws for t, ws in row] if row else []
        rec['primary'] = lf[c - 1] if c <= len(lf) else None
        rec['secondary'] = al[c - 1] if c <= len(al) else None
        rec['row'] = [w for ws in al for w in ws] or None
        R['pairs'].append(rec)
        for k in cells:
            if rec[k]: cells[k].append((hp, rec[k]))
    for k, lst in cells.items():
        out = {'mapped': len(lst)}
        for near in (False, True):
            obs = 0; rates = []
            for hp, ws in lst:
                obs += hit(ws, text[hp], near)
                pool = [f for f in herbal if f != hp and meta[f].get('L') == meta[hp].get('L') and meta[f].get('H') == meta[hp].get('H')]
                rates.append(sum(hit(ws, text[f], near) for f in pool) / len(pool) if pool else 0.0)
            sims = [sum(rng.random() < p for p in rates) for _ in range(100000)]
            out['ld1' if near else 'exact'] = {'hits': obs, 'expected': round(sum(rates), 3), 'p': sum(s >= obs for s in sims) / len(sims)}
        R['rules'][k] = out
    json.dump(R, open(H / 'results' / 'e6.json', 'w'), indent=1)
    print(json.dumps(R, indent=1))


if __name__ == '__main__':
    main()
