"""Adapter for docs/_replay.py: the key on transcription.txt against the readings. The cipher does not divide words;
words.tsv says which numbers belong to which word. A number without a value has None."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key_garcia.tsv, key_rocha.tsv', 'transcription': 'transcription.txt', 'reading': 'reading_garcia.md, reading_rocha.md'}


def mechanical():
    return [(d, [[(u, decode.key(d).get(u))] for u in decode.units(decode.body(d))]) for d in decode.DOCS]


def reading():
    return {d: re.sub(r'[{][^}]*[}]', ' ', decode.reading(d)) for d in decode.DOCS}
