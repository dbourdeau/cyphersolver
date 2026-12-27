"""Adapter for docs/_replay.py: transcription.txt under key.tsv (decode.py) against the two cipher texts (between the brackets ⟦ ⟧) of reading.md. The code does not mark word division. Stops and numbers in clear are left out."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as _d
sys.path.remove(HERE)

DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
NAMES = {'A': '16 January 1815', 'B': '20 May 1815'}


def mechanical():
    out = {n: [] for n in NAMES.values()}
    for label, g, v in _d.units(_d.key()):
        if g[0] != '1205' and v not in _d.STOPS:
            out[NAMES[label[0]]].append((' '.join(g), v))
    return [(n, [u]) for n, u in out.items()]


def reading():
    with open(os.path.join(HERE, 'reading.md'), encoding='utf-8') as f:
        return dict(zip(NAMES.values(), re.findall('⟦(.*?)⟧', ''.join(l for l in f if not l.startswith('# ')), re.S)))
