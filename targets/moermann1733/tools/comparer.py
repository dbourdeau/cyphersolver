"""New copy against old copy. An old number agrees if it is the new one with 8 written 8, 0, 00, 01 or 01/10."""
import difflib, glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from copies import tokens, bare
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def seq(fs):
    r = []
    for f in fs:
        r += [bare(x) for k, x in tokens(open(f, encoding='utf-8').read()) if k == 'C']
    return [x for x in r if x not in ('Q', 'O') and re.search(r'\d', x)]


def ok(new, old):
    p = ''.join('(?:8|0|00|01|10|6)' if c == '8' and i == 0 else '(?:8|0|00|01)' if c == '8' else re.escape(c) for i, c in enumerate(new))
    return bool(re.fullmatch(p, old))


def alike(new, old):
    return ok(new, old) or len(new) == len(old) and sum(a != b for a, b in zip(new, old)) == 1


groups = [
    ('215', ['A68_215-067-068', 'A_215-154-157', 'B_215-157-160', 'C_215-159d'], '215-*'),
    ('226', ['transcr226', 'transcr226_c03'], '226-*'),
    ('227', ['transcr227', 'portion_227-085-095'], '227-*')]
tot = [0, 0, 0]
for v, olds, pat in groups:
    new = seq(sorted(glob.glob(f'{W}/copies/nouvelles/{pat}.txt')))
    old = seq([f'{W}/copies/anciennes/{o}.txt' for o in olds])
    # alignment with dynamic programming
    n, m = len(new), len(old)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            s = 3 if ok(new[i], old[j]) else 1 if alike(new[i], old[j]) else -1
            D[i][j] = max(D[i + 1][j + 1] + s, D[i + 1][j], D[i][j + 1])
    i = j = 0
    same = eight = 0
    bad = []
    while i < n and j < m:
        s = 3 if ok(new[i], old[j]) else 1 if alike(new[i], old[j]) else -1
        if D[i][j] == D[i + 1][j + 1] + s:
            if new[i] == old[j]:
                same += 1
            elif s == 3:
                eight += 1
            else:
                bad.append((new[max(0, i-2):i], new[i], old[j]))
            i += 1
            j += 1
        elif D[i][j] == D[i + 1][j]:
            bad.append((new[max(0, i-2):i], new[i], '-'))
            i += 1
        else:
            bad.append((new[max(0, i-2):i], '-', old[j]))
            j += 1
    bad += [(['end'], x, '-') for x in new[i:]] + [(['end'], '-', x) for x in old[j:]]
    print(v, 'new', n, 'old', m, 'same figures', same, 'differ only by the open 8', eight, 'other', len(bad))
    if '-v' in sys.argv:
        for b in bad:
            print('   ', ' '.join(b[0]), '| new', b[1], '| old', b[2])
