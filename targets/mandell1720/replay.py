"""Adapter for docs/_replay.py: the transcription under key.tsv (decode.py) against the cipher part (between the brackets ⟦ ⟧) of
reading.md. The code does not mark word division; the words are those of words.tsv, so the figures can be compared with decode.py."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription.txt'], 'reading': ['reading.md']}


def mechanical():
    return [('letter', [[(' '.join(k), v) for k, v in _d.units(g)] for _, g, _ in _d.words()])]


def reading():
    with open(os.path.join(HERE, 'reading.md'), encoding='utf-8') as f:
        s = f.read().split('\n\n', 2)[2]
    return {'letter': ' '.join(re.findall(r'⟦([^⟧]*)⟧', s))}
