"""Build the checked key with a source column.
Usage: python3 -I build_key_v2.py frozen.tsv full_v1.tsv corrections.tsv grades.tsv out.tsv"""
import sys
def load(p, cols=2):
    d = {}
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        f = l.rstrip('\n').split('\t'); d[f[0]] = f[1:]
    return d
froz, full, corr, grades = (load(p) for p in sys.argv[1:5])
rows = {}
for g, (v, *_) in full.items():
    if g in froz:
        src = 'aug1775-p1-7' if froz[g][0] == v else 'aug1775-p1-7, revised after freeze (old ' + froz[g][0] + ')'
    else:
        src = 'pairs-after-freeze'
    if g in corr:
        old, new, ev = corr[g]
        v = new; src = 'checker-correction (was ' + old + '): ' + ev
    rows[g] = (v, src)
for g, (v, grade, n, note) in grades.items():
    assert g not in rows, g
    rows[g] = (v, 'inferred-' + grade + ': ' + note)
def k(g):
    import re
    return int(re.sub(r'\D', '', g) or 0)
with open(sys.argv[5], 'w', encoding='utf-8') as fo:
    fo.write('# group\tvalue\tsource\n')
    for g in sorted(rows, key=k): fo.write(f'{g}\t{rows[g][0]}\t{rows[g][1]}\n')
from collections import Counter
print(Counter(s.split(' ')[0].split(':')[0].rstrip(',') for v, s in rows.values()))
