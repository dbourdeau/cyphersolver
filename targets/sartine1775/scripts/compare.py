"""Compare two transcriptions line by line (labels must match). Usage: python3 -I compare.py A.txt B.txt"""
import sys, difflib
def load(p):
    d = {}
    for line in open(p, encoding='utf-8'):
        line = line.split('  #')[0].rstrip()
        if not line or line.startswith('#') or line.startswith('CLEAR'): continue
        parts = line.split()
        d[parts[0]] = [g.split('{')[0] for g in parts[1:]]
    return d
A, B = load(sys.argv[1]), load(sys.argv[2])
tot = agree = 0
for lab in sorted(set(A) | set(B), key=lambda s: (s.split('.')[0], int(s.split('.')[1]) if s.split('.')[1].isdigit() else 0)):
    a, b = [x.split('_')[0] for x in A.get(lab, [])], [x.split('_')[0] for x in B.get(lab, [])]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': agree += i2 - i1; tot += i2 - i1
        else:
            tot += max(i2 - i1, j2 - j1); print(f'{lab}: A {a[i1:i2]}  B {b[j1:j2]}')
print(f'agreement {agree}/{tot} = {agree/tot:.3f}')
