"""Blind transcription of img 0002-0003 against transcription/groups_001.txt. Run from targets/deboli1791."""
import collections, difflib, re, sys
sys.path.insert(0, 'verification_kubafracek/001_front')
from front import cipher
B = [(ln, g.replace('_u', '')) for ln, g in cipher()]
O = [g for l in open('transcription/groups_001.txt', encoding='utf8') if l[0] != '#' for g in l.split()][:len(B) + 5]
b = [g for _, g in B]; rows = []; i2 = 0; same = 0
def cost(x, y): return 1 - difflib.SequenceMatcher(None, x, y, autojunk=False).ratio()
n, m = len(b), len(O); d = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(n + 1): d[i][0] = i
for j in range(m + 1): d[0][j] = j if j else 0
for i in range(1, n + 1):
    for j in range(max(1, i - 12), min(m, i + 12) + 1):
        d[i][j] = min(d[i - 1][j - 1] + (0 if b[i - 1] == O[j - 1] else cost(b[i - 1], O[j - 1])), d[i - 1][j] + 1 if j < i + 12 else 9e9, d[i][j - 1] + 1 if j > i - 12 else 9e9)
j = min(range(m + 1), key=lambda j: d[n][j] if abs(j - n) <= 12 else 9e9); i = n; used = j
while i or j:
    if i and j and abs(d[i][j] - d[i - 1][j - 1] - (0 if b[i - 1] == O[j - 1] else cost(b[i - 1], O[j - 1]))) < 1e-9: i -= 1; j -= 1; rows.append((i, j))
    elif i and abs(d[i][j] - d[i - 1][j] - 1) < 1e-9: i -= 1; rows.append((i, None))
    else: j -= 1; rows.append((None, j))
rows.reverse(); kinds = collections.Counter(); out = []
for i, j in rows:
    x, y = b[i] if i is not None else '-', O[j] if j is not None else '-'
    if x == y: same += 1; continue
    k = 'extra/missing' if '-' in (x, y) else '9 against 4' if x.replace('9', '4') == y.replace('9', '4') else '8 against 0' if x.replace('8', '0') == y.replace('8', '0') else 'mark only' if re.sub('[a-z?]', '', x) == re.sub('[a-z?]', '', y) else 'other'
    kinds[k] += 1; out.append((B[i][0] if i is not None else '', i, j, x, y, k))
if __name__ == '__main__':
    print(f'blind {len(b)} groups, groups_001.txt first {used}: {same} the same; differences {dict(kinds)}')
    if '-v' in sys.argv:
        for r in out: print(*r, sep='\t')
