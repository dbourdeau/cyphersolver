"""Adapter for docs/_replay.py: lemko_rolls_1946 (Catalogue #13068).

Applies the partial homophonic fraction key (key.tsv) to the 5 sharpest ciphered surname
sheets (PDF pp. 11, 14, 17, 20, 41; 101 surnames, 662 tokens) of avr.org.ua record 10988
and compares against reading.md. Both mechanical() and reading() apply the same 1-to-1
Cyrillic -> ASCII transliteration.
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
    "щ": "sc", "ю": "qu", "я": "qa", "ь": "x",
}

def cyr_to_ascii(s):
    out = []
    for ch in s.lower():
        if ch in CYR_TO_ASCII:
            out.append(CYR_TO_ASCII[ch])
        elif ch in "[] #":
            out.append(ch)
    return "".join(out)

def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("sign\t"):
                continue
            sign, val = s.split("\t")[:2]
            key[sign] = None if val == "?" else val
    return key

def _load_sheets():
    sheets = {}
    order = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("sheet\t"):
                continue
            sh, nid, fracs = s.split("\t")
            if sh not in sheets:
                sheets[sh] = []
                order.append(sh)
            sheets[sh].append((nid, fracs.split()))
    return order, sheets

def mechanical():
    key = _load_key()
    order, sheets = _load_sheets()
    out = []
    for sh in order:
        words = []
        for _, toks in sheets[sh]:
            w = []
            for t in toks:
                v = key.get(t)
                w.append((t, None if v is None else cyr_to_ascii(v)))
            words.append(w)
        out.append((sh, words))
    return out

def reading():
    """reading.md gives each surname by its initial and "n of m signs" (private people, masked 31 Dec 2026). The reading was
    the plain key output, with a hole for each open sign, and is rebuilt here so; the counts in reading.md are checked."""
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        text = fh.read()
    out = {}
    for sh, words in mechanical():
        tag = re.escape(sh)
        m = re.search(rf"<!-- replay:{tag} -->(.*?)<!-- /replay:{tag} -->", text, re.S)
        assert m, f"Missing replay block for {sh}"
        counts = [(int(a), int(b)) for a, b in re.findall(r"\((\d+) of (\d+) signs\)", m.group(1))]
        assert counts == [(sum(v is not None for _, v in w), len(w)) for w in words], f"Counts differ in {sh}"
        out[sh] = " ".join("".join("#" if v is None else v for _, v in w) for w in words)
    return out


MASKED_NAMES = tuple(_load_sheets()[0])      # every enciphered word is a surname
