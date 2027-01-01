"""Adapter for docs/_replay.py: key.tsv on the transcription against the reading. The word tables say which signs belong
to which word (the page divides words only in part). A sign without a value has None."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_0906.txt, transcription_0914.txt', 'reading': 'reading_0906.md, reading_0914.md'}


def mechanical():
    K = decode.key()
    return [(d.strip('_') or '0921', [[(u, K.get(u)) for u in decode.units(w['cipher'])] for w in decode.words(d)]) for d in decode.DOCS]


def reading():
    # word° = given by a clear text of the time, not by the letters: marked, like [ ]
    return {d.strip('_') or '0921': re.sub(r'([^\W\d_]+)°', r'[\1]', decode.plain(d)) for d in decode.DOCS}
