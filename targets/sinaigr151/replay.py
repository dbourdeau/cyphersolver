"""Key replay adapter (docs/_replay.py). Byzantine phonetic Greek spelling:
both sides are normalised by sound before comparison (η ι υ ει οι -> i, ω ο -> o, αι ε -> e, ου -> w)."""
import importlib.util, pathlib, re, unicodedata

H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location(H.name + "_decode", H / "decode.py")
D = importlib.util.module_from_spec(_s)
_s.loader.exec_module(D)

DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "cipher.txt", "reading": "reading.md"}
LAT = dict(zip("αβγδεζθικλμνξοπρστφχψ", "abgdezhiklmnxoprstfcq"))
LAT["8"] = "w"


def sound(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)).replace("ς", "σ")
    s = re.sub("ου|αι|ει|οι|η|υ|ω", lambda m: {"ου": "8", "ω": "ο", "αι": "ε"}.get(m[0], "ι"), s)
    return "".join(LAT.get(c, c) for c in s)


def mechanical():
    t = [c for _ref, toks in D.lines() for c in toks if c != "/"]
    w, i = [], 0
    val = lambda c: None if D.value(c) == "?" else D.value(c)
    while i < len(t):
        a = val(t[i])
        b = val(t[i + 1]) if i + 1 < len(t) else None
        if a and b and a + b in ("ου", "ει", "αι", "οι"):
            w.append((t[i] + "+" + t[i + 1], sound(a + b)))
            i += 2
        else:
            w.append((t[i], a and sound(a)))
            i += 1
    return [("colophon", [w])]


def reading():
    raw = " ".join(l for l in D.rows("reading.md") if not l.startswith("#"))
    raw = re.sub(r"\([^)]*\)", "", raw)
    raw = raw.replace("·", " ").replace(":-", " ").replace(":", " ").replace(",", " ")
    toks = []
    for tok in raw.split():
        # Preserve bracketed editorial insertions like [ν] so docs/_replay.py marks them honestly
        parts = re.split(r"(\[[^\]]+\])", tok)
        rebuilt = []
        for p in parts:
            if not p:
                continue
            if p.startswith("[") and p.endswith("]"):
                inner = p[1:-1]
                rebuilt.append("#" if inner == "?" else "[" + sound(inner) + "]")
            else:
                rebuilt.append(sound(p))
        toks.append("".join(rebuilt))
    return {"colophon": " ".join(toks)}
