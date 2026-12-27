"""Align the blind transcription (own signs) with pp191_198_transcription.txt (G codes), line by line.
Own signs and G codes are different alphabets, so the pairing is learned from the lines themselves:
start from equal positions, align, count pairs, align again. No letter value is used.
Changed 24 Dec 2026 after a mismatch was seen: the first version paired lines of p. 192 by their number and gave nonsense
from line 19 on, because the existing file has 45 lines there and the page has 52. The pairing is now learned on p. 191
(same 44 lines in both) and each own line of p. 192 is placed at the line, on any of the eight pages, that shares most signs
with it. No transcription was changed for this.
Writes pairs.tsv (every aligned position), crosstab.tsv, line_map.tsv; prints the totals. Run: python -I -B compare.py"""
import re, math, collections, pathlib
H = pathlib.Path(__file__).resolve().parent
def words(s): return re.sub(r'\s+', '_', s.strip())
def own():
    for p in ('191', '192'):
        for l in (H / f'blind_transcription_p{p}.txt').read_text(encoding='utf-8').splitlines():
            i, r = l.split(' ', 1)
            r = re.sub(r'\|([^|]*)\|', lambda m: ' W:' + words(m[1]) + ' ', r)
            n = int(i.split('.')[1]) + (9 if p == '191' else 0)
            yield f'p{p}.{n:02d}', r.split()
def theirs():
    d = {}
    for l in (H.parent / 'main_files_before_2026-12-25/pp191_198_transcription.txt').read_text(encoding='utf-8').splitlines():
        if re.match(r'p19\d\.', l):
            i, r = l.split(' ', 1)
            r = re.sub(r'\{[^}]*\}', ' ', r)
            r = re.sub(r'(?:<[^>]*>\s*)+', lambda m: 'W:' + words(re.sub('[<>]', ' ', m[0])) + ' ', r)
            d[i] = r.split()
    return d
base = lambda t: t.rstrip('?') if t not in ('?', 'X?') else 'X'
def align(a, b, P, gap=4.5):
    n, m = len(a), len(b); D = [[0] * (m + 1) for _ in range(n + 1)]; B = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(m + 1):
            if i == j == 0: continue
            c = []
            if i and j: c.append((D[i-1][j-1] + P(base(a[i-1]), b[j-1]), 0))
            if i: c.append((D[i-1][j] + (1.5 if a[i-1] in ('/', '//', '~', 'X') else gap), 1))
            if j: c.append((D[i][j-1] + (1.5 if b[j-1] in ('G01', 'G02', '?') else gap), 2))
            D[i][j], B[i][j] = min(c)
    o = []; i, j = n, m
    while i or j:
        k = B[i][j]
        if k == 0: i -= 1; j -= 1; o.append((i, j))
        elif k == 1: i -= 1; o.append((i, None))
        else: j -= 1; o.append((None, j))
    return o[::-1]
def cost(N, R):
    n, row = dict(N), dict(R)
    def P(x, y):
        if (x[:2] == 'W:') != (y[:2] == 'W:'): return 20
        if x[:2] == 'W:': return 0
        return min(8.0, -math.log((n.get((x, y), 0) + .02) / (row.get(x, 0) + 1)))
    return P
def learn(A, T, M, P, rounds):
    for r in range(rounds):
        N = collections.Counter(); R = collections.Counter(); res = {}
        for k in M:
            res[k] = align(A[k], T[M[k]] if M[k] else [], P)
            for i, j in res[k]:
                if i is not None and j is not None: N[base(A[k][i]), T[M[k]][j]] += 1; R[base(A[k][i])] += 1
        P = cost(N, R)
    return res, N, R, P
def usual(N, R): return {x: max((c, y) for (a, y), c in N.items() if a == x)[1] for x in R}
def run():
    A = dict(own()); T = theirs(); M = {k: k for k in A if k < 'p192'}
    res, N, R, P = learn(A, T, M, lambda x, y: 0 if x[:2] == y[:2] == 'W:' else 2, 8)
    U = usual(N, R); score = {}
    for k in A:
        if k in M: continue
        s = sorted(((sum(i is not None and j is not None and U.get(base(A[k][i])) == T[t][j] for i, j in align(A[k], T[t], P)), t)
                    for t in T if T[t]), reverse=True)
        score[k] = s[:2]; M[k] = s[0][1] if s[0][0] >= .6 * len(A[k]) else None
    res, N, R, P = learn(A, T, M, P, 6)
    return A, T, M, res, N, R, score
if __name__ == '__main__':
    A, T, M, res, N, R, score = run()
    best = usual(N, R)
    (H / 'line_map.tsv').write_text('own line\ttheir line\tbest and second-best line (usual pairs shared)\n' + ''.join(
        f"{k}\t{M[k] or 'none'}\t{' '.join(f'{t}:{c}' for c, t in score.get(k, []))}\n" for k in A), encoding='utf-8', newline='\n')
    out = ['line\ttheir_line\tpos_own\tpos_theirs\town\ttheirs\tusual']; tot = collections.Counter()
    for k in A:
        for i, j in res[k]:
            a = A[k][i] if i is not None else '-'; b = T[M[k]][j] if j is not None else '-'
            u = best.get(base(a), '-') if a != '-' else '-'
            out.append(f"{k}\t{M[k] or 'none'}\t{i+1 if i is not None else '-'}\t{j+1 if j is not None else '-'}\t{a}\t{b}\t{u}")
            if a == '~': continue
            g = k[:4] if M[k] else k[:4] + ' line absent'
            tot[g, 'same' if b == u else 'only own' if b == '-' else 'only theirs' if a == '-' else 'theirs ?' if b == '?' else 'other'] += 1
    (H / 'pairs.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    ct = ['own\ttotal\ttheir codes']
    for x in sorted(R, key=lambda x: -R[x]):
        if x[:2] != 'W:': ct.append(f'{x}\t{R[x]}\t' + ' '.join(f'{y}:{c}' for c, y in sorted(((c, y) for (a, y), c in N.items() if a == x), reverse=True)))
    (H / 'crosstab.tsv').write_text('\n'.join(ct) + '\n', encoding='utf-8', newline='\n')
    for g, c in sorted(tot.items()): print(*g, c)
