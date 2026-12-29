"""Adapter for docs/_replay.py: key.tsv on transcription_1877-10-31.txt against reading_1877-10-31.md, word by word."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_1877-10-31.txt', 'reading': 'reading_1877-10-31.md'}

_spec = importlib.util.spec_from_file_location('siebengebirge1877_decode', os.path.join(HERE, 'decode.py'))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [(_d.DATE, [[(c, _d.KEY[c]) for c in w.lower()] for w in _d.words(_d.lines(SOURCES['transcription']))])]


def reading():
    return {_d.DATE: ' '.join(_d.words(_d.lines(SOURCES['reading'])))}
