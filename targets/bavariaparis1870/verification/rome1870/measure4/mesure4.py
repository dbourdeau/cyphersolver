"""Measure 4: one shift per sheet, chosen on the first half and measured on the second. See PREREG4.md.
cc -O2 -o dp dp.c ; python -I -B mesure4.py ./dp
"""
import random, re, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent
N, SEED = 200, 20261223
norm = lambda s: re.sub('[^a-zäöü]', '', s.lower().replace('ß', 'ss').replace('j', 'i').replace('à', 'a'))
key = {}
for l in open(H / 'key-81.tsv', encoding='utf-8'):
    c = l.split('\t')
    if c[0].isdigit() and c[1] != '?':
        key[int(c[0])] = '-' if c[1] == '(null)' else c[1]
codes = sorted(key); vals = [key[c] for c in codes]; pos = {c: i for i, c in enumerate(codes)}
assert len(codes) == 81
sheets = {}
for l in open(H / 'sheets.txt', encoding='utf-8'):
    if l.startswith('== '): cur = sheets.setdefault(l.split()[1], [])
    elif l.strip() and l[0] != '#':
        f, w = l.rstrip('\n').split('\t'); cur.append((f.split(), w))
def halves(words):
    n = sum(len(f) for f, _ in words); a = 0
    for i, (f, _) in enumerate(words):
        a += len(f)
        if 2 * a >= n: return words[:i + 1], words[i + 1:]
rnd = random.Random(SEED); perms = [list(range(81))]
for _ in range(N):
    p = list(range(81)); rnd.shuffle(p); perms.append(p)
def run(words):
    """for each table (0 = the real one) and each shift: (agreements, covered groups)"""
    g = [None if x.endswith('?') else int(x) for f, _ in words for x in f]
    T = norm(''.join(w for _, w in words)); A = sorted(set(T) | set('abcdefghijklmnopqrstuvwxyzäöü')); S = []; cov = []
    for p in perms:
        for k in range(90):
            s = []; c = 0
            for x in g:
                i = None if x is None else pos.get((x - 10 + k) % 90 + 10)
                if i is None: s.append(-1)
                elif vals[p[i]] == '-': s.append(-2)
                else: s.append(p[i]); c += 1
            S.append(s); cov.append(c)
    inp = [str(len(vals))]
    for v in vals:
        q = [A.index(ch) for ch in norm(v)]; inp.append(' '.join(map(str, [len(q)] + q)))
    inp += [f'{len(g)} {len(T)} {len(S)}', ' '.join(str(A.index(c)) for c in T)] + [' '.join(map(str, s)) for s in S]
    out = [max(0, int(x)) for x in subprocess.run([sys.argv[1]], input='\n'.join(inp), capture_output=True, text=True, check=True).stdout.split()]
    assert len(out) == len(S)
    return [[(out[m * 90 + k], cov[m * 90 + k]) for k in range(90)] for m in range(N + 1)], len(g), len(T), g.count(None)
sh = lambda t: t[0] / max(1, t[1])
def verdict(name, rows):
    r, w = rows[0], rows[1:]
    ok = sh(r) >= .70 and all(x[0] < r[0] and sh(x) < sh(r) for x in w)
    print(f'{name}: {r[0]} of {r[1]} covered groups agree, share {sh(r):.3f}; shuffled tables: most agreements {max(x[0] for x in w)}, '
          f'best share {max(map(sh, w)):.3f}, as good in agreements {sum(x[0] >= r[0] for x in w)}, in share {sum(sh(x) >= sh(r) for x in w)} of {N} -> {"MET" if ok else "NOT MET"}')
    return ok
B = []
for n, words in sheets.items():
    a, b = halves(words); ra, ga, la, ua = run(a); rb, gb, lb, ub = run(b)
    ks = [max(range(90), key=lambda k: (r[k][0], sh(r[k]), -k)) for r in ra]
    B.append([rb[m][ks[m]] for m in range(N + 1)])
    print(f'sheet {n}: first half {ga} groups ({ua} doubtful), to "{a[-1][1]}"; second half {gb} groups ({ub} doubtful), from "{b[0][1]}"')
    print(f'  shift chosen on the first half: k = {ks[0]}, {ra[0][ks[0]][0]} of {ra[0][ks[0]][1]} covered groups agree there')
    verdict('  second half', B[-1])
verdict('CRITERION, four second halves together', [(sum(b[m][0] for b in B), sum(b[m][1] for b in B)) for m in range(N + 1)])
