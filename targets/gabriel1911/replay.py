"""Adapter for docs/_replay.py: decode.py applies the key to the transcription; reading.md is the reading."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + HERE.name, HERE / 'decode.py')
decode = importlib.util.module_from_spec(_s)
_s.loader.exec_module(decode)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    return decode.mechanical()


def reading():
    return decode.reading()
