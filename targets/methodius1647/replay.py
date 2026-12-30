"""Key replay adapter (docs/_replay.py) for Archpriest Methodius of Kashira (1647), RSL Fond 299 No. 154.

Both mechanical decryption and reading are transliterated letter-for-letter into a prefix-free
Latin ASCII representation avoiding 'v', 'j', and 'y' (which docs/_replay.py folds or treats specially).
DIVIDED = False because Methodius frequently runs adjacent chant words together or breaks words across neumes.
Unread holes '[..]' are expanded to a run of '#' characters inside a single reading word so edit-distance
alignment in DIVIDED = False mode anchors adjacent words without tie-break drift.
"""
import importlib.util
import pathlib

H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location(H.name + "_decode", H / "decode.py")
D = importlib.util.module_from_spec(_s)
_s.loader.exec_module(D)

DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "cipher.txt", "reading": "reading.txt"}

# Bijective, prefix-free Latin ASCII transliteration (no 'v', 'j', or 'y').
LAT = {
    "а": "a", "б": "b", "в": "w", "г": "g", "д": "d", "е": "e",
    "ж": "hz", "з": "z", "и": "i", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t",
    "у": "u", "ф": "f", "х": "x", "ц": "c", "ч": "hc", "ш": "hs",
    "щ": "hq", "ъ": "qa", "ы": "qb", "ь": "qc", "ѣ": "qd", "ю": "qe",
    "я": "qf", "ѧ": "qg", "ѡ": "qh",
}


def rom(s):
    out = []
    for c in s.lower():
        if c in LAT:
            out.append(LAT[c])
        elif c in "[]#. ":
            out.append(c)
    return "".join(out)


def mechanical():
    out = []
    for _doc, ref, body in D.sections("cipher.txt"):
        words = []
        for tok in body.split():
            word = []
            for ch in tok:
                if ch == "?":
                    word.append((ch, None))
                else:
                    v = D.KEY.get(ch, ch)
                    word.append((ch, rom(v)))
            if word:
                words.append(word)
        out.append((ref, words))
    return out


def reading():
    out = {}
    for _doc, ref, body in D.sections("reading.txt"):
        words = []
        for tok in body.split():
            if tok == "[..]":
                # Single unread word token; 8 '#' chars prevent edit-distance tie-breaks
                # from pulling single-letter neighbors (e.g. 'и' in K63) into the hole.
                words.append("########")
            else:
                words.append(rom(tok))
        out[ref] = " ".join(words)
    return out
