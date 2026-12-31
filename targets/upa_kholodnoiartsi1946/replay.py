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

# Words 1 and 2 of every card are the name of a private person: given by initials in reading.txt, or unread. The read
# ones were compared letter by letter with the key before they were masked (31 Dec 2026): exact. In 28409.2 the first
# nine letters were read and the rest was left open.
MASKED = {
    "28408.1": None,
    "28408.2": None,
    "28409.1": None,
    "28409.2": 9,
    "28411.1": None,
    "28411.2": None,
    "28413.1": None,
    "28415.2": None,
    "28417.1": None,
    "28417.2": None,
    "28418.1": None,
    "28423.1": None,
    "28423.2": None,
    "28424.1": None,
    "28425.1": None,
    "28426.1": None,
    "28505.2": None,
}
MASKED_NAMES = {f"{card}.{w}" for card in range(28406, 28509) for w in (1, 2)}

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
    key_out = {lab: [v for _, v in words[0]] for lab, words in mechanical()}
    for lid, body in _iter_lines("reading.txt"):
        wi = 0
        for m in re.finditer(r"⟦([^⟧]+)⟧", body):
            t = tr_text(m.group(1))
            if t:
                wi += 1
                lab = f"{lid}.{wi}"
                if lab in MASKED:
                    n = MASKED[lab]
                    t = "".join(key_out[lab][:n]) + ("[...]" if n else "")
                out[lab] = t
    return out
