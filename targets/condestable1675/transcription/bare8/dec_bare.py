"""dec_bare.py KEY.tsv SETTLED.tsv -> decode for reading: each manuscript line, groups and key values under them;
[g] = group not in key; [a|b] = two readings kept with different values; '_' null; clear text in braces kept."""
import sys, re
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), '..', 'recount'))
from judge import load_key, prep, val_of
key = load_key(sys.argv[1]); n = k = 0
for l in open(sys.argv[2], encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) < 4 or not f[2].isdigit(): continue
    im = re.search(r'(\d+)$', f[0]).group(1).lstrip('0')
    out = []
    for t in re.findall(r'\{[^}]*\}|\[cancelled\]|\S+', f[3]):
        if t.startswith('{') or t == '[cancelled]': out.append(t); continue
        p = prep(t)
        if p is None: continue
        n += 1; v = val_of(key, p)
        if v is None: out.append(f'[{p}]')
        else: k += 1; out.append(v or '_')
    print(f'{im}{f[1]}{int(f[2]):02d} ' + ' '.join(out))
print(f'# groups {n}, with a value {k} ({k / max(n, 1):.2f})')
