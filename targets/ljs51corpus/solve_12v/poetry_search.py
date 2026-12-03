"""Isomorph search of 12v.8 and 12v.11 against the classical Arabic poetry corpus (lang ar-classical-poetry).
A window of consecutive words (running across verse ends) fits when every word length equals its group length and one
consistent one-to-one sign->letter map covers the whole window. Near hits: lengths exact, at most 2 map conflicts."""
import re, sys
from collections import defaultdict
CH = {
 '12v.8':  "S1 S2 S3 S4 S5 S6 | S7 S8 S3 S7 S3 | S5 S4 S9 S6 | S3 S10 S11 S12 S7 | S13 S12 S7 S5 | S10 S3 S6 S12 S7 | S7 S5 | S14 S12 S15 S5 | S15 S1 S2 S16 S17 S7",
 '12v.11': "S1 S2 S3 S4 | S5 S4 | S6 S4 | S7 S8 S9 S3 S10 | S11 S12 S13 S13 | S6 S14 S15 | S6 S16 | S7 | S10 S2 S4 S1 | S5 S4 S13 S17 | S9 S14",
}
DIA = re.compile('[ً-ْٰـ]')
TR = str.maketrans('أإآٱىةؤئ', 'ااااي' 'ه' 'وي')
AR = re.compile('[ء-ي]+')
def words(line):
    return [w for w in (DIA.sub('', x).translate(TR).replace('ء', '') for x in AR.findall(line)) if w]
def conflicts(groups, ws):
    m, r, bad = {}, {}, 0
    for g, w in zip(groups, ws):
        for s, c in zip(g, w):
            a = m.setdefault(s, c); b = r.setdefault(c, s)
            if a != c or b != s: bad += 1
    return bad
specs = {}
for cid, line in CH.items():
    groups = [g.split() for g in line.split('|')]
    specs[cid] = (groups, [len(g) for g in groups])
stream, where = [], []
for i, line in enumerate(open('lang/corpora/ar-classical-poetry.txt', encoding='utf8')):
    for w in words(line):
        stream.append(w); where.append(i)
print('words', len(stream), file=sys.stderr)
lens = [len(w) for w in stream]
for cid, (groups, L) in specs.items():
    n = len(L); hits = []
    for i in range(len(stream) - n + 1):
        if lens[i] != L[0] or lens[i:i+n] != L: continue
        ws = stream[i:i+n]; c = conflicts(groups, ws)
        if c <= 2: hits.append((c, where[i], ' '.join(ws)))
    hits.sort()
    print(f'\n{cid} {L}: {len(hits)} windows with <=2 conflicts; exact (0): {sum(h[0]==0 for h in hits)}')
    for h in hits[:40]: print(h)
