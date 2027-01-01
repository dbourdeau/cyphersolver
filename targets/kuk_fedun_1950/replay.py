"""Adapter for docs/_replay.py: kuk_fedun_1950 (Catalogue #13066).

Applies the 32-letter pre-1990 Ukrainian alphabet (19..50) and period-7 additive key
[7, 3, 8, 4, 2, 5, 0] to both documents:
  - avr-3284-cat13066: non-wrapping (valid 19..58, nulls <=18 or >=59)
  - avr-3304-cat13066: mod-32 wrapping (valid 19..50, nulls <=18 or >=51)
Both mechanical() and reading() apply the same deterministic 1-to-1 Cyrillic -> ASCII
transliteration so docs/_replay.py verifies every Ukrainian letter 1-to-1.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
STEPS = [7, 3, 8, 4, 2, 5, 0]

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

def _load_docs():
    docs = {}
    cur = None
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            if s.startswith("=== DOC "):
                cur = s.split()[2]
                docs[cur] = []
                continue
            if cur and "\t" in s:
                _, rest = s.split("\t", 1)
                docs[cur].extend(int(x) for x in rest.split())
    return docs

def mechanical():
    docs = _load_docs()
    out = []
    for doc_id, groups in docs.items():
        wrap = (doc_id == "avr-3304-cat13066")
        hi = 50 if wrap else 58
        pos = 0
        units = []
        for g in groups:
            if 19 <= g <= hi:
                st = STEPS[pos % 7]
                idx = (g - 19 - st) % 32 if wrap else (g - 19 - st)
                pt = ALPH[idx]
                units.append((f"{g}@{st}", cyr_to_ascii(pt)))
                pos += 1
        out.append((doc_id, [units]))
    return out

def unmask(text, values):
    """The names of two private people and of their home villages stand in the reading as <n> (n letters). They were compared letter by letter with
    the key before they were masked (31 Dec 2026): exact. The letters are taken from the key output at that place."""
    out, pos = [], 0
    for part in re.split(r"(⟨\d+⟩)", text):
        if part.startswith("⟨"):
            n = int(part[1:-1])
            out.append("".join(values[pos:pos + n]))
            pos += n
        else:
            out.append(cyr_to_ascii(part))
            pos += sum(c in CYR_TO_ASCII for c in part.lower())
    assert pos == len(values), f"{pos} letters in the reading, {len(values)} in the key output"
    return "".join(out)

def reading():
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        text = fh.read()
    out = {}
    key_out = {d: [v for _, v in words[0]] for d, words in mechanical()}
    for doc_id in ("avr-3284-cat13066", "avr-3304-cat13066"):
        m = re.search(rf"<!-- replay:{re.escape(doc_id)} -->(.*?)<!-- /replay:{re.escape(doc_id)} -->", text, re.S)
        assert m, f"Missing replay block for {doc_id}"
        out[doc_id] = unmask(m.group(1).strip(), key_out[doc_id])
    return out
