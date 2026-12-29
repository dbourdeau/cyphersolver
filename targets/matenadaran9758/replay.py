"""Key replay adapter (docs/_replay.py) for Matenadaran MS 9758 f. 12b (p. 16).

Both mechanical decryption and reading are transliterated letter-for-letter into Latin ASCII
without using 'v' or 'j' (which docs/_replay.py folds to 'u'/'i').
Nine line-wrapped words across L01-L27 are joined so word counts reflect the 216 whole cipher words.
"""
import importlib.util
import pathlib
import re
import unicodedata

H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location(H.name + "_decode", H / "decode.py")
D = importlib.util.module_from_spec(_s)
_s.loader.exec_module(D)

DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "cipher.txt", "reading": "reading.txt"}

# Bijective Latin ASCII transliteration of Classical Armenian (avoiding 'v' and 'j', which _replay folds).
LAT = {
    "ա": "a", "բ": "b", "գ": "g", "դ": "d", "ե": "e", "զ": "z", "է": "ee", "ը": "y",
    "թ": "th", "ժ": "zh", "ի": "i", "լ": "l", "խ": "kh", "ծ": "ts", "կ": "k", "հ": "h",
    "ձ": "dz", "ղ": "gh", "ճ": "ch", "մ": "m", "յ": "yy", "ն": "n", "շ": "sh", "ո": "o",
    "չ": "chh", "պ": "p", "ջ": "dzh", "ռ": "rr", "ս": "s", "վ": "w", "տ": "t", "ր": "r",
    "ց": "tc", "ւ": "u", "փ": "ph", "ք": "q", "և": "ew", "օ": "oo", "ֆ": "f",
}

# Lines whose last cipher word wraps onto the first cipher word of the next line:
WRAP_LINES = {"L02", "L03", "L04", "L06", "L13", "L15", "L22", "L25", "L26"}


def rom(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))
    out = []
    for c in s:
        if c in LAT:
            out.append(LAT[c])
        elif c in "[]#.":
            out.append(c)
    return "".join(out)


def mechanical():
    all_words = []
    pending_wrap = False
    for ref, toks in D.lines():
        line_words = []
        cur = []
        for t in toks:
            if t == "/":
                if cur:
                    line_words.append(cur)
                    cur = []
            elif t.startswith("[") and t.endswith("]"):
                continue
            else:
                v = D.value(t)
                if v == "?":
                    cur.append((t, None))
                else:
                    cur.append((t, rom(v)))
        if cur:
            line_words.append(cur)
        if pending_wrap and line_words:
            all_words[-1].extend(line_words[0])
            line_words = line_words[1:]
        all_words.extend(line_words)
        pending_wrap = ref in WRAP_LINES
    return [("f12b", all_words)]


def reading():
    words = []
    for l in D.rows("reading.txt"):
        # Strip line label (L01..L27) and parenthesized plaintext (Rx առ)
        parts = l.split(None, 1)
        body = parts[1] if len(parts) > 1 else ""
        body = re.sub(r"\([^)]*\)", "", body)
        for tok in body.split():
            if tok == "[..]":
                words.append("[..]")
            else:
                words.append(rom(tok))
    return {"f12b": " ".join(words)}
