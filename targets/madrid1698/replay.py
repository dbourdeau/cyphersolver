"""Adapter for docs/_replay.py: key_1702.tsv on transcription/1702nov.txt against reading/1702nov.md.

Only the letter of 8 November 1702 is replayed here. The two letters of 1698 are checked by the scripts in verification/."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key_1702.tsv", "transcription": "transcription/1702nov.txt", "reading": "reading/1702nov.md"}


def mechanical():
    key = {}
    for l in (H / "key_1702.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        n, v = l.split("\t")[:2]
        key[n] = "" if v == "-" else v
    words = [l.split() for l in (H / "transcription/1702nov.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    return [("1702nov", [[(t, key.get(t)) for t in w] for w in words])]


def reading():
    t = " ".join(l for l in (H / "reading/1702nov.md").read_text(encoding="utf-8").splitlines() if not l.startswith("#"))
    return {"1702nov": re.sub(r"\{[^}]*\}", " ", t)}
