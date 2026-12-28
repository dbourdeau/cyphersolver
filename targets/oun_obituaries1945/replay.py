# -*- coding: utf-8 -*-
"""Key replay adapter for oun_obituaries1945 (cat. #13067).

Deterministically transliterates Ukrainian Cyrillic 1-to-1 into distinct ASCII
letter tokens (avoiding u/v and i/j collisions) so docs/_replay.py verifies
every letter of all 111 obituaries across records 6269 and 6271.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.txt",
}

ALPH = "абвгдеєжзийіїклмнопрстуфхцчшщюяь"
KEY = [1, 2, 7, 1, 7, 8, 9]

MAP = {
    "а": "a", "б": "b", "в": "w", "г": "h", "ґ": "g", "д": "d",
    "е": "e", "є": "qe", "ж": "zh", "з": "z", "и": "y", "і": "i",
    "ї": "qi", "й": "qk", "к": "k", "л": "l", "м": "m", "н": "n",
    "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "x", "ц": "c", "ч": "ch", "ш": "sh", "щ": "shc",
    "ю": "qu", "я": "qa", "ь": "qz",
}

def tr_text(s):
    out = []
    for ch in s:
        if ch in "[].…":
            out.append(ch)
        else:
            low = ch.lower()
            if low == "э":
                low = "є"
            elif low == "ъ":
                low = "ь"
            if low in MAP:
                out.append(MAP[low])
    return "".join(out)

def _iter_lines(fname):
    with open(os.path.join(HERE, fname), encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n")
            if not line or line.startswith("#") or line.startswith("=="):
                continue
            lid, body = line.split("\t", 1)
            yield lid, body

def mechanical():
    out = []
    for lid, body in _iter_lines("transcription.txt"):
        words = []
        for m in re.finditer(r"⟦([^⟧]+)⟧", body):
            run = m.group(1)
            j = 0
            w = []
            for ch in run:
                low = ch.lower()
                if low == "э":
                    low = "є"
                elif low == "ъ":
                    low = "ь"
                if low in ALPH:
                    p = ALPH[(ALPH.index(low) - KEY[j % 7]) % len(ALPH)]
                    w.append((f"{low}@{j%7}", MAP[p]))
                    j += 1
            if w:
                words.append(w)
        if words:
            out.append((lid, words))
    return out

def reading():
    out = {}
    for lid, body in _iter_lines("reading.txt"):
        parts = []
        for m in re.finditer(r"⟦([^⟧]+)⟧", body):
            # Collapse internal spaces inside a single cipher block (e.g. 'Пасічник Стефан')
            # so each cipher block aligns 1-to-1 with its single mechanical word.
            t = tr_text(m.group(1))
            if t:
                parts.append(t)
        if parts:
            out[lid] = " ".join(parts)
    return out
