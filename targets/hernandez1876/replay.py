"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md, one label per telegram. The cipher
runs on without word division, so words are counted over the words of the reading. Clear words are in { } in both
files and are left out; the line under each heading is a caption. A superfluous sign ( ) is given no key value."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    return [(lab, decode.runs(t)) for lab, pg, t in decode.rows('transcription.txt')]


def reading():
    return {lab: ' '.join(words) for lab, words in decode.reading_words().items()}
