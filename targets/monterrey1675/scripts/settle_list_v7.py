"""List the differences between reader X (pivot) and reader L for the 31 Jul 1675 cipher, with their lines."""
import re, difflib, sys
def stream(p):
    out = []
    for l in open(p):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4: continue
        if f[0] == '71' and f[1] == 'R' and int(f[2]) > 2: continue
        for i, t in enumerate(t for t in re.findall(r'\{[^}]*\}|\S+', f[3]) if not t.startswith('{') and t != '.'):
            out.append((f[0] + f[1] + f[2], i, t))
    return out
X = stream(sys.argv[1]); L = stream(sys.argv[2])
a = [t.rstrip('?') for _, _, t in X]; b = [t.rstrip('?') for _, _, t in L]
n = 0
print('n\tline\tpos\tX\tL\top')
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op == 'equal': continue
    n += 1
    ln = X[i1][0] if i1 < len(X) else X[-1][0]; ps = X[i1][1] if i1 < len(X) else ''
    print(f"{n}\t{ln}\t{ps}\t{' '.join(t for _, _, t in X[i1:i2])}\t{' '.join(t for _, _, t in L[j1:j2])}\t{op}")
