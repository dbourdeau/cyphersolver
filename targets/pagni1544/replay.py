"""Replay adapter for docs/_replay.py: key.tsv applied to transcription.txt, compared with the text of reading.md. A word code
counts as one unit whose value is the word."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription.txt'], 'reading': ['reading.md']}


def _lines(name):
    return [l for l in (HERE / name).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


def mechanical():
    k = {r.split('\t')[0]: r.split('\t')[1].strip('[]') for r in _lines('key.tsv')}
    return [('c. 42v', [[(s, k.get(s)) for l in _lines('transcription.txt') for s in l.split(':', 1)[1].split()]])]


def reading():
    return {'c. 42v': _lines('reading.md')[-1]}
