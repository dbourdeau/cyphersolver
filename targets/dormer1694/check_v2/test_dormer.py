"""T1 and T2 of CRITERION.txt (hashed before this run)."""
import gzip, json, random, re, sys, unicodedata
T, LEX = sys.argv[1], sys.argv[2]
def norm(w):
    w = w.lower().replace('ç', 'z')
    w = ''.join(c for c in unicodedata.normalize('NFD', w) if not unicodedata.combining(c))
    return w.replace('v', 'b').replace('u', 'b').replace('j', 'i').replace('y', 'i')
lex = {norm(w) for w, c in json.load(gzip.open(LEX)).items() if c >= 2}
key = {}
for l in open(T + '/key.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if p[0].isdigit() and p[1] != '?': key[p[0]] = p[1]
def cover(s):
    best = [0] * (len(s) + 1)
    for e in range(1, len(s) + 1):
        best[e] = best[e - 1]
        for n in range(4, min(e, 16) + 1):
            if s[e - n:e] in lex: best[e] = max(best[e], best[e - n] + n)
    return best[-1]
lines = [l.split(' ', 1)[1] for l in open(T + '/transcription_passages_v2.txt', encoding='utf-8') if l.startswith('v149')]
segs = [re.findall(r'\d+', p) for p in re.split(r'«[^»]*»', ' '.join(x.strip() for x in lines))]
segs = [s for s in segs if s]
N = sum(map(len, segs))
def m(k): return sum(cover(norm(''.join(k[x] for x in s))) for s in segs) / N
rng = random.Random(1694)
true = m(key); ctl = []
for _ in range(1000):
    v = list(key.values()); rng.shuffle(v); ctl.append(m(dict(zip(key, v))))
print(f'T1 signs {N} segments {len(segs)} true {true:.3f} best of 1000 controls {max(ctl):.3f} mean {sum(ctl)/1000:.3f}', 'PASS' if true > max(ctl) else 'FAIL')
W = [('patrullas', 3, '19'), ('faltaron', 0, '1'), ('sillas', 3, '13'), ('montado', 0, '14'), ('danzaba', 3, '25'), ('solemne', 4, '14'), ('solemne', 4, '14'), ('biene', 1, '11'), ('algunas', 0, '8')]
for w, i, s in W: assert key[s] == w[i], (w, i, s)
t = [w for w, i, s in W if norm(w) in lex]
hits = 0; dist = {}
for _ in range(10000):
    n = 0
    for w, i, s in W:
        alt = rng.choice([v for k, v in key.items() if k != s])
        n += norm(w[:i] + alt + w[i + 1:]) in lex
    dist[n] = dist.get(n, 0) + 1
    hits += n >= len(t)
print(f'T2 in lexicon {len(t)}/9 (missing {[w for w, i, s in W if norm(w) not in lex]}); draws >= true: {hits}/10000; distribution {sorted(dist.items())}', 'PASS' if hits < 10 else 'FAIL')
