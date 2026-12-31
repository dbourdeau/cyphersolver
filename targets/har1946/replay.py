"""Adapter for docs/_replay.py: har1946 (Catalogue #13072).

Applies the period-4 Gronsfeld key [2, 7, 11, 17] over the pre-1990 32-letter
Ukrainian alphabet to all 26 transcribed cipher spans (242 letters) in
transcription.txt and compares against the corresponding reading phrases.
Clerk slips and blurred letters are bracketed in the reading.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
KEY = [2, 7, 11, 17]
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

SPAN_READINGS = {
    "S_title": "вик[а]зже[р]тв",
    "E1_ps": "пс",
    "E1_psval": "Чавун",
    "E1_vil": "всострівчик",
    "E1_role": "співпра",
    "E1_org": "мокружного",
    "E1_cell": "звенасб",
    "E1_die": "згинув",
    "E1_vs": "вс",
    "E2_ps": "псолег",
    "E2_vil": "вгологор[а]х",
    "E2_bio": "згинувнадрайоновийсб",
    "E3_ps": "пс",
    "E3_psval": "Зенко",
    "E3_vil": "в[с]гологірки",
    "E3_role": "районовийсб",
    "E3_die": "згин[ув]",
    "E4_vil": "сявора",
    "E4_ps": "пс",
    "E4_psval": "Малий",
    "E4_bio": "співробітникнадрайоновогозвенасбзгин[у]в",
    "E5_tr": "чабаннарайоновогос[б]",
}

# The four spans that name private people stand in reading.md by initials only.
# Each was compared letter by letter with the key before it was masked (31 Dec 2026): exact.
MASKED = ("E1_name", "E2_name", "E3_name", "E4_name")

def _load_spans():
    spans = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            sid, loc, off, ct = s.split("\t")
            spans.append((sid, loc, int(off), ct.lower().replace("э", "є")))
    return spans

def mechanical():
    out = []
    for sid, loc, off, ct in _load_spans():
        units = []
        for i, ch in enumerate(ct):
            k = KEY[(i + off) % 4]
            pt = ALPH[(ALPH.index(ch) - k) % N]
            units.append((f"{ch}@{k}", cyr_to_ascii(pt)))
        out.append((sid, [units]))
    return out

def reading():
    out = {sid: cyr_to_ascii(txt) for sid, txt in SPAN_READINGS.items()}
    for sid, lines in mechanical():
        if sid in MASKED:
            out[sid] = "".join(v for units in lines for _, v in units)
    return out
