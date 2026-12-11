"""aligned.py KEY.tsv A.tsv B.tsv OUT.tsv: per cipher group: line, A token, B token, value of each under KEY
(prep as prep_tokens; '[x]' = code not in key; '' = null). Pivot = A."""
import sys, re, difflib
key = {}
for l in open(sys.argv[1]):
    if l.strip() and not l.startswith('#'):
        c, v = (l.rstrip('\n').split('\t') + [''])[:2]; key[c] = v
import os
NAMES = {'j': 'f', '#obar': '#theta', 'z': '~z', '#neq': '+'}
if os.environ.get('SYSTEM') == 'C':  # the Constable keeps plain z
    NAMES.pop('z'); NAMES.pop('#neq')
def prep(t):
    t = t.replace('?', '') if t != '??' else t
    if t in ('.', ',', '|', '(', ')', '=', '-'): return None
    if t in ('[lost]', '??', ''): return '?'
    t = t.replace('^', ''); s = t.lstrip('~'); t = t[:len(t)-len(s)] + NAMES.get(s, s)
    if t == '~~z': t = '~z'
    return t.replace('#', 'sg_')
def val(t):
    if t is None or t == '': return ''
    if t == '?': return '?'
    return key[t] if t in key and key[t] else ('_' if t in key else f'[{t}]')
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or l.startswith('#'): continue
        g = [prep(t) for t in re.findall(r'\{[^}]*\}|\S+', f[3]) if not t.startswith('{')]
        d[(f[0], f[1], int(f[2]))] = [x for x in g if x]
    return d
A, B = load(sys.argv[2]), load(sys.argv[3]); out = open(sys.argv[4], 'w')
out.write('line\tA\tB\tvalA\tvalB\tflag\n')
for k in sorted(set(A) | set(B)):
    a, b = A.get(k, []), B.get(k, []); tag = f'{k[0]}{k[1]}{k[2]:02d}'
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        n = max(i2 - i1, j2 - j1)
        for x in range(n):
            ta = a[i1 + x] if i1 + x < i2 else ''; tb = b[j1 + x] if j1 + x < j2 else ''
            out.write(f'{tag}\t{ta}\t{tb}\t{val(ta)}\t{val(tb)}\t{"" if op == "equal" else "disp"}\n')
