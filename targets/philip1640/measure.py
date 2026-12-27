"""Decode ACA Autografos I,4,I and I,4,J with the published key K3k_read and compare with permuted-value keys.
usage: python3 -I -B measure.py KEY CORPUS I4I I4J"""
import sys, re, math, random, unicodedata
from collections import Counter
KEY, CORPUS, FI, FJ = sys.argv[1:5]
# token used here -> token of key_K3k_read.tsv (sign shapes, see PROTOCOL.txt)
LABEL = {'^': 'λ', '∂': 'ʒ', '8=': '8', '20=': '20', 'ya:': 'ya', '207^': '207', '41^': '41', '12-': '12', '{∂}': 'ʒ'}
PICK = {'m': 'p'}          # token with two values in the key: value fixed here in advance, only for the score

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('ç', 'z').replace('h', '')
    return re.sub('[^a-z]', '', s)

def load(p):
    k = {}
    for l in open(p, encoding='utf-8'):
        if not l.strip() or l[0] == '#': continue
        a = l.rstrip('\n').split('\t')
        for v in a[1].split('|'): k.setdefault(a[0], []).append(v)
    return k

def toks(p):
    return [[LABEL.get(t, t) for t in l.split()] for l in open(p, encoding='utf-8') if l.strip() and l[0] != '#']

def value(t, key):
    if t not in key: return None
    v = key[t]
    return PICK[t] if t in PICK and PICK[t] in v else v[0]

raw = norm(open(CORPUS, encoding='utf-8', errors='replace').read())
c4 = Counter(raw[i:i+4] for i in range(len(raw)-3)); c3 = Counter(raw[i:i+3] for i in range(len(raw)-3))
def score(segs):
    s = n = 0
    for g in segs:
        for i in range(len(g)-3):
            s += math.log((c4[g[i:i+4]] + .1) / (c3[g[i:i+3]] + 2.6)); n += 1
    return s / max(n, 1)

def segments(ts, val):
    out, cur = [], ''
    for t in ts:
        v = val.get(t)
        if v is None: out.append(cur); cur = ''
        else: cur += '' if v == '∅' else norm(v)
    return [x for x in out + [cur] if x]

key = load(KEY)
I, J = toks(FI), toks(FJ)
test = {'I4I lines 3-11': [t for l in I[2:] for t in l], 'I4J all': [t for l in J for t in l]}
test['both'] = test['I4I lines 3-11'] + test['I4J all']
for name, ts in test.items():
    used = sorted({t for t in ts if value(t, key) is not None})
    val = {t: value(t, key) for t in used}
    real = score(segments(ts, val))
    # controls: values permuted among the used tokens inside three classes (one letter, two letters, longer)
    cls = {}
    for t in used:
        if val[t] == '∅': continue
        cls.setdefault(min(len(val[t]), 3), []).append(t)
    rng = random.Random(1640); ctl = []
    for _ in range(2000):
        w = dict(val)
        for c in cls.values():
            vs = [val[t] for t in c]; rng.shuffle(vs); w.update(zip(c, vs))
        ctl.append(score(segments(ts, w)))
    mu = sum(ctl)/len(ctl); sd = (sum((x-mu)**2 for x in ctl)/len(ctl))**.5
    print(f'{name}: {len(ts)} tokens, {sum(t in val for t in ts)} with a value; score {real:.3f}; '
          f'controls mean {mu:.3f} sd {sd:.3f} max {max(ctl):.3f}; z {(real-mu)/sd:.2f}; controls >= key {sum(x>=real for x in ctl)}/2000')
print()
for nm, L in (('I4I', I), ('I4J', J)):
    for i, l in enumerate(L, 1):
        print(nm, f'{i:02d}', ' '.join('|'.join(dict.fromkeys(key[t])) if t in key else f'‹{t}›' for t in l).replace('∅', '^'))
