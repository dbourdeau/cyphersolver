"""Adapter for docs/_replay.py: key.tsv on transcription_<date>.txt against reading_<date>.md, word by word.

Initials in { } are left out on both sides, as in decode.py. Printed ö has a second value, ö (POLYPHONY; NOTES, "The key").
The letter a has no value in the key."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {'ö': ['ö']}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_<date>.txt', 'reading': 'reading_<date>.md'}

_spec = importlib.util.spec_from_file_location('karlshamn1881_decode', os.path.join(HERE, 'decode.py'))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [(k, [[(c, _d.KEY.get(c)) for c in w.lower() if c not in "'’-"] for w in _d.words(v)])
            for k, v in _d.texts('transcription', 'txt').items()]


def reading():
    return {k: ' '.join(_d.words(v)) for k, v in _d.texts('reading', 'md').items()}
