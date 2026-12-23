"""Replay adapter for docs/_replay.py: key.tsv applied to transcription.txt, compared with the last line of reading.md."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription.txt'], 'reading': ['reading.md']}


def _lines(name):
    return [l for l in (HERE / name).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


def mechanical():
    k = {r.split('\t')[0]: r.split('\t')[1] for r in _lines('key.tsv')[1:]}
    words = [[(s, k.get(s)) for s in w.split()] for l in _lines('transcription.txt') for w in l.split(' ', 1)[1].split(' / ')]
    return [('card', words)]


def reading():
    return {'card': _lines('reading.md')[-1]}
