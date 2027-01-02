"""Adapter for docs/_replay.py: key.tsv (reversed alphabet) on the signs of ff. 209v-210r (Alex4DB, issue #6139) against
the cipher passages ("> ") of reading.txt.
python replay.py prints the word count of counts.tsv.
"""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
DOCS = ("f209",)
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.txt"}
CLEAR = r"\((?:Madame|ASCANIUS|Ascanius)\)|\*\*\[f\. \d+[rv]\]\*\*"


def key():
    rows = [l.split("\t") for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines() if l.count("\t") == 2]
    return {r[0]: r[1] for r in rows if r[0] != "sign"}


def signs(doc):
    """(sign, value) of one letter; signs not read and nulls are left out"""
    k, out, text = key(), [], ""
    for l in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if "\t" in l:
            for t in l.split("\t", 1)[1].replace(" ", ""):
                if t == "/" or k[t] in ("null", "?"):
                    continue
                v = k[t]
                text += v
                out.append((t, v))
    return out


def passages(doc):
    return re.findall(r"(?m)^> (.*)$", (H / "reading.txt").read_text(encoding="utf-8"))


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
