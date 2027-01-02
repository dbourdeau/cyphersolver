"""For each sign whose value is new in the third pass (SR, DV, PL), put every letter in its place, keep the rest of
key14_v3.txt, and score every word of no14_v3_words.tsv that holds the sign, clear or not, with its neighbours. Prints the letters in order.
The values were first suggested by this same text, so this is a consistency test and not an independent one."""
import csv, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent.parent))
from lang import lm
K = {}
for l in open(H / 'key14_v3.txt', encoding='utf-8'):
    if not l.startswith('#'): K.update(kv.split('=') for kv in l.split())
R = list(csv.DictReader(open(H / 'transcripts/no14_v3_words.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
m = lm.load('it-cinquecento', order=4, spaces=False)
toks = []
for r in R:
    t = [x.replace('^', '').rstrip('?') for x in r['signs'].split()]
    toks += ['qu' if a == 'Z' and b == 'O' else a for a, b in zip(t, t[1:] + [''])]
def text(sign, v):
    k = dict(K); k[sign] = v; segs = ['']; i = 0
    while i < len(toks):
        t = toks[i]
        if t == 'qu': segs[-1] += 'qu'; i += 2; continue
        x = {k.get(y) for y in t.split('|')}
        if len(x) == 1 and None not in x: segs[-1] += x.pop()
        else: segs.append('')
        i += 1
    return segs
for sign in ('SR', 'DV', 'PL'):
    res = []
    for v in 'abcdefghilmnopqrstuz':
        s = sum(m.score_idx(m.encode(lm.norm(g, 'early', spaces=False))) for g in text(sign, v) if len(g) >= 4)
        res.append((s, v))
    res.sort(reverse=True); n = toks.count(sign)
    print(sign, '%d places;' % n, ' '.join('%s %.1f' % (v, s - res[0][0]) for s, v in res[:7]))
