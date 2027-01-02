"""Adapter for docs/_replay.py: key.tsv on transcription.txt against the "As written" text of reading.txt.

Run: python docs/_replay.py bercsenyi1710 --check
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False          # the cipher has no word division
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.txt"}


def _lines(name):
    for line in (HERE / name).read_text(encoding="utf-8").splitlines():
        if line.strip() and not (line.startswith("# ") and "\t" not in line):
            yield line.strip()


def mechanical():
    key = {r.split("\t")[0]: r.split("\t")[1] for r in list(_lines("key.tsv"))[1:]}
    out = []
    for line in _lines("transcription.txt"):
        label, text = line.split(": ", 1)
        out.append((label, [[(s, key.get(re.sub(r"^.(.).\??", r"\1", s))) for s in word.split()] for word in re.split(r"\s{2,}", text)]))
    return [("no9250", [[s for _, words in out for w in words for s in w]])]


def reading():
    text = (HERE / "reading.txt").read_text(encoding="utf-8").split("## As written\n", 1)[1].split("\n## ", 1)[0]
    return {"no9250": re.sub(r"\([^)]*\)", " ", text)}
