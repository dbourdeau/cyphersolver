"""Adapter for docs/_replay.py: the key on transcription.txt against the readings. The cipher does not divide words;
words.tsv says which numbers belong to which word and gives the reading of each. A number without a value has None.
An unread word is given to the replay as one hole sign (#) per letter of the key output, so the alignment keeps its place."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': '../key.tsv', 'transcription': 'transcription.txt', 'reading': 'words.tsv (set into reading_1871-12-28.md, reading_1872-01-14.md, reading_1872-01-15.md)'}


def mechanical():
    K = decode.key()
    return [(d, [[(u, decode.fold(K[u]) if u in K else None)] for u in decode.units(d)]) for d in decode.DOCS]


def reading():
    K = decode.key()
    return {d: ' '.join('#' * len(decode.out(w['cipher'], K)) if w['status'] == 'hole' and w['reading'] == '[..]' else w['reading']
                        for w in decode.words(d)) for d in decode.DOCS}
