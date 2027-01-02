"""Adapter for docs/_replay.py: key.tsv on the cipher words of transcription.txt against reading.md."""
import importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('benessa1530_decode', os.path.join(HERE, 'decode.py'))
_d = importlib.util.module_from_spec(_s); _s.loader.exec_module(_d)
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    K = _d.key()
    return [(t, [[(c, None if v == '?' else v) for c, v in _d.units(K, w)] for _, w in L]) for t, L in _d.words().items()]


def reading(): return _d.readings()
