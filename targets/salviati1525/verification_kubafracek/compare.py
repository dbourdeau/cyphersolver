#!/usr/bin/env python3
"""Compare blind_transcription.txt with before_2026-12-25/transcription/f*.txt, sign by sign.
usage (from this folder): python compare.py > comparison.txt
Clear text in brackets is left out. A leading ~ (damaged) is dropped on both sides; holes count as no sign.
Alignment is by line. The one line shift is declared here: on f. 57v the first transcription gives the signature its
own line, the blind one does not, so blind line n >= 9 is line n+1 there. Set after opening the first transcription."""
import re, difflib, os
H = os.path.dirname(os.path.abspath(__file__))
def toks(s):
    return [t.lstrip('~') or '?' for t in re.sub(r'\([^)]*\)|<hole>', ' ', s).split()]
B = {}; p = None
for l in open(os.path.join(H, 'blind_transcription.txt'), encoding='utf8'):
    l = l.rstrip('\n')
    if l.startswith('== '): p = l[3:]; B[p] = {}
    elif p and l:
        n, x = l.split(' ', 1); n = int(n)
        B[p][n + (p == '57v' and n >= 9)] = toks(x)
T = [0]*5
for p in B:
    A = {}
    for l in open(os.path.join(H, 'before_2026-12-25', 'transcription', f'f{p}.txt'), encoding='utf8'):
        n, x = l.rstrip('\n').split('\t'); A[int(n)] = toks(x)
    c = [0]*5
    for n in sorted(set(A) | set(B[p])):
        a, b = A.get(n, []), B[p].get(n, []); c[0] += len(a); c[1] += len(b)
        for o, i, j, k, m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if o == 'equal': c[2] += j-i; continue
            c[3] += max(j-i, m-k); c[4] += 1
            print(f"f{p}.{n:02d} sign {i+1}: first [{' '.join(a[i:j])}] blind [{' '.join(b[k:m])}]  after {' '.join(a[max(0,i-2):i])}, before {' '.join(a[j:j+2])}")
    print(f'f{p}: first {c[0]}, blind {c[1]}, equal {c[2]}, differing signs {c[3]} in {c[4]} places')
    T = [x+y for x, y in zip(T, c)]
print(f'ALL: first {T[0]}, blind {T[1]}, equal {T[2]}, differing signs {T[3]} in {T[4]} places; agreement {T[2]}/{max(T[0],T[1])} = {T[2]/max(T[0],T[1]):.4f}')
