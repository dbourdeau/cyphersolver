"""Adapter for docs/_replay.py: key.json (25-letter German Caesar +1, decode -1) on transcription_1854-11-06.txt against reading_1854-11-06.md."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {"key": "key.json", "transcription": "transcription_1854-11-06.txt", "reading": "reading_1854-11-06.md"}

_spec = importlib.util.spec_from_file_location("kz1854_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    ct = _d.load_cipher_words()
    words = [[(ch, _d.decode_token(ch)) for ch in cw] for cw in ct]
    return [("1854-11-06", words)]


def reading():
    return {"1854-11-06": " ".join(_d.load_reading_words())}
