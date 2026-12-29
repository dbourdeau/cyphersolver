"""Adapter for docs/_replay.py: register_ivan1946 (Catalogue #13065).

Applies the word-resetting period-6 shift [2, 3, 4, 1, 2, 3] over the
33-letter Ukrainian alphabet (абвгґдеєжзиіїйклмнопрстуфхцчшщюяь) to all
explicitly typed ciphered birthplace entries across complete pages 1-21
in transcription.txt and compares against reading.md.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

ALPH = "абвгґдеєжзиіїйклмнопрстуфхцчшщюяь"
KEY = [2, 3, 4, 1, 2, 3]
N = len(ALPH)

CYR_TO_ASCII = {
    "а": "a", "б": "b", "в": "w", "г": "g", "ґ": "qg", "д": "d", "е": "e", "є": "qe",
    "ж": "zh", "з": "z", "и": "y", "і": "i", "ї": "qi", "й": "qj", "к": "k",
    "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s",
    "т": "t", "у": "u", "ф": "f", "х": "h", "ц": "c", "ч": "ch", "ш": "sh",
    "щ": "shch", "ю": "qu", "я": "qa", "ь": "x",
}


def cyr_to_ascii(s):
    out = []
    for ch in s.lower():
        if ch in CYR_TO_ASCII:
            out.append(CYR_TO_ASCII[ch])
        elif ch in "[] ?":
            out.append(ch)
    return "".join(out)


def _load_tr():
    rows = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            eno, pg, nm, ct = s.split("\t")
            rows.append((f"E{eno}", ct))
    return rows


def mechanical():
    out = []
    for lid, ct in _load_tr():
        mwords = []
        for part in ct.split():
            units = []
            i = 0
            for ch in part.lower():
                if ch == "?":
                    units.append(("?", None))
                    i += 1
                    continue
                if ch not in ALPH:
                    continue
                k = KEY[i % len(KEY)]
                pt = ALPH[(ALPH.index(ch) - k) % N]
                units.append((f"{ch}@{k}", cyr_to_ascii(pt)))
                i += 1
            if units:
                mwords.append(units)
        out.append((lid, mwords))
    return out


def reading():
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        txt = fh.read()
    r_spans = re.findall(r"⟦([^⟧]+)⟧", txt)
    tr = _load_tr()
    assert len(tr) == len(r_spans), f"Span mismatch: {len(tr)} vs {len(r_spans)}"
    out = {}
    for (lid, _), sp in zip(tr, r_spans):
        out[lid] = cyr_to_ascii(sp)
    return out
