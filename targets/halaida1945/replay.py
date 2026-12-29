"""Adapter for docs/_replay.py: halaida1945 (Catalogue #13070).

Applies the 28-fraction monoalphabetic substitution key (key.tsv) to all 19 column
headings and 2 remarks in transcription.txt and compares against reading.md using
an unambiguous 1-to-1 Ukrainian Cyrillic -> ASCII encoding.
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

def _load_key():
    km = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("fraction\t"):
                continue
            frac, pt, _ = s.split("\t")
            km[frac] = pt
    return km

def _load_tr():
    rows = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            lid, body = s.split("\t")
            words = [w.strip().split() for w in body.split("|")]
            rows.append((lid, words))
    return rows

def mechanical():
    km = _load_key()
    out = []
    for lid, words in _load_tr():
        mwords = []
        for w in words:
            units = []
            for tok in w:
                if tok == "?":
                    units.append(("?", None))
                else:
                    units.append((tok, cyr_to_ascii(km[tok])))
            mwords.append(units)
        out.append((lid, mwords))
    return out

def reading():
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        txt = fh.read().split("## Notes")[0]
    spans = re.findall(r"⟦([^⟧]+)⟧", txt)
    tr = _load_tr()
    assert len(spans) == len(tr), f"Span mismatch: {len(spans)} vs {len(tr)}"
    out = {}
    for (lid, _), sp in zip(tr, spans):
        # Clean punctuation except brackets and spaces
        clean = re.sub(r"[().,:;—–-]", " ", sp)
        clean = re.sub(r"\s+", " ", clean).strip()
        out[lid] = cyr_to_ascii(clean)
    return out
