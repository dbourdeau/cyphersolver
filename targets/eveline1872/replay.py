"""Adapter for docs/_replay.py: key.json (5-column vertical word transposition + digraph-preserving reversal) on transcription_1872-04-06.txt against reading_1872-04-06.md."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {"key": "key.json", "transcription": "transcription_1872-04-06.txt", "reading": "reading_1872-04-06.md"}

_spec = importlib.util.spec_from_file_location("eveline1872_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    dec_rows = _d.untranspose(_d.load_cipher_words())
    # Each word in reading order is represented by (cipher_word, decoded_word)
    return [("1872-04-06", [[(cw, pt)] for _, _, cw, pt in dec_rows])]


def reading():
    return {"1872-04-06": " ".join(_d.load_reading_words())}
