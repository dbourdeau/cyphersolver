"""Key replay adapter (docs/_replay.py) for Matenadaran MS 9758 f. 12b (p. 16).

Both mechanical decryption and reading are transliterated letter-for-letter into Latin ASCII
without using 'v' or 'j' (which docs/_replay.py folds to 'u'/'i').
Unenciphered clear-text tokens in braces ({Rx}, {առ}, and the 24 standalone plain Armenian {և} "and"
words) are excluded from cipher counts; standalone clear-text {և} tokens also delimit replay clauses
so adjacent cipher words never align across a clear-text word. Nine line-wrapped words across
L01-L27 are joined onto the line where they begin so word counts reflect the 192 whole cipher words.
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
    # Build per-line lists of tokens (either cipher word list or clear marker None)
    line_items = []
    pending_wrap = False
    for ref, toks in D.lines():
        raw_words = []
        cur = []
        for t in toks:
            if t == "/":
                if cur:
                    raw_words.append(cur)
                    cur = []
            else:
                cur.append(t)
        if cur:
            raw_words.append(cur)

        items = []
        for w in raw_words:
            if len(w) == 1 and D.is_clear(w[0]):
                items.append(None)  # clear-text boundary
            else:
                units = []
                for t in w:
                    v = D.value(t)
                    units.append((t, None if v == "?" else rom(v)))
                items.append(units)

        if pending_wrap and items:
            # Attach the first cipher word of this line onto the last cipher word of the previous line
            prev_items = line_items[-1][1]
            first_c = next(i for i, x in enumerate(items) if x is not None)
            last_c = max(i for i, x in enumerate(prev_items) if x is not None)
            prev_items[last_c].extend(items[first_c])
            items.pop(first_c)

        line_items.append((ref, items))
        pending_wrap = ref in WRAP_LINES

    out = []
    for ref, items in line_items:
        clauses = []
        cur_clause = []
        for it in items:
            if it is None:
                if cur_clause:
                    clauses.append(cur_clause)
                    cur_clause = []
            else:
                cur_clause.append(it)
        if cur_clause:
            clauses.append(cur_clause)
        if len(clauses) == 1:
            out.append((ref, clauses[0]))
        else:
            for idx, cl in enumerate(clauses, 1):
                out.append((f"{ref}.{idx}", cl))
    return out


def reading():
    out = {}
    for l in D.rows("reading.txt"):
        parts = l.split(None, 1)
        ref = parts[0]
        body = parts[1] if len(parts) > 1 else ""
        clauses = []
        cur_clause = []
        for tok in body.split():
            if tok.startswith("{") and tok.endswith("}"):
                if cur_clause:
                    clauses.append(cur_clause)
                    cur_clause = []
            elif tok == "[..]":
                cur_clause.append("[..]")
            else:
                cur_clause.append(rom(tok))
        if cur_clause:
            clauses.append(cur_clause)
        if len(clauses) == 1:
            out[ref] = " ".join(clauses[0])
        else:
            for idx, cl in enumerate(clauses, 1):
                out[f"{ref}.{idx}"] = " ".join(cl)
    return out
