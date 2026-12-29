"""Adapter for docs/_replay.py: the key on transcription.txt against the readings. The cipher does not divide words;
words.tsv says which numbers belong to which word and gives the reading of each. A number without a value has None.
An unread word is given to the replay as one hole sign (#) per letter of the key output, so the alignment keeps its place;
a mended word is given in brackets as a whole, since the clear copy of the time gives the whole word."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'words.tsv (set into reading_1918-08-10.md, reading_1918-09-21.md, reading_1918-09-30.md)'}


def mechanical():
    K = decode.key()
    return [(d, [[(u, decode.fold(K[u]) if u in K else None)] for u in decode.units(d)]) for d in decode.DOCS]


def reading():
    K = decode.key()
    def one(w):
        if w['status'] == 'hole' and w['reading'] == '[..]':
            return '#' * len(decode.out(w['cipher'], K))
        if w['status'] == 'mended':          # the whole word is given by the clear copy: mark it whole
            return '[' + w['reading'].replace('[', '').replace(']', '') + ']'
        return w['reading']
    return {d: ' '.join(one(w) for w in decode.words(d)) for d in decode.DOCS}
