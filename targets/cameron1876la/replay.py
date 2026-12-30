"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

_spec = importlib.util.spec_from_file_location("cameron1876la_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

def mechanical():
    key = _d.load_key()
    words = []
    for ln in _d.load_cipher_lines():
        for cw in ln.split():
            units = [(ch.lower(), key[ch.lower()]) for ch in cw if ch.isalpha()]
            if units:
                words.append(units)
    return [("telegram", words)]

def reading():
    raw = open(os.path.join(HERE, "reading.md"), encoding="utf-8").read()
    m = re.search(r"## Telegram[^\n]*\n\n([^\n]+)", raw)
    return {"telegram": m.group(1).strip() if m else ""}
