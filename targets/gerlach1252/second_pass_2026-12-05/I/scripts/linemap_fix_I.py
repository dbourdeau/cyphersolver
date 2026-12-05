"""linemap_fix_I.py: map detected peaks (tmp/linemap.json, linemap_I.py) to BLIND lines, from the overview previews
(tmp/pv_<scan>.jpg) -> linemap_I.json {scan: {page, x0, x1, lines: {L01: y, ...}}}.
Fixes by hand: 0074 (p.81) last peak 4427 is the bottom frame rule, dropped; 0075 (p.82) peak 2636 is in the bird picture,
dropped, and L21 merged with the bottom rule (peak 4448) set at 4420; 0079 (p.86) peaks 3691, 3794 in the picture dropped;
0080 (p.87) peaks 1707, 1914, 2143, 2345 in the picture dropped; 0082 (p.89) peaks 1952, 2158 in the picture dropped.
x1 on rectos: the right text rule + 140 (the page edge column beyond it is not text)."""
import json, collections
W = '/home/claude/gsp/I'
M = json.load(open(f'{W}/tmp/linemap.json'))
n = collections.Counter(l.split('\t')[0] for l in open(f'{W}/first_pass/BLIND.tsv').readlines()[1:] if l.strip())
DROP = {'0074': [4427], '0075': [2636, 4448], '0079': [3691, 3794], '0080': [1707, 1914, 2143, 2345], '0082': [1952, 2158]}
ADD = {'0075': [4420]}
out = {}
for s, m in M.items():
    c = [y for y in m['centres'] if not any(abs(y - d) < 6 for d in DROP.get(s, []))] + ADD.get(s, [])
    c.sort()
    assert len(c) == n[m['page']], (s, len(c), n[m['page']])
    out[s] = dict(page=m['page'], x0=m['x0'], x1=m['x1'], lines={f'L{i+1:02d}': y for i, y in enumerate(c)})
    print(s, m['page'], len(c), m['x0'], m['x1'])
json.dump(out, open(f'{W}/linemap_I.json', 'w'), indent=0)
