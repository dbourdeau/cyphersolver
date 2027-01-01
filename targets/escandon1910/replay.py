"""Adapter for docs/_replay.py: the key table on the copied sheets against the readings (cipher words only)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
_s = importlib.util.spec_from_file_location('decode_' + os.path.basename(os.path.dirname(os.path.abspath(__file__))),
                                            os.path.join(os.path.dirname(os.path.abspath(__file__)), 'decode.py'))
decode = importlib.util.module_from_spec(_s); _s.loader.exec_module(decode)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'dudout/ (the sheet files named in decode.py)', 'reading': 'texts/<doc>_reading.md'}


def mechanical():
    K = decode.key()
    return [(d, [[(g, K.get(g)) for c, p in decode.parts(d) if not c for g in p]]) for d in decode.DOCS]


def reading():
    return {d: ' '.join(decode.cipher_words(d)) for d in decode.DOCS}
