import re, collections, math, itertools, sys
sys.path.insert(0, '.')
from metre import bare
C = 'C:/Users/dbour/cypher/lang/corpora/ar-classical-poetry.txt'
slots = [r'.[مت][نيت]', r'.[رل][ين][فبقن]', r'عاد', r'بالم..ه|بالم.', r'.ه', r'[تن]ل.', r'ال.رار.|ال.ر.ر.', r'ي.|.ي.', r'ابن', r'[ثت]اير']
rx = [re.compile(s) for s in slots]
uni = collections.Counter(); big = collections.Counter()
for l in open(C, encoding='utf8'):
    ws = [bare(w) for w in l.split()]
    ws = [w for w in ws if w]
    uni.update(ws)
    for a, b in zip(ws, ws[1:]):
        big[a, b] += 1
print('vocab', len(uni))
cand = [[w for w in uni if r.fullmatch(w) and uni[w] >= 3] for r in rx]
for s, c in zip(slots, cand):
    print(s, len(c), ' '.join(sorted(c, key=lambda w: -uni[w])[:25]))
# adjacent pairs that occur
def pairs(i, j, top=25):
    out = [(big[a, b], a, b) for a in cand[i] for b in cand[j] if big[a, b] > 0]
    out.sort(reverse=True)
    print('--', slots[i], '+', slots[j], ':', '  '.join('%s %s (%d)' % (a, b, n) for n, a, b in out[:top]))
pairs(0, 1); pairs(1, 2)
# عاد + بالم..ه (joined) and عاد + بالم. + .ه
j1 = [w for w in cand[3] if len(w) == 7]; j2 = [w for w in cand[3] if len(w) == 5]
print('-- عاد +', '  '.join('%s (%d)' % (w, big['عاد', w]) for w in sorted(j1 + j2, key=lambda w: -big['عاد', w])[:30] if big['عاد', w]))
print('-- بالم..ه + [تن]ل.:', '  '.join('%s %s (%d)' % (a, b, big[a, b]) for a in j1 for b in cand[5] if big[a, b]))
pairs(4, 5); pairs(5, 6); pairs(6, 7); pairs(7, 8)
print('-- X ابن:', '  '.join('%s (%d)' % (w, big[w, 'ابن']) for w in sorted(cand[7], key=lambda w: -big[w, 'ابن'])[:30] if big[w, 'ابن']))
print('-- ال.رار. + ابن:', '  '.join('%s (%d)' % (w, big[w, 'ابن']) for w in cand[6] if big[w, 'ابن']))
print('-- بالم..ه freq:', '  '.join('%s (%d)' % (w, uni[w]) for w in sorted(j1, key=lambda w: -uni[w])[:40]))
print('-- ال.رار. freq:', '  '.join('%s (%d)' % (w, uni[w]) for w in sorted(cand[6], key=lambda w: -uni[w])[:30]))
