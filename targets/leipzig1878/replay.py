"""Adapter for docs/_replay.py: key.tsv on transcription_<date>.txt against reading_<date>.md, word by word.

Names cut short with stars or dots (O******, J.......dk, E........dk) are left out on both sides, as in decode.py."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_<date>.txt', 'reading': 'reading_<date>.md'}

_spec = importlib.util.spec_from_file_location('leipzig1878_decode', os.path.join(HERE, 'decode.py'))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [(k, [[(c, _d.KEY.get(c)) for c in w.lower()] for w in _d.words(v)])
            for k, v in _d.texts('transcription', 'txt').items()]


def reading():
    return {k: ' '.join(_d.words(v)) for k, v in _d.texts('reading', 'md').items()}
