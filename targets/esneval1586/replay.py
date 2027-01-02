"""Adapter for docs/_replay.py: key.tsv on the signs of the four letters (Alex4DB, issues #6140, #6150, #6155) against
the cipher passages ("> ") of the reading files, leaf by leaf or letter by letter. Nulls are left out; words in ( ) are
clear. RA = "la royne d'Angleterre", without "la" where the cipher writes la or ladicte before it.
python replay.py prints the word counts of counts.tsv. The run takes about a minute.
"""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
DOCS = ("f320", "f322", "f363", "f403")
SOURCES = {"key": "key.tsv", "transcription": "transcription_<doc>.txt", "reading": "reading_<doc>.txt"}
CLEAR = r"\((?:Madame|ASCANIUS|Ascanius)\)|\*\*\[f\. \d+[rv]\]\*\*"


def key():
    rows = [l.split("\t") for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines() if l.count("\t") == 2]
    return {r[0]: r[1] for r in rows if r[0] != "sign"}


def signs(doc):
    """(sign, value) of one letter; signs not read and nulls are left out"""
    k, out, text = key(), [], ""
    for l in (H / f"transcription_{doc}.txt").read_text(encoding="utf-8").splitlines():
        if "\t" in l:
            for t in re.sub(r"\([^()]*\)|\[[^\]]*\]", " ", l.split("\t", 1)[1]).split():
                if t == "/" or k[t] in ("null", "?"):
                    continue
                v = k[t]
                if t == "RA" and re.search("la(dicte)?$", text):
                    v = v[3:]
                text += v
                out.append((t, v))
    return out


def passages(doc):
    return re.findall(r"(?m)^> (.*)$", (H / f"reading_{doc}.txt").read_text(encoding="utf-8"))


def mechanical():
    return [(d, [signs(d)]) for d in DOCS]


def reading():
    return {d: re.sub(r"\[\?(\w)", r"[\1", re.sub(CLEAR, " ", " ".join(passages(d)))) for d in DOCS}


def count(doc):
    """Words split at spaces and apostrophes; a word with any part in [ ] is a hole."""
    n = holes = depth = 0
    for w in re.split(r"[\s'’]+", re.sub(CLEAR, "", " ".join(passages(doc)))):
        if re.search(r"\w", w) or ".." in w or "…" in w:
            n += 1
            holes += depth > 0 or "[" in w or "]" in w
        depth += w.count("[") - w.count("]")
    return n, holes


if __name__ == "__main__":
    for d in DOCS:
        n, h = count(d)
        print(d, "cipher words", n, "holes", h, "read", round(1 - h / n, 4))
