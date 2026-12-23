"""Compare reader Z (pivot) and lead reader L on a cipher, group by group (difflib per line, lines matched by page+line).
Doubt marks, commas and full stops ignored. Usage: python3 -I compare_0410.py Z.tsv L.tsv OUT.tsv"""
import re, sys, difflib
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or not f[2].isdigit(): continue
        d[(f[0] + f[1], int(f[2]))] = [t for t in re.findall(r'\{[^}]*\}|\S+', f[3]) if not t.startswith('{') and t not in (',', '.')]
    return d
Z, L = load(sys.argv[1]), load(sys.argv[2])
norm = lambda t: t.replace('?', '')
out = []; same = tot = 0
for k in sorted(set(Z) | set(L)):
    a, b = Z.get(k, []), L.get(k, [])
    if not a and not b: continue
    sm = difflib.SequenceMatcher(None, [norm(x) for x in a], [norm(x) for x in b], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': same += i2 - i1; tot += i2 - i1; continue
        tot += max(i2 - i1, j2 - j1)
        out.append(f'{k[0]}\t{k[1]}\t{i1+1}\t{" ".join(a[i1:i2]) or "-"}\t{" ".join(b[j1:j2]) or "-"}')
open(sys.argv[3], 'w').write('page\tline\tpos(Z)\tZ\tL\n' + '\n'.join(out) + '\n')
print(f'{same} of {tot} positions identical; {len(out)} differing places')
