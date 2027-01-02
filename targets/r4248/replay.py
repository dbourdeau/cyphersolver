"""Adapter for docs/_replay.py: key.tsv on the 714 signs of f. 85 (Alex4DB, issue #6118), passage by passage, against
the cipher passages ("> ") of reading.txt. Nulls are left out. python replay.py prints the word count of counts.tsv.
"""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "R4248_transcription_alex4db.txt", "reading": "reading.txt"}


def key():
    rows = [l.split("\t") for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines() if "\t" in l]
    return {r[0]: r[1] for r in rows if r[0] != "sign"}


def signs():
    """The sign list, cut where the clear text stands: one list for each cipher passage."""
    toks = []
    for l in (H / "R4248_transcription_alex4db.txt").read_text(encoding="utf-8").splitlines():
        if l and not l.startswith(("# BnF", "= ", "-- ")):
            toks += l.split()
    out = [p.split() for p in " ".join(toks).replace("(blot)", "").split("(clear)")]
    return [p for p in out if p]


def passages():
    return re.findall(r"(?m)^> (.*)$", (H / "reading.txt").read_text(encoding="utf-8"))


def mechanical():
    k = key()
    return [(f"passage {i:02d}", [[(t, k[t]) for t in p if k[t] != "null"]]) for i, p in enumerate(signs(), 1)]


def reading():
    return {f"passage {i:02d}": t for i, t in enumerate(passages(), 1)}


def count():
    w = [x for t in passages() for x in re.split(r"[\s'’]+", re.sub(r"\[(cardinal de Lorraine|pape)\]", "word", t)) if re.search(r"\w", x)]
    return len(w), sum("[" in x for x in w)


if __name__ == "__main__":
    print("signs", sum(map(len, signs())), "passages", len(signs()), len(passages()), "words, holes", *count())
