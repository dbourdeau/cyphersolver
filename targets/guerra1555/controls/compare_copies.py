#!/usr/bin/env python3
"""Compares transcription.txt with the blind copies, line by line, sign by sign. python controls/compare_copies.py (from the folder). Standard library only."""
import difflib, re
from pathlib import Path
H = Path(__file__).resolve().parent


def load(ps):
    d = {}
    for p in ps:
        for l in p.read_text(encoding='utf-8-sig').splitlines():
            l = re.sub(r'\{[^}]*\}', ' ', l).strip()
            if re.match(r'\d\.\d\d', l):
                a, *t = l.split()
                d[a.rstrip(':')] = [x.replace('S', 's').replace('W', 'w') for x in t if x not in ('/', '/.')]  # S and W of SHAPES.txt are s and w
    return d


MARK = re.compile(r"(?<=[A-Za-z0-9+])[',.bv]+$")
A = load([H.parent / 'transcription.txt'])
B = load(sorted(H.glob('blind_copy_p*.txt')))
n = same = base = ymark = 0
out = []
for a in A:
    x, y = A[a], B.get(a, [])
    n += len(x)
    for op, i, j, k, l in difflib.SequenceMatcher(None, [MARK.sub('', t) for t in x], [MARK.sub('', t) for t in y], autojunk=False).get_opcodes():
        if op == 'equal':
            for s, t in zip(x[i:j], y[k:l]):
                base += 1
                if s == t:
                    same += 1
                elif {s, t} == {'y.', 'y,'}:
                    ymark += 1
                else:
                    out.append(f'{a}  {s} : {t}')
        else:
            out.append(f"{a}  {' '.join(x[i:j]) or '-'} : {' '.join(y[k:l]) or '-'}   (other sign)")
msg = (f"{n} signs in transcription.txt, {sum(map(len, B.values()))} in the blind copies. Identical {same} ({same / n:.1%}); same sign, marks aside, {base} ({base / n:.1%}).\n"
       f"y with its point read below in one copy and at the right in the other: {ymark}.\nAll other differences (transcription : blind copy):\n" + '\n'.join(out))
(H / 'COPIES.txt').write_text(msg + '\n', encoding='utf-8', newline='\n')
print(msg)
