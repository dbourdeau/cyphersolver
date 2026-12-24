"""Window test of the hand key (portion A of C2 99) on the glossed pieces of ANOM COL F5A 45.
For every occurrence of a tested code: is its value in the gloss of the row, widened by 14 letters of the rows before and after?
Tested codes: not seen before (seen_before = no). Primary: values of 3+ letters. Controls: 2000 shufflings of the values among
the tested codes of the same length class (3+ / 1-2 letters), seed 20261224.
Usage: python3 -I test_F5A.py K_hand_A.tsv FILE [FILE...]"""
import re, sys, random, unicodedata
def n(w):
    w = ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]', '', w).replace('j', 'i').replace('v', 'u').replace('y', 'i')
K = {}
for l in list(open(sys.argv[1]))[1:]:
    c, v, lev, pl, seen = l.rstrip('\n').split('\t')
    if seen == 'no': K[c] = (n(v), lev)
occ = []   # (code, window)
for f in sys.argv[2:]:
    rows = [l.rstrip('\n').split('|') for l in open(f, encoding='utf-8') if '|' in l and l[0] != '#']
    G = [n(r[0]) for r in rows]
    for i, r in enumerate(rows):
        w = (G[i-1][-14:] if i else '') + G[i] + (G[i+1][:14] if i + 1 < len(G) else '')
        occ += [(c, w) for c in re.findall(r'(?<!\d)\d+(?!\d|\?)', r[1])]
rnd = random.Random(20261224)
def score(k, O): return sum(k[c] in w for c, w in O) / max(1, len(O))
for name, cond in (('PRIMARY 3+ letters', lambda v, l: len(v) > 2), ('level A, 3+', lambda v, l: len(v) > 2 and l == 'A'),
                   ('level B, 3+', lambda v, l: len(v) > 2 and l == 'B'), ('1-2 letters', lambda v, l: len(v) < 3), ('2 letters', lambda v, l: len(v) == 2)):
    k = {c: v for c, (v, l) in K.items() if cond(v, l)}
    O = [(c, w) for c, w in occ if c in k]; cs = sorted({c for c, _ in O})
    s = score(k, O); ctl = []; vs = [k[c] for c in cs]
    for _ in range(2000):
        x = vs[:]; rnd.shuffle(x); ctl.append(score(dict(zip(cs, x)), O))
    print('%-20s codes %3d occurrences %3d hits %.3f | controls median %.3f max %.3f' % (name, len(cs), len(O), s, sorted(ctl)[1000], max(ctl)))
    if name.startswith('PRIMARY') or name == '2 letters':
        for c in cs:
            o = [w for d, w in O if d == c]; h = sum(k[c] in w for w in o)
            print('   %s %s %d/%d %s' % (c, k[c], h, len(o), K[c][1]))
