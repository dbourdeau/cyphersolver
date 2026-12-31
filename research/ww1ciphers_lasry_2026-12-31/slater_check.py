"""Check the 30 Slater cables: with targets/hill1893's index, plain rank - code rank must be one constant per cable."""
import json, re, collections, difflib
from pathlib import Path
from measure import R, groups, H, ROOT
T = ROOT / 'targets/hill1893'
v = json.loads((T / 'slater1890_index.json').read_text(encoding='utf-8')); v.update(json.loads((T / 'slater1890_patch.json').read_text(encoding='utf-8')))
rank = {}
for i in sorted(map(int, v)):
    for w in ([v[str(i)]] if isinstance(v[str(i)], str) else v[str(i)]): rank.setdefault(re.sub('[^a-z]', '', w.lower()), i)
def rk(w):
    w = re.sub('[^a-z]', '', w.lower()); return rank.get(w)
out = {}
for r in R:
    if 'hill1893' not in r['targets'] or not r['type'].startswith('New'): continue
    d = []; miss = 0
    for g in groups(r['record']):
        c, p = g['group'], g['reading']
        if g.get('note') == 'en clair' or re.sub(r'\W', '', c).lower() == re.sub(r'\W', '', p).lower() or not re.search('[a-zA-Z]{3}', c) or not re.search('[a-zA-Z]', p): continue
        a, b = rk(c), rk(p)
        if a is None or b is None: miss += 1; d.append((c, p, None)); continue
        d.append((c, p, (b - a) % 25000))
    k = collections.Counter(x[2] for x in d if x[2] is not None)
    # the index is rebuilt: allow +-3 places round the modal shift
    top = max(k, key=lambda s: sum(n for t, n in k.items() if min((t - s) % 25000, (s - t) % 25000) <= 3), default=None)
    ok = sum(n for t, n in k.items() if top is not None and min((t - top) % 25000, (top - t) % 25000) <= 3)
    off = [x for x in d if x[2] is not None and min((x[2] - top) % 25000, (top - x[2]) % 25000) > 3]
    out[r['id']] = dict(ww1=r['ww1'][0], title=r['title'], key=r['key'], words=len(d), shift=top if top is None or top < 12500 else top - 25000, agree=ok, not_in_index=miss, off=off)
(H / 'slater_check.json').write_text(json.dumps(out, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n')
if __name__ == '__main__':
    for k, d in out.items(): print(k, d['ww1'], re.sub(r'.*key number', 'key', d['key'])[:22], 'shift', d['shift'], f"{d['agree']}/{d['words']}", 'noidx', d['not_in_index'], d['off'][:4], '|', d['title'][:70])
