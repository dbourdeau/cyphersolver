"""Adapter for docs/_replay.py: key.tsv on the cipher words of ciphertext.tsv against reading.tsv.

Row n of the key stands twice, so a pair with n has two values. The one that is commoner in English (a h n s y)
is tried first; the other one (c f l q w) is declared as polyphony.
The number codes are not in this test: only 151 and 179 have a printed value.
Reads only these three data files. Run: python docs/_replay.py calvertroe1622 --check
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True           # the cipher words stand apart
SOURCES = {"key": "key.tsv", "transcription": "ciphertext.tsv", "reading": "reading.tsv"}


def _rows(name):
    for line in (HERE / name).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            yield line.split("\t")


def _pairs():
    return {r[0]: sorted(r[1].lower().split("/"), key=lambda v: v not in "ahnsy")
            for r in _rows("key.tsv") if re.fullmatch(r"[a-z]{2}", r[0])}


POLYPHONY = {p: v[1:] for p, v in _pairs().items() if len(v) > 1}


def mechanical():
    k, out = {p: v[0] for p, v in _pairs().items()}, {}
    for doc, kind, cipher in list(_rows("ciphertext.tsv"))[1:]:
        if kind == "word":
            c = cipher.lower().replace("ç", "c")
            out.setdefault(doc, []).append([(c[i:i + 2], k.get(c[i:i + 2])) for i in range(0, len(c), 2)])
    return list(out.items())


def reading():
    out = {}
    for doc, _, text, *_ in list(_rows("reading.tsv"))[1:]:
        out[doc] = out.get(doc, "") + " " + text
    return out
