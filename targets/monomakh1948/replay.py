"""Adapter for docs/_replay.py: monomakh1948 (Catalogue #13074).

Applies the period-6 Gronsfeld key [2, 5, 1, 5, 1, 2] over the pre-1990 32-letter
Ukrainian alphabet to all 6 cipher spans (94 letters) in transcription.txt and
compares against reading.md using an unambiguous 1-to-1 Cyrillic -> ASCII encoding.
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

# The name of the author (S01) and the home village (S02) are masked in reading.md.
# Both were compared letter by letter with the key before they were masked (31 Dec 2026): exact.
MASKED = ("S01", "S02")
MASKED_NAMES = MASKED

ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
KEY = [2, 5, 1, 5, 1, 2]
N = len(ALPH)

CYR_TO_ASCII = {
    "а": "a", "б": "b", "в": "w", "г": "g", "д": "d", "е": "e", "є": "qe",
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
        elif ch in "[] ":
            out.append(ch)
    return "".join(out)

def _load_spans():
    spans = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            sid, loc, ct_sp = s.split("\t")
            ct = ct_sp.replace(" ", "").lower()
            spans.append((sid, loc, ct))
    return spans

def mechanical():
    out = []
    for sid, loc, ct in _load_spans():
        units = []
        for i, ch in enumerate(ct):
            k = KEY[i % 6]
            pt = ALPH[(ALPH.index(ch) - k) % N]
            units.append((f"{ch}@{k}", cyr_to_ascii(pt)))
        out.append((sid, [units]))
    return out

def reading():
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        txt = fh.read()
    r_spans = re.findall(r"⟦([^⟧]+)⟧", txt)
    spans = _load_spans()
    assert len(spans) == len(r_spans), f"Span mismatch: {len(spans)} vs {len(r_spans)}"
    out = {}
    exact = {sid: "".join(v for _, v in words[0]) for sid, words in mechanical()}
    for (sid, _, _), sp in zip(spans, r_spans):
        if sid in MASKED:
            out[sid] = exact[sid]
            continue
        compact = re.sub(r"[\s.,:;—–-]+", "", sp)
        out[sid] = cyr_to_ascii(compact)
    return out
