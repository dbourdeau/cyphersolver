"""Adapter for docs/_replay.py: transcription.txt under key.tsv (decode.py) against the cipher part (between the brackets ⟦ ⟧) of reading.md. The cipher runs on without word division."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as _d
sys.path.remove(HERE)

DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    k = _d.key()
    return [('letter', [[(s, k[s.rstrip('?')]) for _, t in _d.lines() for s in t if s != '.' and k[s.rstrip('?')] != '.']])]


def reading():
    with open(os.path.join(HERE, 'reading.md'), encoding='utf-8') as f:
        s = ''.join(l for l in f if not l.startswith('#'))
    return {'letter': ' '.join(re.findall('⟦(.*?)⟧', s, re.S))}
