"""Match each 'fuller reading' request to a document of its target (profile.json documents[].id) -> matched.json."""
import json, re
from pathlib import Path
H = Path(__file__).parent; ROOT = H.parents[1]
R = json.loads((H / 'records.json').read_text(encoding='utf-8'))
def norm(s): return re.sub(r'[^0-9a-z]', '', s.lower())
out = {}
for r in R:
    if not r['type'].startswith('Mark'): continue
    blob = ' '.join([r['now'], r['change'], r['evidence'], r['details']])
    best = []
    for t in r['targets']:
        p = json.loads((ROOT / 'targets' / t / 'profile.json').read_text(encoding='utf-8'))
        ids = [d.get('id') for d in p.get('documents', []) if d.get('id')]
        hit = []
        for i in ids:
            m = re.search(r'(?<![\w-])' + re.escape(i) + r'(?![\w-])', blob)
            c = re.fullmatch(r'cat(\d+)', i) or re.search(r'cat(\d+)$', i)
            if m: hit.append((m.start(), i))
            elif c and int(c.group(1)) in r['catalogue']: hit.append((9999, i))
            elif i.isdigit() and int(i) in r['catalogue']: hit.append((9998, i))
        hit = [i for _, i in sorted(hit)]
        if not hit and len(ids) == 1: hit = ids
        best.append((t, hit, len(ids)))
    out[r['id']] = best
(H / 'matched.json').write_text(json.dumps(out, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n')
if __name__ == '__main__':
    for k, v in out.items():
        if len(v) != 1 or len(v[0][1]) != 1: print(k, v)
