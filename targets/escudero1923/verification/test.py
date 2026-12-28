"""Protocol C: the frozen key on the frozen copies against 200 shuffled keys; then a climb without the key (6 starts), and the same climb on shuffled letters."""
import collections, math, pathlib, random, re
T = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in T.parents if (p / 'targets' / 'diaz1886').is_dir())
# Spanish letter pairs learned from the Spanish clear texts of targets/diaz1886 (1886), not from these letters
fs = sorted((ROOT / 'targets' / 'diaz1886').rglob('*.es.txt'))
t = re.sub('[^A-ZÑ]+', ' ', ' '.join(f.read_text(encoding='utf-8') for f in fs).upper().translate(str.maketrans('ÁÉÍÓÚÜ', 'AEIOUU')))
bi = collections.Counter(zip(t, t[1:])); un = collections.Counter(t); AB = ' ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'
P = {(a, b): math.log((bi[(a, b)] + .3) / (un[a] + 9)) for a in AB for b in AB}
def sc(s): s = ' ' + s.upper() + ' '; return sum(P.get(p, -6) for p in zip(s, s[1:])) / (len(s) - 1)
K = dict(l.split('\t')[:2] for l in (T / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
def text(f): return ' '.join(l.split('\t')[2] for l in (T / f).read_text(encoding='utf-8').splitlines() if l and l[0] != '#')
def dec(s, k): return ''.join(k.get(c, c) for c in s)
def climb(ct, seed, it=6000):
    r = random.Random(seed); a = list(K); p = [K[c] for c in a]; r.shuffle(p); k = dict(zip(a, p)); b = sc(dec(ct, k))
    for i in range(it):
        x, y = r.sample(a, 2); k[x], k[y] = k[y], k[x]; n = sc(dec(ct, k)); H = .03 * (1 - i / it)
        if n >= b or (H > 0 and r.random() < math.exp((n - b) / H)): b = n
        else: k[x], k[y] = k[y], k[x]
    return b, k
for f, what in (('transcription_791.txt', 'the key was learned here, a check only'), ('transcription_858.txt', 'held out: opened after the key was hashed')):
    ct = text(f); rnd = random.Random(7); a = [c for c in K if not c.isdigit()]; w = []
    for i in range(200):
        p = [K[c] for c in a]; rnd.shuffle(p); w.append(sc(dec(ct, {**K, **dict(zip(a, p))})))
    b = sc(dec(ct, K)); print(f, '-', what); print('  words as typed', len(ct.split()), 'letters', len(ct.replace(' ', '')), 'key', round(b, 3), '| 200 shuffled keys: best', round(max(w), 3), ', as high as the key:', sum(x >= b for x in w))
ct = text('transcription_791.txt') + ' ' + text('transcription_858.txt')
res = sorted((climb(ct, s) for s in range(6)), key=lambda x: -x[0]); b, k = res[0]; used = [c for c in K if c in ct]
print('climb without the key, both letters:', [round(x[0], 3) for x in res], '| the key:', round(sc(dec(ct, K)), 3))
print('  best climb gives the value of the key for', sum(k[c] == K[c] for c in used), 'of', len(used), 'signs; not for', ' '.join(c for c in used if k[c] != K[c]))
sh = []
for s in range(6):
    q = list(ct.replace(' ', '')); random.Random(100 + s).shuffle(q); it = iter(q); sh.append(round(climb(''.join(' ' if c == ' ' else next(it) for c in ct), s)[0], 3))
print('same climb on the letters shuffled:', sh)
