"""Adapter for docs/_replay.py: key.json (25-letter German Caesar +1, decode -1) on transcription_1885-09-13.txt against reading_1885-09-13.md."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {"key": "key.json", "transcription": "transcription_1885-09-13.txt", "reading": "reading_1885-09-13.md"}

_spec = importlib.util.spec_from_file_location("bt1885_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    ct = _d.load_cipher_words()
    words = [[(ch, _d.decode_token(ch)) for ch in cw] for cw in ct]
    return [("1885-09-13", words)]


def reading():
    return {"1885-09-13": " ".join(_d.load_reading_words())}
