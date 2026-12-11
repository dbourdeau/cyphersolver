"""Align two readers' cipher TSVs line by line (same image/side/line keys) and list disputes.
Usage: python3 -I compare.py A.tsv B.tsv OUT.tsv"""
import sys, difflib, re
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        l = l.rstrip('\n')
        if not l.strip() or l.startswith('#'): continue
        f = l.split('\t')
        if len(f) < 4: continue
        body = re.sub(r'\{[^}]*\}', ' ', f[3])
        d[(f[0], f[1], int(f[2]))] = body.split()
    return d
def n(t): return t.replace('?', '')
A, B = load(sys.argv[1]), load(sys.argv[2])
keys = sorted(set(A) | set(B), key=lambda k: (k[0], k[1], k[2]))
out = open(sys.argv[3], 'w'); agree = tot = 0
out.write('img\tside\tline\tposA\tA\tB\tkind\n')
for k in keys:
    a, b = A.get(k, []), B.get(k, [])
    sm = difflib.SequenceMatcher(None, [n(x) for x in a], [n(x) for x in b], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            agree += i2 - i1; tot += i2 - i1
            for i in range(i1, i2):
                if '?' in a[i] or '?' in b[j1 + i - i1]:
                    out.write(f'{k[0]}\t{k[1]}\t{k[2]}\t{i}\t{a[i]}\t{b[j1+i-i1]}\tdoubt\n')
        else:
            tot += max(i2 - i1, j2 - j1)
            out.write(f'{k[0]}\t{k[1]}\t{k[2]}\t{i1}\t{" ".join(a[i1:i2])}\t{" ".join(b[j1:j2])}\t{op}\n')
print(f'agree {agree} of {tot} = {agree/tot:.3f}; A {sum(map(len,A.values()))} B {sum(map(len,B.values()))}')
