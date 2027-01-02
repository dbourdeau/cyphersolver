"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.txt.

Reads only these three data files. Run: python docs/_replay.py acqs1572 --check
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False          # the cipher does not mark word division
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.txt"}
APRIL, SEPTEMBER = "25 April 1572", "6 September 1572"


def _rows(name):
    for line in (HERE / name).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            yield line.split("\t")


def key():
    """null reads as nothing, a sign that is not read has no value."""
    return {r[0]: {"null": "", "not read": None}.get(r[1], r[1]) for r in list(_rows("key.tsv"))[1:]}


def mechanical():
    k, out = key(), {APRIL: [], SEPTEMBER: []}
    for label, signs in _rows("transcription.txt"):
        signs = signs.split("|")[-1]                     # before the bar: printed by Charriere, not in the reading
        signs = signs.replace("(clear)", " ").replace("[struck box]", " ")
        out[SEPTEMBER if label.startswith("C") else APRIL] += [(s, k.get(s)) for s in signs.split()]
    return [(d, [u]) for d, u in out.items()]


def reading():
    out, doc = {APRIL: "", SEPTEMBER: ""}, None
    for line in (HERE / "reading.txt").read_text(encoding="utf-8").splitlines():
        if re.match(r"\[(A|B|C|Margin|End)\b", line):
            doc = SEPTEMBER if line.startswith("[C") else APRIL
        elif doc and not line.startswith("#"):
            s = line.replace("[struck]", " ").replace("...", " ").replace("(l)", "l")
            s = s.replace("[blot; i]", "[..] [i]").replace("[blot]", "[..]").replace("[?]", " [..] ")
            s = s.replace("[le] ", "")                   # a supplied word that no sign carries
            out[doc] += " " + s
    return out
