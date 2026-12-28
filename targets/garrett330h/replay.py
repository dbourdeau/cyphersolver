#!/usr/bin/env python3
"""Adapter for docs/_replay.py. The dots are not always written, so the comparison runs in digits: the reading is put back into
digits with key.tsv and compared with the digits on the page (1..9 named a..h, k). [ ] marks the letter lost in the wormhole."""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.txt'}
N = dict(zip('123456789', 'abcdefghk'))
WORDS = {'f157a': 'بتاريخ سابع رجب سنت ستعش وتسعمايه', 'f2a': 'ستعش تسعماي[ه]'}
def _dig():
    d = {}
    for l in open(os.path.join(H, 'key.tsv'), encoding='utf-8').read().splitlines()[1:]:
        c = l.split('\t')
        for x in c[1:]: d[x] = c[0]
    return d
def _signs():
    out = {}
    for l in open(os.path.join(H, 'transcription.txt'), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        k, t = l.rstrip('\n').split('\t'); out[k] = [x[0] for x in t.split() if x not in '|/']
    return out
def mechanical():
    res = []
    for k, s in _signs().items():
        i = 0
        for w in WORDS[k].split():
            n = len(re.sub(r'[\[\]]', '', w)); g = s[i:i + n]; i += n
            res.append((k + ' ' + re.sub(r'[\[\]]', '', w), [[(x, N.get(x)) for x in g]]))
    return res
def reading():
    txt = open(os.path.join(H, 'reading.txt'), encoding='utf-8').read(); d = _dig(); out = {}
    for k, v in WORDS.items():
        assert v in txt, 'reading.txt and replay.py differ'
        for w in v.split():
            out[k + ' ' + re.sub(r'[\[\]]', '', w)] = ''.join(c if c in '[]' else N[d[c]] for c in w)
    return out
