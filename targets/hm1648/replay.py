"""Adapter for docs/_replay.py: key.txt applied to transcription.txt, against french.txt.

The cipher runs on without word division. Clear words are passed through as anchors and not counted. Groups with no
value are holes, written <n> in french.txt. The one letter in [ ] is the tentative value of 26".
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {'key': 'key.txt', 'transcription': 'transcription.txt', 'reading': 'french.txt'}
POLYPHONY = {}


def mechanical():
    key = dict(l.split() for l in (HERE / 'key.txt').read_text().splitlines() if l and not l.startswith('#'))
    word = []
    for line in (HERE / 'transcription.txt').read_text().splitlines():
        for t in line.split()[1:]:
            if t.startswith('['):
                word.append((None, t[1:-1].replace('_', ' ')))
            else:
                v = key[t]
                word.append((t, None if v == '-' else v.rstrip('?')))
    return [('letter', [word])]


def reading():
    return {'letter': re.sub(r'<\d+>', ' # ', (HERE / 'french.txt').read_text(encoding='utf-8'))}
