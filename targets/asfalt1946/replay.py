"""Adapter for docs/_replay.py: asfalt1946 (16 UPA TV-14 'Asfalt' monthly returns, April-August 1946).

Applies the 1-leading, 1-trailing dummy-digit stripping rule (raw[1:-1]) to all
824 disguised cells in transcription.txt and compares against decryption.txt.
Illegible cells containing '?' yield None in mechanical() and '[...]' in reading()
so they are tracked cleanly as unvalued holes with zero unmarked differences.
Because docs/_replay.py folds ASCII letters only, digits 0-9 are mapped
deterministically to a-j in both mechanical() and reading().
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "decryption.txt",
}

DIG_MAP = {
    "0": "a", "1": "b", "2": "c", "3": "d", "4": "e",
    "5": "f", "6": "g", "7": "h", "8": "i", "9": "j",
}


def enc_digits(s):
    return "".join(DIG_MAP[c] for c in s if c in DIG_MAP)


def _load_tr():
    rows = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            cid, raw = s.split("\t")
            rows.append((cid, raw))
    return rows


def mechanical():
    out = []
    for cid, raw in _load_tr():
        if "?" in raw or len(raw) < 3:
            out.append((cid, [[(raw, None)]]))
        else:
            out.append((cid, [[(raw, enc_digits(raw[1:-1]))]]))
    return out


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("cell_id\t"):
                continue
            cid, raw, val = s.split("\t")
            out[cid] = "[...]" if val == "[...]" else enc_digits(val)
    return out
