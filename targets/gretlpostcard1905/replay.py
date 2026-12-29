"""Adapter for docs/_replay.py: key.tsv on the numbers of transcription.txt against the words in CAPITALS of reading.md."""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def rows(name):
    return [l for l in (HERE / name).read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']


def mechanical():
    key = dict(l.split('\t')[:2] for l in rows('key.tsv')[1:])
    return [('card', [[(n, key[n.rstrip('"')]) for n in w.split('.')] for l in rows('transcription.txt') for w in l.strip().split(' / ')])]


def reading():
    # the paragraph with the message; the plain handwriting in it is not in capitals
    text = next(l for l in rows('reading.md') if l.startswith('LIEBER'))
    return {'card': ' '.join(w for w in text.split() if re.search(r'[A-Z]', w) and w == w.upper())}
