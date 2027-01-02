"""Adapter for docs/_replay.py: key.tsv on transcription.txt against the "As written" text of reading.txt.

Run: python docs/_replay.py bergedorf1901 --check
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True           # two blanks between the words
POLYPHONY = {"ds_sl": ["s"]}   # the tall slash is d and s
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.txt"}

# The reading gives three names of private people by their initials. The full letters stand only here, for the comparison:
# (line, place of the word) -> the word as read. replay.tsv would mask them.
NAMES = {("L1", 2): "Dora.", ("L3", 4): "Rabe", ("L4", 15): "Carl."}
MASKED_NAMES = tuple(NAMES)


def _lines(name):
    for line in (HERE / name).read_text(encoding="utf-8").splitlines():
        if line.strip() and not (line.startswith("# ") and "\t" not in line):
            yield line.strip()


def mechanical():
    key = {r.split("\t")[0]: r.split("\t")[1] for r in list(_lines("key.tsv"))[1:]}
    out = []
    for line in _lines("transcription.txt"):
        label, text = line.split(": ", 1)
        out.append((label, [[(s, key.get(s)) for s in word.split()] for word in re.split(r"\s{2,}", text)]))
    return out


def reading():
    text = (HERE / "reading.txt").read_text(encoding="utf-8").split("## As written\n", 1)[1].split("\n## ", 1)[0]
    out = {m[1]: m[2].split() for m in re.finditer(r"^(L\d+): (.*)$", text, re.M)}
    for (label, i), word in NAMES.items():
        assert out[label][i].rstrip(".") == word[0], "initial and name do not agree"
        out[label][i] = word
    return {label: " ".join(words) for label, words in out.items()}
