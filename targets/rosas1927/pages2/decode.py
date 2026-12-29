"""python3 -I -B decode.py   Checks this folder and prints result.txt.

Key: ../key.tsv, unchanged. 1. key_output.tsv is what the key gives on transcription.txt. 2. readings.tsv keeps those letters.
3. The two counts of words: by the key alone (strict), and with the clear of the time (holes.tsv).
4. The second copy. 5. Letters agreeing with the clear of the time, against 200 shuffled keys (measure of ../verification/gloss_agreement.py)."""
import pathlib, random, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
rows = lambda p: [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if l.strip() and l[0] != '#']
KEY = {a[0]: a[1] for a in rows(H.parent / 'key.tsv')}
T = {(a[0], a[1]): a[2].lower().split('-') for a in rows(H / 'transcription.txt')}
dec = lambda g: ''.join(KEY.get(s, '·') for s in g)
norm = lambda s: re.sub('[^a-z]', '', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)))
assert {(a[0], a[1]): a[2] for a in rows(H / 'key_output.tsv')} == {k: dec(g) for k, g in T.items()}
R = {(a[0], a[1]): a[2] for a in rows(H / 'readings.tsv')}
assert R.keys() == T.keys() and all((w[1:].split('/')[0] if w[0] == '{' else w) == dec(T[k]) for k, w in R.items())
G = {(a[0], a[1]): a[2] for a in rows(H / 'glosses.tsv')}
holes = {k: w[1:-1].split('/')[1] for k, w in R.items() if w[0] == '{'}
assert holes.keys() == {(a[0], a[1]) for a in rows(H / 'holes.tsv')}
cut = lambda a, b: f'{a} of {b} ({a * 1000 // b / 1000:.3f})'
P1 = {'DCXXI.15.1466.1': (39, 35, 39), 'DCXXI.15.1471.1': (42, 40, 42)}   # page 1 as in ../NOTES.md: words, strict, with the clear
SHARED = ('DCXXI.15.1471.1', 'p2.01')   # already counted on page 1, where the word starts (p1.42)
def count(ks): return len(ks), sum(k not in holes for k in ks), sum(k not in holes or norm(G[k]) == holes[k] for k in ks)
for c in P1:
    for p in sorted({k[1][:2] for k in T if k[0] == c}):
        n, a, b = count([k for k in T if k[0] == c and k[1][:2] == p])
        print(f'{c} {p}: {n} words | key alone {cut(a, n)} | with the clear of the time {cut(b, n)}')
    n, a, b = (x + y for x, y in zip(P1[c], count([k for k in T if k[0] == c and k != SHARED])))
    print(f'{c} whole letter: {n} words | key alone {cut(a, n)} | with the clear of the time {cut(b, n)}')
S = [a[2].lower() for a in rows(H / 'second_copy.tsv')]; F = [''.join(g) for g in T.values()]
print(f'second copy: {sum(x == y for x, y in zip(F, S))} of {len(F)} words the same, {len("".join(F))} signs')
def lcs(a, b):
    p = [0] * (len(b) + 1)
    for x in a:
        q = [0]
        for j, y in enumerate(b): q.append(p[j] + 1 if x == y else max(p[j + 1], q[j]))
        p = q
    return p[-1]
for c in P1:
    P = [(g, norm(G[k])) for k, g in T.items() if k[0] == c]; n = sum(len(g) for g, _ in P)
    used = sorted({x for g, _ in P for x in g}); vals = [KEY[x] for x in used]; r = random.Random(1); ctl = []
    score = lambda k: sum(lcs([k[x] for x in g], t) for g, t in P) * 1000 // n / 1000
    for _ in range(200): v = vals[:]; r.shuffle(v); ctl.append(score(dict(zip(used, v))))
    print(f'{c} later pages: {n} signs, agreement with the clear of the time {score(KEY):.3f}, best of 200 shuffled keys {max(ctl):.3f}')
diff = [f'{k[1]} {dec(T[k])} / {G[k]}' for k in T if k not in holes and norm(G[k]) != dec(T[k])]
print(f'{len(diff)} words read by the key where the clear of the time has another word or form:', '; '.join(diff))
