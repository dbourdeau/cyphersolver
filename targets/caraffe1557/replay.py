"""Adapter for docs/_replay.py: key.tsv on the cipher runs of transcription.txt against the « » passages of reading.md.

The word limits are those of words.txt. A cover word (connect, secund, bien, parolles) is taken as it is written; the
person meant, in ( ) in the reading, comes from the clear copy of the time and is left out here.
Two places marked in the reading are not put against a sign: [le] before Roy, which no sign gives (r19), and
[?faict au], which stands for one sign without a value (r9) and goes in as a hole.
"""
import importlib.util
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

_spec = importlib.util.spec_from_file_location("caraffe1557_decode", H / "decode.py")
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def value(key, sign):
    k = key[sign.rstrip("?")]
    if k["part"] == "name":
        return re.sub(r"[<>\[\]]", "", sign)
    return None if k["part"] == "unread" else k["letters"]


def mechanical():
    key = _d.key()
    return [("f35", [[(s, value(key, s)) for s in signs] for _, _, signs in _d.words()])]


def reading():
    body = " ".join(x for x in (H / "reading.md").read_text(encoding="utf-8").splitlines()[3:] if x.strip())
    text = " ".join(re.findall("«([^»]*)»", body)).replace("[le] ", "").replace("[?faict au]", "[..]")
    return {"f35": re.sub(r"\([^)]*\)", " ", text).replace("*", "").replace("?", "")}
