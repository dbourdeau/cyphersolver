"""Compare reader U (pivot) and lead reader L for the C9 held-out, page by page (SETTLE_RULE_0617.md normalisation).
Usage: python3 -I compare_0617.py U.tsv L.tsv OUT.tsv"""
import re, sys, difflib
FL = {'#open','#sbar','#endmark','#crossloop','#knot','#wave','#Abar'}
def nm(t):
    t = t.replace('?', '').replace('^', '')
    i = t.startswith('\\') and t.endswith('/'); u = t[1:-1] if i else t
    u = {'j': 'f', 'to': '10', 'b': '6', '#paren': 'l', '(': 'l', '2d': 'id', 'ld': 'id', '~e': '#cbar'}.get(u, u)
    if u in FL: u = '#sbar'
    return '\\' + u + '/' if i else u
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or not f[2].isdigit(): continue
        for i, t in enumerate(x for x in re.findall(r'\{[^}]*\}|\S+', f[3]) if not x.startswith('{') and x.replace('?', '') not in (',', '.', ':', ';', '')):
            d.setdefault(re.search(r'(\d+)$', f[0]).group(1).lstrip('0') + f[1], []).append((int(f[2]), i + 1, t))
    return d
U, L = load(sys.argv[1]), load(sys.argv[2])
out = []; same = tot = 0
for pg in sorted(set(U) | set(L)):
    a, b = U.get(pg, []), L.get(pg, [])
    sm = difflib.SequenceMatcher(None, [nm(x[2]) for x in a], [nm(x[2]) for x in b], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': same += i2 - i1; tot += i2 - i1; continue
        tot += max(i2 - i1, j2 - j1)
        ln, pos = (a[i1][0], a[i1][1]) if i1 < len(a) else (a[-1][0], a[-1][1] + 1)
        out.append(f'{pg}\t{ln}\t{pos}\t{" ".join(x[2] for x in a[i1:i2]) or "-"}\t{" ".join(x[2] for x in b[j1:j2]) or "-"}\t{b[j1][0] if j1 < len(b) else "-"}')
open(sys.argv[3], 'w').write('page\tline(U)\tpos(U)\tU\tL\tline(L)\n' + '\n'.join(out) + '\n')
print(f'{same} of {tot} positions identical; {len(out)} differing places')
