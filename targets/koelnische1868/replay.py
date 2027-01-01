"""Adapter for docs/_replay.py: key.tsv on transcription_<date>.txt against reading_<date>.md."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": [
        "transcription_1868-02-20.txt",
        "transcription_1868-02-28.txt",
        "transcription_1869-02-27.txt",
        "transcription_1871-02-25.txt",
        "transcription_1871-05-10.txt",
    ],
    "reading": [
        "reading_1868-02-20.md",
        "reading_1868-02-28.md",
        "reading_1869-02-27.md",
        "reading_1871-02-25.md",
        "reading_1871-05-10.md",
    ],
}

_spec = importlib.util.spec_from_file_location("koelnische1868_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    out = []
    for did in _d.DOCS:
        words = [[(t, _d.KEY.get(t)) for t in ts] for is_c, ts, _ in _d.parse_doc_segments(did) if not is_c]
        out.append((did, words))
    return out


def reading():
    return {did: " ".join(_d.reading_cipher_words(did)) for did in _d.DOCS}

# Notices added on 31 December 2026 (issue #5752), read by decode_b.py with their own key files
_sb = importlib.util.spec_from_file_location("koelnische1868_decode_b", os.path.join(HERE, "decode_b.py"))
_b = importlib.util.module_from_spec(_sb)
_sb.loader.exec_module(_b)
_mechanical, _reading = mechanical, reading


def mechanical():
    return _mechanical() + [(d, [[(t, None if v == "?" else v) for t, v in zip(w, o)] for w, _, o in _b.pairs(d)])
                            for d in _b.DOCS]


def reading():
    return {**_reading(), **{d: " ".join(_b.reading_words(d)) for d in _b.DOCS}}
