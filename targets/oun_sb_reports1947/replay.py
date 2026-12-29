# -*- coding: utf-8 -*-
"""Key replay adapter for oun_sb_reports1947 (cat. #13071).

Because docs/_replay.py folds ASCII Latin letters only (dropping Cyrillic),
both mechanical() and reading() deterministically transliterate every Ukrainian
Cyrillic letter and every decoded digit 1-to-1 into distinct ASCII tokens
(avoiding u/v and i/j collisions) so every letter and digit is verified 1-to-1.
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

ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
KEY = [0, 1, 9, 4, 8]
DIGITS = dict(zip("дніпрослуч", "1234567890"))

# 1-to-1 ASCII mapping avoiding v/u and j/i folding collisions in docs/_replay.py
MAP = {
    "а": "a", "б": "b", "в": "w", "г": "h", "ґ": "g", "д": "d",
    "е": "e", "є": "qe", "ж": "zh", "з": "z", "и": "y", "і": "i",
    "ї": "qi", "й": "qk", "к": "k", "л": "l", "м": "m", "н": "n",
    "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "x", "ц": "c", "ч": "ch", "ш": "sh", "щ": "shc",
    "ю": "qu", "я": "qa", "ь": "qz",
    "0": "zo", "1": "za", "2": "zb", "3": "zc", "4": "zd",
    "5": "ze", "6": "zf", "7": "zg", "8": "zhx", "9": "zi",
}

def tr_char(ch):
    low = ch.lower()
    if low == "э":
        low = "є"
    return MAP.get(low, "")

def tr_text(s):
    out = []
    for ch in s:
        if ch in "[] …":
            out.append(ch)
        else:
            t = tr_char(ch)
            if t:
                out.append(t)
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
            if run.startswith("#"):
                num_c = run[1:]
                w = []
                for ch in num_c:
                    low = ch.lower()
                    if low in DIGITS:
                        w.append((f"#{low}", MAP[DIGITS[low]]))
                if w:
                    words.append(w)
            else:
                phase = 0
                if run.startswith("@"):
                    pstr, run = run[1:].split(":", 1)
                    phase = int(pstr)
                j = phase
                cur = []
                for ch in run:
                    low = ch.lower()
                    if low == "э":
                        low = "є"
                    if low in ALPH:
                        p = ALPH[(ALPH.index(low) - KEY[j % 5]) % len(ALPH)]
                        cur.append((f"{low}@{j%5}", MAP[p]))
                        j += 1
                    elif ch in " .,-/":
                        if cur:
                            words.append(cur)
                            cur = []
                if cur:
                    words.append(cur)
        if words:
            out.append((lid, words))
    return out

def reading():
    out = {}
    for lid, body in _iter_lines("reading.txt"):
        parts = []
        for m in re.finditer(r"⟦([^⟧]+)⟧", body):
            seg = m.group(1)
            # Split into words on whitespace/periods/commas/hyphens outside brackets
            # Keep bracketed runs attached to their word
            for tok in re.split(r"[\s.,/]+", seg.strip()):
                if tok:
                    t = tr_text(tok)
                    if t == "[…]":   # an unread word: several signs, so the aligner does not take a neighbour
                        t *= 6
                    if t:
                        parts.append(t)
        if parts:
            out[lid] = " ".join(parts)
    return out
