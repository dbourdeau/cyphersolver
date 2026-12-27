"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md, one label per message. The cipher
runs on without word division, so words are counted over the words of the reading in the cipher runs. Clear words
are in { } in reading.md and are left out on both sides. A number the key leaves open (13, 46, 71) and the number
lost under the punch hole have no value; the reading marks every word that holds one [ ]. For a doubtful figure the
first shape in transcription.txt is used."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    out = []
    for lab in ('no997', 'no79', 'no1'):
        words = [[(v, decode.KEY.get(v) if v != '??' else None) for v, d in x]
                 for kind, x in decode.segments(lab) if kind == 'n']
        out.append((lab, words))
    return out


def reading():
    return {lab: ' '.join(w for run in runs for w in run) for lab, runs in decode.reading_runs().items()}
