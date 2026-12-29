# -*- coding: utf-8 -*-
"""Key replay adapter for upa_kholodnoiartsi1946 (cat. #13069)."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.txt",
}

ALPH = "абвгґдеєжзиіїйклмнопрстуфхцчшщюяь"
KEY = [1, 0, 2, 1, 9, 4, 6]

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
        elif ch.lower() in MAP:
            out.append(MAP[ch.lower()])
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
        j = 0
        wi = 0
        for m in re.finditer(r"⟦([^⟧]+)⟧", body):
            run = m.group(1)
            core = run[:-2] if len(run) > 2 else run
            w = []
            for ch in core:
                low = ch.lower()
                if low in ALPH:
                    p = ALPH[(ALPH.index(low) - KEY[j % 7]) % len(ALPH)]
                    w.append((f"{low}@{j%7}", MAP[p]))
                    j += 1
                elif low == "?":
                    w.append((f"?@{j%7}", None))
                    j += 1
            if w:
                wi += 1
                out.append((f"{lid}.{wi}", [w]))
    return out

def reading():
    out = {}
    for lid, body in _iter_lines("reading.txt"):
        wi = 0
        for m in re.finditer(r"⟦([^⟧]+)⟧", body):
            t = tr_text(m.group(1))
            if t:
                wi += 1
                out[f"{lid}.{wi}"] = t
    return out
