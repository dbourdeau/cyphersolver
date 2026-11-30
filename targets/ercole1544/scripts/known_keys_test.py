# known-keys test (Escalation step): apply every other Gonzaga-series key in the repo, by sign NAME, to the ercole1544 signs
# (cc. 78-79, 174-175 and the other transcriptions in this folder) and score with lang it-cinquecento against controls
# (the same key with its plain values randomly permuted, 200 times). Run from repo root:
#   PYTHONUTF8=1 python targets/ercole1544/scripts/known_keys_test.py
import sys, re, random, glob
sys.path.insert(0, '.'); sys.stdout.reconfigure(encoding='utf8')
from lang import lm
M = lm.load('it-cinquecento', order=4, spaces=False)
T = 'targets/'

def rd(p, filt=None):
    d = {}
    for l in open(p, encoding='utf8'):
        if l.startswith('#') or not l.strip():
            continue
        f = l.rstrip('\n').split('\t')
        if len(f) >= 2 and f[0] not in ('sign', 'token', 'sign_label', 'kind'):
            d[f[0]] = f[1]
    return d

keys = {
    'ercole1544 own key (reference)': rd(T + 'ercole1544/key.tsv'),
    'gonzaga1549 wainut/key.tsv (imperial cipher 1549)': rd(T + 'gonzaga1549/wainut/key.tsv'),
    'gonzaga1537 key (short values only)': {k: v for k, v in rd(T + 'gonzaga1537/key_gonzaga1537.tsv').items() if len(v) <= 3},
    'gonzaga1542 key (base sign, no digit)': {},
    'ercole1547 KEY.tsv (base signs)': {},
    'ercole1559 key_1559.tsv': rd(T + 'ercole1559/key_1559.tsv'),
    'capilupi1545 key.tsv': rd(T + 'capilupi1545/key.tsv'),
}
for l in open(T + 'gonzaga1542/key.tsv', encoding='utf8'):
    f = l.rstrip('\n').split('\t')
    if len(f) > 2 and not l.startswith('#') and f[0] != 'sign' and f[1] == 'none':
        keys['gonzaga1542 key (base sign, no digit)'][f[0]] = f[2]
for l in open(T + 'ercole1547/KEY.tsv', encoding='utf8'):
    f = l.rstrip('\n').split('\t')
    if len(f) > 2 and f[0] == 'base':
        keys['ercole1547 KEY.tsv (base signs)'][f[1]] = f[2]

sig = []
for p in glob.glob(T + 'ercole1544/transcription_*.txt'):
    for line in open(p, encoding='utf8'):
        if line.startswith('#') or not line.strip():
            continue
        lab, _, body = line.strip().partition(' ')
        sig.append(re.findall(r'L\^\w+|\d+|\?|[A-Za-z]', body))
tot = sum(len(s) for s in sig)

def decode(key):
    out = []; hit = 0
    for s in sig:
        t = []
        for x in s:
            v = key.get(x)
            if v and v.isalpha() and v != 'null':
                t.append(v); hit += 1
        out.append(''.join(t))
    return out, hit

def score(txts):
    t = ''.join(c for x in txts for c in x.lower() if c.isalpha())
    return M.score(t) / max(1, len(t)), len(t)

random.seed(1)
print('signs in transcriptions:', tot)
for name, k in keys.items():
    if not k:
        print(name, 'EMPTY'); continue
    txt, hit = decode(k)
    s, n = score(txt)
    k = {a: b for a, b in k.items() if len(b) == 1 and b.isalpha()}  # single letters only: shuffled code words would inflate the controls
    txt, hit = decode(k); s, n = score(txt)
    vals = list(k.values()); ctr = []
    for _ in range(200):
        random.shuffle(vals)
        ctr.append(score(decode(dict(zip(k.keys(), vals)))[0])[0])
    ctr.sort(); mean = sum(ctr) / len(ctr)
    print(f'{name}: keys {len(k)}, mapped {hit} ({100*hit/tot:.0f}%), chars {n}, logp/char {s:.3f}, '
          f'controls mean {mean:.3f} best {ctr[-1]:.3f}, beats {sum(c < s for c in ctr)}/200')
    print('   sample:', txt[40][:90])
    print('   lm.best_language:', lm.best_language(''.join(txt)[:3000]))
