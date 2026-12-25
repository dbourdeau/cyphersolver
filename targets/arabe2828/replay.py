#!/usr/bin/env python3
"""Adapter for docs/_replay.py. One digit stands for two to four letters, so the comparison runs the other way round: the reading is put
back into digits with key.tsv and compared with the digits on the page. Digits are named a..i for 1..9 (docs/_replay.py folds j into i,
so 9 is k). [ ] marks what was supplied or corrected here;
the three digits the scribe wrote twice, in { } in transcription.txt, are left out."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'words.tsv'}
N = dict(zip('123456789', 'abcdefghk'))

def _b():
    import importlib.util
    s = importlib.util.spec_from_file_location('arabe2828_build', os.path.join(H, 'build.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def mechanical():
    b = _b(); out = {}
    for r in b.ROWS:
        out.setdefault(r['ref'][:4], []).append([(d, N.get(d)) for d in re.sub(r'\{.*?\}', '', r['digits']).split()])
    return list(out.items())

def reading():
    b = _b(); out = {}
    for r in b.ROWS:
        w = ''.join('[%s]' % N[b.DIG[c]] if m else N[b.DIG[c]] for c, m in b.letters(r))
        out.setdefault(r['ref'][:4], []).append(w)
    return {k: ' '.join(v) for k, v in out.items()}
