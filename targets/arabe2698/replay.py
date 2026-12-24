"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against reading.md.

docs/_replay.py compares Latin letters, so key values and reading are both written here in one fixed Latin code
(LAT below; it is only for the comparison). POLYPHONY is what key.tsv declares in its third column.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import load_key, lines
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
LAT = dict(zip('ابتثجحخدذرزسصطظعفقكلمنهوي', 'a b t c g h x d z r rz s p u uz o f q k l m n e w y'.split()))
K = load_key()
POLYPHONY = {s: [LAT[x] for x in b] for s, (a, b, g) in K.items() if b}
def lat(t): return ''.join(LAT.get(c, c) for c in t)
def mechanical():
    return [('message', [[(c, LAT[K[c][0]]) for l in lines() for c in l if c != '/']])]
def reading():
    t = open(os.path.join(HERE, 'reading.md'), encoding='utf8').read()
    t = re.search(r'<!-- text -->(.*?)<!-- /text -->', t, re.S).group(1)
    return {'message': lat(re.sub(r'[،.؛:]', ' ', t))}
