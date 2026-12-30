"""Adapter for docs/_replay.py: decode.py applies the key to the transcription; reading.md is the reading."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + HERE.name, HERE / 'decode.py')
decode = importlib.util.module_from_spec(_s)
_s.loader.exec_module(decode)
DIVIDED = False
# w and u look alike in this hand (ui = wi, uy = wy)
POLYPHONY = {'Pu': ['pw'], 'cu': ['cw'], 'dtu': ['dtw'], 'du': ['dw'], 'dłu': ['dłw'], 'gu': ['gw'], 'iu': ['iw'], 'iutr': ['iwtr'], 'iuż': ['iwż'], 'mu': ['mw'], 'nu': ['nw'], 'oru': ['orw'], 'ru': ['rw'], 'tu': ['tw'], 'ucie': ['wcie'], 'uda': ['wda'], 'ui': ['wi'], 'ut': ['wt'], 'utr': ['wtr'], 'uy': ['wy'], 'uła': ['wła'], 'uło': ['wło'], 'zu': ['zw'], 'łut': ['łwt']}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_4680.txt', 'reading': 'reading.md'}


def mechanical():
    return decode.mechanical()


def reading():
    return decode.reading()
