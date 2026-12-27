"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md, one label per telegram. The
encipherers sometimes ran two words together (FMBKSUG = al señor, KSFICUS = en avión), so words are counted over
the words of the reading. Clear words are in { } in reading.md and are left out; the parenthesised line under each
heading is a caption."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    out = {}
    for lab, pg, g in decode.rows('transcription.txt'):
        for group in g.split():
            group = group.replace('-', '')
            out.setdefault(lab, []).append([(c, decode.KEY.get(c)) for c in group])
    return list(out.items())


def reading():
    return {lab: ' '.join(words) for lab, words in decode.reading_words().items()}
