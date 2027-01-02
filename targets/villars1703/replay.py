"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.txt.

Reads only these three data files. Run: python docs/_replay.py villars1703 --check
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False          # the cipher does not mark word division
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.txt"}


def _rows(name):
    for line in (HERE / name).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            yield line.split("\t")


def key():
    """Basis C (not settled) counts as no value; 144 and 448 are stops."""
    return {r[0]: (None if r[2] == "C" else r[1].strip(".")) for r in _rows("key.tsv") if r[0] != "code"}


def mechanical():
    k = key()
    out = []
    for label, groups in _rows("transcription.txt"):
        groups = groups.split()
        # passage 6 is cut after "si on le": the e of "le" would else be matched with the e of 670 "estre"
        parts = [("6a", groups[:3]), ("6b", groups[3:])] if label == "6" else [(label, groups)]
        out += [(f"passage {n}", [[(g, k.get(g)) for g in part]]) for n, part in parts]
    return out


def reading():
    out = {}
    for line in (HERE / "reading.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\d+)\. (.*)", line)
        if m:
            text = re.sub(r"\([^)]*\)", " ", m.group(2))      # clear text of the letter
            text = re.sub(r"\{\[[^\]]*\](ve)?\}", " [..] ", text)  # a word taken whole from the prints is an unread hole here
            text = re.sub(r"[{}?/]", " ", text)
            if m.group(1) == "6":
                a, b = text.split("si on le", 1)
                out["passage 6a"], out["passage 6b"] = a + "si on le", b
            else:
                out[f"passage {m.group(1)}"] = text
    return out
