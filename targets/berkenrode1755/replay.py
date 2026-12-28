"""Adapter for docs/_replay.py: each letter's transcription under the values that the OTHER letters give (decode.py),
against the reading that decode.py writes. A unit is one clerk's word or phrase (1756aug_words.tsv), or for 19 Oct 1755
one group or one run of letter groups. A unit with a group that has no value is passed to the replay as unread ([...]); a unit
whose values give another word than the clerk's is passed as the clerk's word in [ ]; a clerk's word with no group is
passed in [ ] and counted by the replay as added."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['key.tsv'], 'transcription': [x + '_transcription.txt' for x in _d.LETTERS],
           'reading': [x + '_reading.md' for x in _d.LETTERS]}


def mechanical():
    out = []
    for x in _d.LETTERS:
        g, line = _d.groups(x), []
        for idx, clear, vals, st in _d.judged(x):
            if not idx:
                continue
            if st == 'open':                      # one open unit, as docs/_replay.py expects of an open code
                line.append([('-'.join(g[i] for i in idx), None)])
            else:
                line.append([(g[i], _d.shown(v)) for i, v in zip(idx, vals)])
        out.append((x, line))
    return out


def reading():
    out = {}
    for x in _d.LETTERS:
        words = []
        for idx, clear, vals, st in _d.judged(x):
            if st == 'given':
                words.append(' '.join(_d.shown(v) for v in vals))
            elif st == 'other':
                words.append('[' + clear + ']')
            elif st == 'added':                   # in [ ]: the clerk's word, carried by no group
                words.append('[' + clear + ']')
            else:
                words.append('[...]')
        out[x] = ' '.join(words)
    return out
