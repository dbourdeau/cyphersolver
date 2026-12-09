"""The book's exercises 3, 4, 5 (bifid) and 8 (trifid), decoded with the keys Delastelle printed.

    python targets/delastelle1893/scripts/exercises.py

Reads exercises/frozen/transcription.txt (checked against exercises/frozen/MANIFEST.sha256).
Exercises 1, 2, 6, 7: `delastelle.py exercises`.
"""
import hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FROZEN = os.path.join(os.path.dirname(HERE), 'exercises', 'frozen')
for line in open(os.path.join(FROZEN, 'MANIFEST.sha256'), encoding='utf-8'):
    h, f = line.split()
    if hashlib.sha256(open(os.path.join(FROZEN, f), 'rb').read()).hexdigest() != h:
        sys.exit('MANIFEST mismatch: exercises/frozen/%s was changed, stop' % f)
T, cur = {}, None
for line in open(os.path.join(FROZEN, 'transcription.txt'), encoding='utf-8'):
    m = re.match(r'\[(\w+)\]', line)
    if m: cur = m.group(1); T[cur] = ''; continue
    if cur and line.strip() and not line.startswith('#'): T[cur] += line.strip().replace(' ', '')

L25 = 'ABCDEFGHIJKLMNOPQRSTUVXYZ'; N25 = [a + b for a in '12345' for b in '12345']    # bifid: no W, no +
L27 = '+ABCDEFGHIJKLMNOPQRSTUVXYZW'; N27 = [a + b + c for a in '123' for b in '123' for c in '123']


def decim(seq, Ds, start):
    """Count 1 on `start`; take out every D-th (D cycling through Ds); return the order taken out."""
    s = list(seq); i = s.index(start) - 1; out = []; k = 0
    while s:
        i = (i + Ds[k % len(Ds)]) % len(s); out.append(s.pop(i)); i -= 1; k += 1
    return out


def groups(n, G):
    i = k = 0
    while i < n:
        g = G[k % len(G)]; yield i, min(n, i + g); i += g; k += 1


def dec(c, A, G):
    inv = {v: k for k, v in A.items()}; kd = len(next(iter(A.values()))); out = []
    for a, b in groups(len(c), G):
        d = ''.join(A[x] for x in c[a:b]); m = b - a
        out += [inv[''.join(d[t * m + j] for t in range(kd))] for j in range(m)]
    return ''.join(out)


assert ''.join(decim(L25, [10], 'A')) == 'JTEPBNAODSIZUMKHLRYQGXCVF'      # the book's example, p. 38
assert ''.join(decim(L27, [10], '+')) == 'ISBMYHUFTGXLARNEC+DKQJWPVOZ'    # idem

A3 = dict(zip(decim(L25, [2, 5], 'Q'), N25))            # letters decimated by 2 and 5 in turn, from Q
print('EX3', dec(T['EX3'], A3, [5, 4]))
A4 = dict(zip(L25, decim(N25, [3], '31')))              # numbers decimated by 3 from 31, given to A, B, C ...
print('EX4', dec(T['EX4'], A4, [11]))
print('EX5', dec(dec(T['EX5'], A4, [5]), A4, [5]))
A8 = dict(zip(L27, decim(N27, [4], '121')))             # numbers decimated by 4 from 121, given to +, A, B ...
print('EX8 as printed      ', dec(dec(T['EX8'], A8, [10]), A8, [8]))
c8 = T['EX8'][:25] + T['EX8'][26:]                      # the 26th sign (L in ...JPEK[L]ENU...) is one too many
print('EX8 without sign 26 ', dec(dec(c8, A8, [10]), A8, [8]))
