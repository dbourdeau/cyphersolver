"""Adapter for docs/_replay.py: key.tsv applied to cipher.txt, against reading.txt. {word} = proposed, shown here as [word]."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}
lines = lambda n: [l.split('\t') for l in (HERE / n).read_text(encoding='utf-8').splitlines() if l.strip()]
KEY = dict(lines('key.tsv')[1:])


def mechanical():
    # numbers printed as figures are clear text and are left out; the 2 of "2bwrok" is a sign without a value
    return [(r[0], [[(c, KEY.get(c)) for c in w.lower() if c.isalnum()] for w in r[4].split() if not w.strip('.,').isdigit()])
            for r in lines('cipher.txt')]


def reading():
    return {a: re.sub(r'\b\d+\b', ' ', b.replace('{', '[').replace('}', ']')) for a, b in lines('reading.txt')}
