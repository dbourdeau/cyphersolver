"""Compare reader Y (pivot) and lead reader L on the Constable 10 Apr 1675 cipher, group by group (difflib per line; L's f. 183r line
numbers are Y's - 1 because Y counted a mark above the heading on f. 183r as line 1). Doubt marks and commas ignored.
Usage: python3 -I compare_0703.py Y.tsv L.tsv OUT.tsv"""
import re, sys, difflib
def load(p, shift):
    d = {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        k = (f[0] + f[1], int(f[2]) + (shift if f[0] == '186' else 0))
        d[k] = [t for t in re.findall(r'\{[^}]*\}|\S+', f[3]) if not t.startswith('{') and t not in (',', '.')]
    return d
Y, L = load(sys.argv[1], 0), load(sys.argv[2], 1)
norm = lambda t: t.replace('?', '')
out = []; same = tot = 0
for k in sorted(set(Y) | set(L), key=lambda k: (k[0], k[1])):
    a, b = Y.get(k, []), L.get(k, [])
    if not a and not b: continue
    sm = difflib.SequenceMatcher(None, [norm(x) for x in a], [norm(x) for x in b], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': same += i2 - i1; tot += i2 - i1; continue
        tot += max(i2 - i1, j2 - j1)
        out.append(f'{k[0]}\t{k[1]}\t{i1+1}\t{" ".join(a[i1:i2]) or "-"}\t{" ".join(b[j1:j2]) or "-"}')
open(sys.argv[3], 'w').write('page\tline(Y)\tpos(Y)\tY\tL\n' + '\n'.join(out) + '\n')
print(f'{same} of {tot} positions identical; {len(out)} differing places')
