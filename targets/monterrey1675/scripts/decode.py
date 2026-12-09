"""decode.py KEY.tsv SETTLED.tsv [DISPUTES.tsv] -> draft decode: value per group; [code] = not in key; '_' null;
groups the two readers disputed are marked with '*'. Clear text kept in braces."""
import sys, re
sys.path.insert(0, sys.argv[0].rsplit('/',1)[0])
key = {}
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    c, v = (l.rstrip('\n').split('\t') + [''])[:2]; key[c] = v
disp = set()
if len(sys.argv) > 3:
    for l in list(open(sys.argv[3]))[1:]:
        f = l.rstrip('\n').split('\t')
        if f[6] != 'doubt': disp.add((f[0], f[1], f[2]))
def prep(t):
    if t in ('.', ',', '=', '-'): return None
    t = t.replace('?', '') if t != '??' else t
    if t in ('[lost]', '??', ''): return '?'
    if t == '0': t = 'o'
    return t.replace('#', 'sg_')
n = known = 0; out = []
for l in open(sys.argv[2]):
    f = l.rstrip('\n').split('\t')
    if len(f) < 4: continue
    seg = []
    for t in re.findall(r'\{[^}]*\}|\S+', f[3]):
        if t.startswith('{'): seg.append(t); continue
        p = prep(t)
        if p is None: continue
        n += 1
        if p in key:
            known += 1; seg.append(key[p] or '_')
        else: seg.append(f'[{p}]')
    mark = '*' if (f[0], f[1], f[2]) in disp else ' '
    out.append(f'{f[0]}{f[1]}{int(f[2]):02d}{mark} ' + ' '.join(seg))
print('\n'.join(out)); print(f'# groups {n}, in key {known} ({known/max(n,1):.2f})')
