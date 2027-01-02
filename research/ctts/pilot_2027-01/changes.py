"""What a person (or model) changed in a pilot project: ctts/ against the untouched copy ctts_first/.

  python changes.py PROJECT_DIR [OUT.tsv]      exits with an error if a held-out band (b03, b04) changed
"""
import sys
from pathlib import Path
P = Path(sys.argv[1])
def load(d):
    N = [l.rstrip('\n').split(';')[1] for l in open(P / d / 'colors.txt', encoding='utf-8') if l.strip()]
    R = {}
    for f in sorted((P / d / 'positions').glob('*.txt')):
        R[f.stem[-13:-10]] = [(tuple(round(float(v)) for v in l.split()[:4]), N[int(float(l.split()[4]))]) for l in open(f, encoding='utf-8') if l.strip()]
    return R
a, b = load('ctts_first'), load('ctts'); out = []
for k in sorted(a):
    A = {r[0]: (i + 1, r[1]) for i, r in enumerate(a[k])}; B = dict(b.get(k, []))
    for x, (i, t) in A.items():
        if x not in B: out.append((k, i, 'deleted or resized', t, '', x))
        elif B[x] != t: out.append((k, i, 'type', t, B[x], x))
    out += [(k, '', 'added or resized', '', t, x) for x, t in B.items() if x not in A]
T = '\n'.join('\t'.join(map(str, r)) for r in out)
print(T or 'no changes')
if len(sys.argv) > 2: Path(sys.argv[2]).write_text('band\tbox\tchange\tfrom\tto\tx y w h\n' + T + '\n', encoding='utf-8')
if any(r[0] in ('b03', 'b04') for r in out): sys.exit('HELD-OUT LINES CHANGED')
