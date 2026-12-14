"""Adapter for docs/_replay.py: the reading key (key.json) applied to the corrected transcription (transcription.txt),
against the "## Reading" section of reading_it.md.

    python docs/_replay.py noceto1537 --check

The cipher has no word division, so words are counted over the words of the reading. Letter groups give their letter,
the four word groups (14 che, 16 non, 18 in, 91 et) their word; the name codes 21, 22 and 35, the group 96 and the
blotted group have no value.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify import lines_of, reading_key  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading_it.md'}


def mechanical():
    _, key = reading_key()
    return [('c71r', [[(g, key[g][1])] for line in lines_of('transcription.txt') for g in line])]


def reading():
    text = open(os.path.join(HERE, 'reading_it.md'), encoding='utf-8').read()
    return {'c71r': text.split('## Reading', 1)[1]}
