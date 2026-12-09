"""Check of strasbourg1642: aligns transcription.txt with contemporary.txt (one gloss letter per bigram), reports any
bigram with two values, and the share of bigrams that are exactly the pair predicted by the triads.
python3 scripts/check.py  (from the target folder)"""
import os, re, collections
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lines(f):
    return [l.rstrip('\n').split('\t') for l in open(os.path.join(here, f)) if l.strip() and not l.startswith('#')]
cip = {r[0]: r[2].split() for r in lines('transcription.txt')}
glo = {}
for r in lines('contemporary.txt'):
    t = r[2]
    if r[0] == 'P4':
        t = 'a' + t.split(']', 1)[1].split('(')[0]
    glo[r[0]] = re.sub(r'[^a-z]', '', t.split('(')[0].replace('/', '')) if not re.match(r'^[A-Z]', t) else None
TRI = ['abo', 'efs', 'cpr', 'itx', 'lmz', 'hnw', 'dgq', 'kuy']
VAR = {'offices': 'ottices'}
val = collections.defaultdict(set); n = exact = 0
for p, gs in cip.items():
    g = glo.get(p)
    if g is None: continue
    g = g.replace('ottices', 'offices')
    assert len(gs) == len(g), (p, len(gs), len(g))
    for grp, ch in zip(gs, g):
        val[grp].add(ch); n += 1
        tri = next(t for t in TRI if {'v': 'u'}.get(ch, ch) in t)
        exact += set(grp) == set(tri) - {{'v': 'u'}.get(ch, ch)}
conf = {k: v for k, v in val.items() if len(v) > 1}
print(f'bigrams {n}, distinct {len(val)}, bigrams with two values: {len(conf)} {conf}')
print(f'exactly the triad pair: {exact}/{n}')
