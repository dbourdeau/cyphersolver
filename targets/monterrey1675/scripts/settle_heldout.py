"""Settle two blind readings: reader A is the pivot; naming map; marks above dropped; image decisions from a TSV.
Usage: python3 -I settle.py A.tsv DECISIONS.tsv OUT.tsv
DECISIONS.tsv: img side line index A_token new_token(s) reason   (index = position in A's line after braces removed;
new '-' deletes)."""
import sys, re
import os, json
NAMES = {'j': 'f', '#obar': '#theta', '|': '.'}
NAMES.update(json.loads(os.environ.get('EXTRA_NAMES', '{}')))
def canon(t):
    if t.startswith('{'): return t
    t = t.replace('?', '') if t != '??' else t
    t = t.replace('^', '')
    s = t.lstrip('~'); pre = t[:len(t)-len(s)]
    return pre + NAMES.get(s, s)
dec = {}
for l in open(sys.argv[2], encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    f = l.rstrip('\n').split('\t')
    dec[(f[0], f[1], int(f[2]), int(f[3]))] = (f[4], f[5])
out = open(sys.argv[3], 'w', encoding='utf-8'); used = 0
for l in open(sys.argv[1], encoding='utf-8'):
    l = l.rstrip('\n')
    if not l.strip() or l.startswith('#'): continue
    f = l.split('\t')
    if len(f) < 4: continue
    toks = re.findall(r'\{[^}]*\}|\S+', f[3]); res = []; i = 0
    for t in toks:
        if t.startswith('{'): res.append(t); continue
        k = (f[0], f[1], int(f[2]), i)
        if k in dec:
            a, new = dec[k]; used += 1
            assert a == t, (k, a, t)
            if new != '-': res.extend(new.split())
        else:
            res.append(canon(t))
        i += 1
    out.write('\t'.join(f[:3] + [' '.join(res)]) + '\n')
print('decisions applied', used, 'of', len(dec), file=sys.stderr)
