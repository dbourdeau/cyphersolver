"""Align blind T2 with filed T1 for lee1813 1 and 2 Feb; list every differing place.   python3 compare.py 1813-02-01 1813-02-02
The script as run on 20 Dec 2026, with only the folder paths changed."""
import re, sys, pathlib
D = pathlib.Path(__file__).resolve().parent


def t1(date):
    lines = (D / 'T1' / f'transcription_{date}.txt').read_text().splitlines(); out = []
    for i, (prev, line) in enumerate(zip(lines, lines[1:])):
        m = re.match(r'# (\S+)  frame (\S+)', line)
        if m:
            out.append((m.group(1), m.group(2), [int(t) for t in prev.split() if t.isdigit()]))
    return out


def t2(date):
    out = []; cur = None
    for line in (D / f'blind_T2_{date}.txt').read_text().splitlines():
        if line.startswith('@ '): cur = [line[2:], '', [], []]; out.append(cur)
        elif cur is not None and line.startswith('before:'): cur[1] = line[7:].strip()
        elif cur is not None and line.startswith('#'): cur[3].append(line)
        elif cur is not None and line.strip() and not cur[2]: cur[2] = [int(t) for t in line.split() if t.isdigit()]
    return out


def align(a, b):
    n, m = len(a), len(b); C = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1): C[i][0] = i
    for j in range(m + 1): C[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            C[i][j] = min(C[i - 1][j] + 1, C[i][j - 1] + 1, C[i - 1][j - 1] + (a[i - 1] != b[j - 1]))
    i, j, ops = n, m, []
    while i or j:
        if i and j and C[i][j] == C[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            if a[i - 1] != b[j - 1]: ops.append(('sub', i, j))
            i, j = i - 1, j - 1
        elif i and C[i][j] == C[i - 1][j] + 1: ops.append(('T1only', i, j)); i -= 1
        else: ops.append(('T2only', i, j)); j -= 1
    return C[n][m], ops[::-1]


for date in sys.argv[1:]:
    A, B = t1(date), t2(date)
    a_all = [(s[0], k + 1, n) for s in A for k, n in enumerate(s[2])]
    b_all = [(r[0].split()[0], k + 1, n) for r in B for k, n in enumerate(r[2])]
    print(f'== {date}: T1 {len(A)} stretches {len(a_all)} numerals; T2 {len(B)} runs {len(b_all)} numerals')
    cost, ops = align([x[2] for x in a_all], [x[2] for x in b_all])
    print('edit distance', cost, '; T1 numerals with an identical T2 partner',
          len(a_all) - sum(1 for o in ops if o[0] in ('sub', 'T1only')))
    for kind, i, j in ops:
        a = a_all[i - 1] if i else ('-', 0, '-')
        b = b_all[j - 1] if j else ('-', 0, '-')
        if kind == 'T1only': b = ('(after run' + b[0] + f'#{b[1]})', '', '-')
        if kind == 'T2only': a = ('(after ' + a[0] + f'#{a[1]})', '', '-')
        print(f'  {kind:6s} T1 {a[0]}#{a[1]}={a[2] if kind != "T2only" else "-"}   T2 run{b[0]}#{b[1]}={b[2] if kind != "T1only" else "-"}')
    print('  T1 stretch sizes', ' '.join(f'{s[0]}:{len(s[2])}' for s in A))
    print('  T2 run sizes    ', ' '.join(f'{r[0].split()[0]}:{len(r[2])}' for r in B))
