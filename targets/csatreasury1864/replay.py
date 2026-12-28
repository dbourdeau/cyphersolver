"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md, one label per telegram. Groups do
not always match words (FLAGOF = flag of; I ONDQ = bonds), so words are counted over the words of the reading.
Clear words are in { } in reading.md and are left out; the line under each heading is a caption. A superfluous or
struck letter is given no key value (the key does not move on it)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    return [(lab, decode.units(lab, t)) for lab, pg, t in decode.rows('transcription.txt')]


def reading():
    return {lab: ' '.join(words) for lab, words in decode.reading_words().items()}
