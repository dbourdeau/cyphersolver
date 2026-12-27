"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against reading.md.
docs/_replay.py compares Latin letters, so key values and reading are both written in one fixed Latin code (LAT, only for the comparison).
The value of a digit is its first letter in key.tsv; the other letters it can stand for are declared in POLYPHONY."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); P = lambda f: open(os.path.join(HERE, f), encoding='utf8').read()
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
LAT = dict(zip('ابتجحدرزسشصضطعفقكلمنهويثخذظغ', 'a b t g h d r z s c p x u o f q k l m n e w i tz xz dz uz oz'.split()))
K = {l.split('\t')[0]: l.split('\t')[1].split() for l in P('key.tsv').splitlines() if l and l[0] != '#'}
POLYPHONY = {d: [LAT[x] for x in v[1:]] for d, v in K.items()}
def mechanical():
    return [(l.split()[0], [[(d, LAT[K[d][0]]) for g in l.split()[1:] for d in g[::-1]]]) for l in P('transcription.txt').splitlines() if l and l[0] != '#']
def reading():
    t = re.search(r'<!-- text -->(.*?)<!-- /text -->', P('reading.md'), re.S).group(1).strip().split('\n\n')
    return {n: ''.join(LAT.get(c, c) for c in x) for n, x in zip(('formula', 'signature'), t)}
