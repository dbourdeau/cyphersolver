"""The frozen table on page 2 of DCXXI.4.427.2, against 1000 permuted tables; then, after the fact, against the 36 other settings of the circle."""
import collections, math, pathlib, random, re
T = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in T.parents if (p / 'targets' / 'diaz1886').is_dir())
# Spanish letter pairs learned from the Spanish clear texts of targets/diaz1886 (1886), not from these letters
fs = sorted((ROOT / 'targets' / 'diaz1886').rglob('*.es.txt'))
t = re.sub('[^A-ZÑ]+', ' ', ' '.join(f.read_text(encoding='utf-8') for f in fs).upper().translate(str.maketrans('ÁÉÍÓÚÜ', 'AEIOUU')))
bi = collections.Counter(zip(t, t[1:])); un = collections.Counter(t); AB = ' ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'
P = {(a, b): math.log((bi[(a, b)] + .3) / (un[a] + 9)) for a in AB for b in AB}
def sc(s): s = ' ' + s.upper() + ' '; return sum(P.get(p, -6) for p in zip(s, s[1:])) / (len(s) - 1)
K = dict(l.split('\t') for l in (T / 'key_frozen.tsv').read_text(encoding='utf-8').splitlines()[1:])
R = [l.split('\t')[1].split() for l in (T / 'page2.txt').read_text(encoding='utf-8').splitlines() if l[0] != '#']
D = lambda k: [''.join(k.get(n, '?') for n in r) for r in R]
m = lambda k: sum(sc(d) * (len(d) + 1) for d in D(k)) / sum(len(d) + 1 for d in D(k))
al = [n for r in R for n in r]; print('runs', len(R), 'numbers', len(al), 'different', len(set(al)), 'without value', sum(n not in K for n in al))
b = m(K); L = [n for n in K if K[n].isalpha()]; rn = random.Random(42); w = []
for i in range(1000):
    p = [K[n] for n in L]; rn.shuffle(p); w.append(m({**K, **dict(zip(L, p))}))
print('table', round(b, 3), '| 1000 permuted tables: best', round(max(w), 3), 'mean', round(sum(w) / 1000, 3), ', as high as the table:', sum(x >= b for x in w))
C = 'ABCDEFGHIJKLMNÑOPQRSTUVWXYZ0123456789'
rot = sorted(((round(m({f'{(a + i - 1) % 37 + 1:02d}': c for i, c in enumerate(C)}), 3), a) for a in range(1, 38)), reverse=True)
print('after the fact, the circle of 37 (27 letters, 10 figures) with A at 1 to 37: best', rot[:3], '; A = 34 (Argumedo)', dict((a, s) for s, a in rot)[34], '; A = 19 (Pablo Garcia)', dict((a, s) for s, a in rot)[19])
