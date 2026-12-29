"""Adapter for docs/_replay.py: key.tsv on transcription_1885-08-17.txt against reading_1885-08-17.md, word by word."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_1885-08-17.txt', 'reading': 'reading_1885-08-17.md'}

_spec = importlib.util.spec_from_file_location('bonn1885_decode', os.path.join(HERE, 'decode.py'))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [(k, [[(u, _d.KEY.get(u)) for u in _d.split_units(w.lower())] for w in _d.words(v)])
            for k, v in _d.texts('transcription', 'txt').items()]


def reading():
    return {k: ' '.join(_d.words(v)) for k, v in _d.texts('reading', 'md').items()}
