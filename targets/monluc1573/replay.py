"""Adapter for docs/_replay.py: key_A.tsv on the signs of f. 85 and key_B.tsv on those of f. 87 (Alex4DB, issue
#6130), passage by passage, against the cipher passages ("> ") of reading.txt. Nulls are left out.
python replay.py prints the word count of counts.tsv.
"""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key_A.tsv, key_B.tsv", "transcription": "transcription.txt", "reading": "reading.txt"}
LETTERS = {"A": "f. 85", "B": "f. 87"}


def key(letter):
    rows = [l.split("\t") for l in (H / f"key_{letter}.tsv").read_text(encoding="utf-8").splitlines() if "\t" in l]
    return {r[0].replace("/T", "/t"): r[1] for r in rows if r[0] != "sign"}  # /Totum/ = /totum/


def signs(letter):
    """The sign list of one letter, cut where the clear text stands: one list for each cipher passage."""
    t = ""
    for l in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if l.startswith(LETTERS[letter]):
            t += " " + l.split("\t", 1)[1]
    out = [p.split() for p in re.sub(r"\[(cut|blot)\]", "", t).replace("/T", "/t").split("(clear)")]
    return [p for p in out if p]


def passages(letter):
    t = (H / "reading.txt").read_text(encoding="utf-8")
    a, b = t.split("#### B. To Brulart")
    return re.findall(r"(?m)^> (.*)$", a if letter == "A" else b)


def mechanical():
    out = []
    for n in LETTERS:
        k = key(n)
        out += [(f"{n} {i:02d}", [[(t, k[t]) for t in p if k[t] != "null"]]) for i, p in enumerate(signs(n), 1)]
    return out


def reading():
    def lost(t):  # the two line ends lost in the binding have no signs
        return t.replace("[er qu'il]", " [..]").replace("[r rien]", " [..]")

    return {f"{n} {i:02d}": lost(t) for n in LETTERS for i, t in enumerate(passages(n), 1)}


def count(letter):
    """Words split at spaces and apostrophes; a word with any part in [ ] is a hole."""
    n = holes = depth = 0
    for w in re.split(r"[\s'’]+", " ".join(passages(letter))):
        if re.search(r"\w", w):
            n += 1
            holes += depth > 0 or "[" in w
        depth += w.count("[") - w.count("]")
    return n, holes


if __name__ == "__main__":
    for n in LETTERS:
        print(n, "signs", sum(map(len, signs(n))), "passages", len(signs(n)), len(passages(n)), "words, holes", *count(n))
