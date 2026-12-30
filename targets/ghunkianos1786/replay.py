"""Key replay adapter (docs/_replay.py) for Ghunkianos Ashtaraketsi (Matenadaran MS 10853, 1786-1788)."""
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
SOURCES = {"key": "key.tsv", "transcription": "cipher.txt", "reading": "reading.md"}

LAT = {
    "ա": "a", "բ": "b", "գ": "g", "դ": "d", "ե": "e", "զ": "z", "է": "ee", "ը": "y",
    "թ": "th", "ժ": "zh", "ի": "i", "լ": "l", "խ": "kh", "ծ": "ts", "կ": "k", "հ": "h",
    "ձ": "dz", "ղ": "gh", "ճ": "ch", "մ": "m", "յ": "yy", "ն": "n", "շ": "sh", "ո": "o",
    "չ": "chh", "պ": "p", "ջ": "dzh", "ռ": "rr", "ս": "s", "վ": "w", "տ": "t", "ր": "r",
    "ց": "tc", "ւ": "u", "փ": "ph", "ք": "q", "և": "ew", "օ": "oo", "ֆ": "f",
}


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
    out = []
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

        clauses = []
        cur_clause = []
        for w in raw_words:
            if all(D.is_clear(t) for t in w):
                if cur_clause:
                    clauses.append(cur_clause)
                    cur_clause = []
            else:
                units = []
                for t in w:
                    if D.is_clear(t):
                        continue
                    v = D.value(t)
                    units.append((t, None if v == "?" else rom(v)))
                cur_clause.append(units)
        if cur_clause:
            clauses.append(cur_clause)
        if not clauses:
            continue
        if len(clauses) == 1:
            out.append((ref, clauses[0]))
        else:
            for idx, cl in enumerate(clauses, 1):
                out.append((f"{ref}.{idx}", cl))
    return out


def reading():
    out = {}
    for l in D.rows("reading.md"):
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
                stripped = re.sub(r"\{[^}]*\}", "", tok)
                cur_clause.append(rom(stripped))
        if cur_clause:
            clauses.append(cur_clause)
        if not clauses:
            continue
        if len(clauses) == 1:
            out[ref] = " ".join(clauses[0])
        else:
            for idx, cl in enumerate(clauses, 1):
                out[f"{ref}.{idx}"] = " ".join(cl)
    return out
