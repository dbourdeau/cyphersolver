# siblings test: apply the ercole1544 key (key.tsv, unchanged) to the sample of c. 89r (cc. 88-92 sibling) and score with it-cinquecento
# against 500 controls (the same key with its plain values permuted). Run from repo root:
#   PYTHONUTF8=1 python targets/ercole1544/scripts/sibling_test.py
import sys, re, random
sys.path.insert(0, '.'); sys.stdout.reconfigure(encoding='utf8')
from lang import lm
M = lm.load('it-cinquecento', order=4, spaces=False)
D = 'targets/ercole1544/'
key = {}
for l in open(D + 'key.tsv', encoding='utf8'):
    f = l.rstrip('\n').split('\t')
    if not l.startswith('#') and len(f) >= 2 and f[0] != 'sign':
        if len(f[1]) == 1 and f[1].isalpha():  # single letters only: shuffled code words would add long fake words to the controls
            key[f[0]] = f[1]
lines = [re.findall(r'L\^\w+|\d+|\?|[A-Za-z]', l.strip().partition(' ')[2])
         for l in open(D + 'sibling_c0089r/transcription_0089r_sample.txt', encoding='utf8') if not l.startswith('#') and l.strip()]
def dec(k):
    return ''.join(v for s in lines for x in s for v in [k.get(x)] if v and v.isalpha() and v != 'null')
def sc(t):
    t = t.lower(); return M.score(t) / max(1, len(t))
n = sum(len(s) for s in lines)
own = dec(key)
s = sc(own)
vals = list(key.values()); random.seed(2); c = []
for _ in range(500):
    random.shuffle(vals); c.append(sc(dec(dict(zip(key.keys(), vals)))))
c.sort()
print(f'signs {n}, decoded chars {len(own)}, logp/char {s:.3f}; 500 controls mean {sum(c)/500:.3f} best {c[-1]:.3f}; beats {sum(x < s for x in c)}/500')
print(lm.best_language(own)[:3])

# second measure (the LM score is unreliable on 300 noisy signs): share of characters covered by Italian words of 5+ letters among the 4,000 most
# frequent in lang/corpora/it-renaissance.txt (greedy longest match), real key against the same 500 controls.
import collections
txt = open('lang/corpora/it-renaissance.txt', encoding='utf8').read().lower()
cnt = collections.Counter(w for w in re.findall(r'[a-z]+', lm.norm(txt[:5000000], 'modern', True)) if len(w) >= 5)
W = {w for w, _ in cnt.most_common(4000)}
def cover(t):
    i = 0; cov = 0
    while i < len(t):
        for L in range(min(14, len(t) - i), 4, -1):
            if t[i:i + L] in W:
                cov += L; i += L; break
        else:
            i += 1
    return cov / max(1, len(t))
vals = list(key.values()); random.seed(3); cc = []
for _ in range(500):
    random.shuffle(vals); cc.append(cover(dec(dict(zip(key.keys(), vals))).lower()))
cc.sort(); r = cover(own.lower())
print(f'word coverage {r:.2f}; controls mean {sum(cc)/500:.2f} best {cc[-1]:.2f}; beats {sum(x < r for x in cc)}/500')
