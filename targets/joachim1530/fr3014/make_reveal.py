"""Write docs/reveal/joachim1530.json: the last line of f. 80r and the first two of f. 80v, sign by sign."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import decode
key = json.loads((H / 'key.json').read_text(encoding='utf-8'))
L = decode.load()
fix = {(e['line'], e['word']): e for e in key['emendations']}
SHOW = {'Q1': 'Q¹', 'Q4': 'Q⁴', 'S2': 'S²', 'S8': 'S⁸'}
toks = []
for k in ('R7', 'V1', 'V2'):
    for wi, w in enumerate(L[k], 1):
        e = fix.get((k, wi))
        at = next(i for i, (a, b) in enumerate(zip(e['key_gives'], e['read'])) if a != b) if e else None
        pos, first = 0, True
        for q in w.split():
            if q == ',':
                continue
            c = key['codes'].get(q)
            v = '[' + c['meaning'] + ']' if c else key['alphabet'][q]
            cls = 'unc' if c and c['grade'] == 'M' else ''
            if e and not c and pos <= at < pos + len(v):
                v, cls = e['read'][at], 'unc'
            pos += 0 if c else len(key['alphabet'][q])
            d = {'g': SHOW.get(q, q), 'p': v, 'cls': cls}
            if first:
                d['w'], first = 1, False
            toks.append(d)
out = H.parents[2] / 'docs' / 'reveal' / 'joachim1530.json'
out.write_text(json.dumps(dict(
    slug='joachim1530', anchor='reading', title='What Wolsey says in secret',
    caption='The last line of f. 80r and the first two of f. 80v. The letter d marks a dot above the sign. Amber marks a letter changed by hand or a sign read by the sense.',
    unit='sign', key_note='Recovered here; no key of the time survives.', tokens=toks), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(''.join((' ' if d.get('w') else '') + d['p'] for d in toks))
