"""Compare reader V (pivot) and reader W for a bare letter, page by page (SETTLE_RULE_BARE.md normalisation).
Usage: python3 -I compare_bare.py V.tsv W.tsv OUT.tsv"""
import re, sys, difflib
FL = {'#open', '#sbar', '#ploop', '#Pflour', '#Fflour', '#crossloop', '#Abar', '#endmark'}
CB = {'#cbar', '#tbar', '~e'}
def nm(t):
    t = t.replace('?', '').replace('^', '')
    i = t.startswith('\\') and t.endswith('/'); u = t[1:-1] if i else t
    u = {'j': 'f', 'to': '10', 'b': '6', '#paren': 'l', '(': 'l', '#lpar': 'l', '2d': 'id', 'ld': 'id'}.get(u, u)
    if u in FL: u = '#sbar'
    if u in CB: u = '#cbar'
    return '\\' + u + '/' if i else u
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or not f[2].isdigit(): continue
        pg = re.search(r'(\d+)$', f[0]).group(1).lstrip('0') + f[1]
        for i, t in enumerate(x for x in re.findall(r'\{[^}]*\}|\[cancelled\]|\S+', f[3]) if not x.startswith('{') and x != '[cancelled]' and x.replace('?', '') not in (',', '.', ':', ';', '')):
            d.setdefault(pg, []).append((int(f[2]), i + 1, t))
    return d
V, W = load(sys.argv[1]), load(sys.argv[2])
out = []; same = tot = 0
for pg in sorted(set(V) | set(W)):
    a, b = V.get(pg, []), W.get(pg, [])
    sm = difflib.SequenceMatcher(None, [nm(x[2]) for x in a], [nm(x[2]) for x in b], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': same += i2 - i1; tot += i2 - i1; continue
        tot += max(i2 - i1, j2 - j1)
        ln, pos = (a[i1][0], a[i1][1]) if i1 < len(a) else (a[-1][0], a[-1][1] + 1)
        out.append(f'{pg}\t{ln}\t{pos}\t{" ".join(x[2] for x in a[i1:i2]) or "-"}\t{" ".join(x[2] for x in b[j1:j2]) or "-"}\t{b[j1][0] if j1 < len(b) else "-"}\t{b[j1][1] if j1 < len(b) else "-"}')
open(sys.argv[3], 'w').write('page\tline(V)\tpos(V)\tV\tW\tline(W)\tpos(W)\n' + '\n'.join(out) + '\n')
print(f'{same} of {tot} positions identical ({same/max(tot,1):.3f}); {len(out)} differing places')
