#!/usr/bin/env python3
"""Adapter for docs/_replay.py: signs.tsv applied to words.tsv. The letters are named by Latin letters that docs/_replay.py does not fold together. A sign with several values has its commonest one as the key's and the others in POLYPHONY."""
import os, sys, importlib.util, collections
H = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('arabe2828signs_build', os.path.join(H, 'build.py')); B = importlib.util.module_from_spec(s); s.loader.exec_module(B)
DIVIDED = True
SOURCES = {'key': 'signs.tsv', 'transcription': 'transcription.txt', 'reading': 'words.tsv'}
AR = 'القرظومكزبهحجغنطيستصفع'                       # the 22 letters that occur; one Latin letter each, without i, j and v
L = dict(zip(AR, 'abcdefghklmnopqrstuwxyz')); L['ى'] = L['ي']
_c = collections.defaultdict(collections.Counter)
for r in B.ROWS:
    for sg, l in B.pairs(r):
        if sg and l != '?' and '[' not in l: _c[sg][l] += 1
VAL = {k: v.most_common(1)[0][0] for k, v in _c.items()}
VAL['5'] = 'ن'                                              # once each: n (f. 142r) and h (f. 76v)
POLYPHONY = {k: [L[x] for x in v if x != VAL[k]] for k, v in _c.items() if len(v) > 1}
def mechanical():
    out = {}
    for r in B.ROWS: out.setdefault(r['ref'].split('.')[0], []).append([(x, L[VAL[x]] if x in VAL else None) for x in r['signs'].split()])
    return list(out.items())
def reading():
    out = {}
    for r in B.ROWS:
        w = ''
        for sg, l in B.pairs(r): w += '#' if l == '?' else '[' + L[l[1]] + ']' if '[' in l else L[l]
        out.setdefault(r['ref'].split('.')[0], []).append(w)
    return {k: ' '.join(v) for k, v in out.items()}
