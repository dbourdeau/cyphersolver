"""Adapter for docs/_replay.py: one unit per letter."""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as D
sys.path.remove(str(HERE))

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['key.tsv'], 'transcription': ['transcription.txt'], 'reading': ['reading.md']}


def mechanical():
    return [('exhibit-a', [[(c, D.turn(c)) for c in w] for _, w in D.words()])]


def reading():
    body = (HERE / 'reading.md').read_text(encoding='utf-8').split('\n\n')[-1]
    return {'exhibit-a': body}
