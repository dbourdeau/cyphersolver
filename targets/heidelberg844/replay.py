"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against reading.md."""
import pathlib

H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    key = dict(r.split('\t')[:2] for r in (H / 'key.tsv').read_text(encoding='utf8').splitlines()[1:])
    rows = [r.split() for r in (H / 'transcription.txt').read_text(encoding='utf8').splitlines()
            if r.strip() and not r.startswith('# Cod')]
    return [('f11r', [[(s, key.get(s.strip('()'))) for s in r] for r in rows])]


def reading():
    return {'f11r': (H / 'reading.md').read_text(encoding='utf8').strip().splitlines()[-1]}
