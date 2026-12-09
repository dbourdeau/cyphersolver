"""Merge two blind transcriptions into a settled one: where the two readers agree on the digits (ignoring '?'),
keep that reading; where they differ, take the value from the settlement table (read on the image by the lead agent).
Usage: python3 -I settle.py A.txt B.txt settlements.tsv out.txt header"""
import sys, difflib, re
def load(p):
    rows = []
    for line in open(p, encoding='utf-8'):
        s = line.rstrip('\n')
        if not s.strip() or s.startswith('#'): continue
        if s.startswith('CLEAR'): rows.append(('CLEAR', s)); continue
        body = s.split('  #')[0].split()
        rows.append((body[0], body[1:]))
    return rows
A, B = load(sys.argv[1]), dict((l, g) for l, g in load(sys.argv[2]) if l != 'CLEAR')
sett = {}
for line in open(sys.argv[3]):
    if line.strip() and not line.startswith('#'):
        lab, a, val = line.rstrip('\n').split('\t')[:3]; sett[(lab, a)] = val
bare = lambda g: g.split('{')[0].split('_')[0].replace('?', '')
out = ['# ' + h for h in sys.argv[5].split('|')]
unresolved = []
for lab, g in A:
    if lab == 'CLEAR': out.append(g); continue
    gb = B.get(lab, [])
    a2, b2 = [bare(x) for x in g], [bare(x) for x in gb]
    res = list(g)
    sm = difflib.SequenceMatcher(a=a2, b=b2, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            for i in range(i1, i2): res[i] = g[i].replace('?', '')
        else:
            for i in range(i1, i2):
                key = (lab, a2[i])
                if key in sett: res[i] = sett[key]
                else: unresolved.append((lab, g[i], gb[j1:j2]))
    out.append(lab + ' ' + ' '.join(res))
open(sys.argv[4], 'w').write('\n'.join(out) + '\n')
print('unresolved', unresolved)
