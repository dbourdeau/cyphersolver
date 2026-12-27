"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md. The cipher does not divide words;
words.tsv says which signs belong to which word. A sign without a value has None."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    K = decode.key()
    return [('no. 407', [[(u, K.get(u))] for l in decode.lines() for u in decode.units(l)])]


def reading():
    s = '\n'.join(l for l in decode.text('reading.md').splitlines() if l[:1] != '#')
    return {'no. 407': re.sub(r'[{][^}]*[}]', ' ', s)}
