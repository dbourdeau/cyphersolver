#!/usr/bin/env python3
"""Adapter for docs/_replay.py: signs.tsv applied to words.tsv. The letters are named by Latin letters that docs/_replay.py does not fold together. The leaf stands for d and dh, which differ only by a dot; both count as one letter here."""
import os, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('arabe44_build', os.path.join(H, 'build.py')); B = importlib.util.module_from_spec(s); s.loader.exec_module(B)
DIVIDED = True
SOURCES = {'key': 'signs.tsv', 'transcription': 'transcription.txt', 'reading': 'words.tsv'}
AR = 'ادذكريبعلمسنقغفحخطوجزته'
L = dict(zip(AR, 'abcdefghklmnopqrstuwxyz'))
L['ذ'] = L['د']   # one sign, as in script without dots; the reader adds the dot
VAL = {k: v[0] for k, v in B.KEY.items()}
def mechanical():
    out = {}
    for r in B.ROWS: out.setdefault(r['ref'].split('.')[0], []).append([(x, L[VAL[x]]) for x in r['signs'].split()])
    return list(out.items())
def reading():
    out = {}
    for r in B.ROWS: out.setdefault(r['ref'].split('.')[0], []).append(''.join('[%s]' % L[c] if m else L[c] for _, c, m in B.pairs(r)))
    return {k: ' '.join(v) for k, v in out.items()}
