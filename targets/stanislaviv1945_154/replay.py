"""Adapter for docs/_replay.py: stanislaviv1945_154 (Catalogue #13073).

Applies the 7-digit date key [2, 1, 8, 1, 9, 4, 5] (21.8.1945) over the pre-1990
32-letter Ukrainian alphabet to all 22 cipher spans in transcription.txt and
compares against reading.md. Because docs/_replay.py folds ASCII letters only,
both mechanical() and reading() apply the same deterministic 1-to-1 Ukrainian
Cyrillic -> Latin transliteration (preserving [ ] brackets for marked emendations).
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

# Spans that name private people or their villages: masked in reading.md. Each was compared letter by letter with the
# key before it was masked (31 Dec 2026). A "*" is one letter that agreed with the key output and is taken from it;
# the other letters are the reading as it stood, with its marked slips (S03, S12). None: every letter agreed.
MASKED = {
    "S01": None, "S02": None, "S03": "********гал[и]чського", "S04": None, "S05": None, "S06": None, "S07": None,
    "S08": None, "S09": None, "S10": None, "S11": None, "S12": "*******[а]", "S13": None, "S14": None, "S15": None,
    "S17": None, "S22": None,
}
MASKED_NAMES = tuple(MASKED)

ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
KEY = [2, 1, 8, 1, 9, 4, 5]
N = len(ALPH)

# 1-to-1 unambiguous ASCII encoding of Ukrainian letters (avoids u/v and i/j folding collisions in _replay.py)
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
            sid, loc, off, ct_sp = s.split("\t")
            ct = ct_sp.replace(" ", "").lower().replace("э", "є").replace("ъ", "ь")
            spans.append((sid, loc, int(off), ct))
    return spans

def _load_reading_spans():
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        text = fh.read()
    # Extract all ⟦...⟧ spans in order
    return re.findall(r"⟦([^⟧]+)⟧", text)

def mechanical():
    spans = _load_spans()
    # S01..S22 correspond 1-to-1 to the 22 ⟦...⟧ spans in reading.md
    out = []
    for sid, loc, off, ct in spans:
        units = []
        for i, ch in enumerate(ct):
            k = KEY[(i + off) % 7]
            pt = ALPH[(ALPH.index(ch) - k) % N]
            units.append((f"{ch}@{k}", cyr_to_ascii(pt)))
        out.append((sid, [units]))
    return out

def reading():
    spans = _load_spans()
    r_spans = _load_reading_spans()
    assert len(spans) == len(r_spans), f"Span count mismatch: {len(spans)} vs {len(r_spans)}"
    out = {}
    key_out = {sid: [v for _, v in words[0]] for sid, words in mechanical()}
    for (sid, _, _, _), rtxt in zip(spans, r_spans):
        if sid in MASKED:
            vals = key_out[sid]
            i, parts = 0, []
            for c in MASKED[sid] or "*" * len(vals):
                if c == "*":
                    parts.append(vals[i])
                    i += 1
                else:
                    parts.append(cyr_to_ascii(c))
                    i += c not in "[]"
            out[sid] = "".join(parts)
            continue
        # Remove spaces inside a single continuous cipher span so word boundaries match
        r_compact = re.sub(r"[\s.,:;!?—–-]+", "", rtxt)
        out[sid] = cyr_to_ascii(r_compact)
    return out
