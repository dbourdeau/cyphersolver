"""Fit the c. 1006r cipher (410, Serristori, Aug 1552) to its interlinear clear text.
Hypothesis family: prefix-free units; digits in S are one-digit units, the others start two-digit units.
For each S, tokenize each line and align tokens to plaintext letters by DP (match, null token, skipped letter),
iterating a token->letter vote table (hard EM). Score = matches consistent with the table.
"""
import itertools, re
from collections import Counter, defaultdict

CT = {}
for ln in open('transcription_raw.txt', encoding='utf-8'):
    k, s = ln.split('\t')[:2]
    if k.startswith('1006r'):
        CT[k] = s.replace('|', '')
PT = {
    '1006r L01': 'hamandatoilsascaniocheioscrivaavecc' + 'etcontuttochesabbi',
    '1006r L02': 'datosecurtanonmancaradiromperlaetservireaveccinquelchelagiudicera',
    '1006r L03': 'asuoservitiosemprecheglisiacomandato',
}

def tok(s, S):
    out, i = [], 0
    while i < len(s):
        if s[i] in S or i == len(s) - 1:
            out.append(s[i]); i += 1
        else:
            out.append(s[i:i + 2]); i += 2
    return out

def align(T, P, table):
    n, m = len(T), len(P)
    INF = 10 ** 9
    D = [[INF] * (m + 1) for _ in range(n + 1)]
    B = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if D[i][j] >= INF:
                continue
            if i < n and j < m:
                c = 0 if table.get(T[i]) in (None, P[j]) else 3
                if table.get(T[i]) is None:
                    c = 1
                if D[i][j] + c < D[i + 1][j + 1]:
                    D[i + 1][j + 1] = D[i][j] + c; B[i + 1][j + 1] = 'm'
            if i < n and D[i][j] + 2 < D[i + 1][j]:
                D[i + 1][j] = D[i][j] + 2; B[i + 1][j] = 't'
            if j < m and D[i][j] + 2 < D[i][j + 1]:
                D[i][j + 1] = D[i][j] + 2; B[i][j + 1] = 'p'
    i, j, pairs = n, m, []
    while i or j:
        b = B[i][j]
        if b == 'm':
            i -= 1; j -= 1; pairs.append((T[i], P[j]))
        elif b == 't':
            i -= 1; pairs.append((T[i], None))
        else:
            j -= 1; pairs.append((None, P[j]))
    return D[n][m], pairs[::-1]

def fit(S, iters=6):
    toks = {k: tok(CT[k], S) for k in CT}
    table = {}
    for _ in range(iters):
        votes = defaultdict(Counter)
        tot = 0
        for k in CT:
            c, pairs = align(toks[k], PT[k], table)
            tot += c
            for t, p in pairs:
                if t and p:
                    votes[t][p] += 1
        table = {t: v.most_common(1)[0][0] for t, v in votes.items() if v.most_common(1)[0][1] >= 2}
    return tot, table, toks

if __name__ == '__main__':
    res = []
    for r in range(0, 7):
        for S in itertools.combinations('0123456789', r):
            S = set(S)
            ntok = sum(len(tok(CT[k], S)) for k in CT)
            npt = sum(len(v) for v in PT.values())
            if not (0.8 * npt <= ntok <= 1.25 * npt):
                continue
            c, table, _ = fit(S, iters=4)
            res.append((c, ''.join(sorted(S)), ntok))
    res.sort()
    for r in res[:15]:
        print(r)
