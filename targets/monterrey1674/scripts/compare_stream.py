"""Align two readers' cipher TSVs as whole token streams (line numbering may differ) and list disputes in the same
format as compare.py, located by reader A's image/side/line/position (B's line given in the last column).
Usage: python3 -I compare_stream.py A.tsv B.tsv OUT.tsv"""
import sys, difflib, re
def load(p):
    out = []
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or l.startswith('#'): continue
        g = [t for t in re.findall(r'\{[^}]*\}|\S+', f[3]) if not t.startswith('{')]
        for i, t in enumerate(g): out.append((t, f[0], f[1], int(f[2]), i))
    return out
def n(t): return t.replace('?', '')
A, B = load(sys.argv[1]), load(sys.argv[2])
sm = difflib.SequenceMatcher(None, [n(x[0]) for x in A], [n(x[0]) for x in B], autojunk=False)
out = open(sys.argv[3], 'w'); agree = tot = 0
out.write('img\tside\tline\tposA\tA\tB\tkind\tB_line\n')
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal':
        agree += i2 - i1; tot += i2 - i1
        for i in range(i1, i2):
            a, b = A[i], B[j1 + i - i1]
            if '?' in a[0] or '?' in b[0]:
                out.write(f'{a[1]}\t{a[2]}\t{a[3]}\t{a[4]}\t{a[0]}\t{b[0]}\tdoubt\t{b[1]}{b[2]}{b[3]}\n')
        continue
    tot += max(i2 - i1, j2 - j1)
    # split a multi-line A span by A's lines
    span = A[i1:i2]; bs = ' '.join(x[0] for x in B[j1:j2]); bl = f'{B[j1][1]}{B[j1][2]}{B[j1][3]}' if j2 > j1 else ''
    if not span:
        p = A[i1] if i1 < len(A) else A[-1]
        pos = p[4] if i1 < len(A) else p[4] + 1
        out.write(f'{p[1]}\t{p[2]}\t{p[3]}\t{pos}\t\t{bs}\tinsert\t{bl}\n'); continue
    lines = {}
    for x in span: lines.setdefault((x[1], x[2], x[3]), []).append(x)
    first = True
    for k, xs in lines.items():
        out.write(f'{k[0]}\t{k[1]}\t{k[2]}\t{xs[0][4]}\t{" ".join(x[0] for x in xs)}\t{bs if first else ""}\t{op}\t{bl}\n'); first = False
print(f'agree {agree} of {tot} = {agree/max(tot,1):.3f}; A {len(A)} B {len(B)}')
