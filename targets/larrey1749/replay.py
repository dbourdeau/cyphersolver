"""Adapter for docs/_replay.py: transcription.txt under key.tsv against reading.md (the text between the brackets ⟦ ⟧). The code does not mark
word division; the words are those of words.tsv, and a number that stands for a phrase is one word."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.modules.pop('count', None)
import count as _c
import decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    k = _d.key()
    return [('A', [[(g, k[g].replace('_', '') if g in k else None) for g in w['groups'].split()] for w in _c.words()])]


def reading():
    with open(os.path.join(HERE, 'reading.md'), encoding='utf-8') as f:
        s = f.read()
    return {'A': s[s.rindex('⟦') + 1:s.rindex('⟧')]}
