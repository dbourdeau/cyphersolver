"""Adapter for docs/_replay.py: key.tsv on ciphertext.tsv against reading.txt, for the numbers without a gloss.

Reads only these three data files. Run: python docs/_replay.py anglesey1663 --check
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True           # one row or one "|" part of ciphertext.tsv is one word of the reading
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "ciphertext.tsv", "reading": "reading.txt"}


def _rows(name):
    for line in (HERE / name).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            yield line.split("\t")


def key():
    """null reads as nothing, ? is an open number; 104 stands for "tee" in the one bare place (commit-tee)."""
    out = {}
    for number, value, _ in list(_rows("key.tsv"))[1:]:
        out[number] = {"null": "", "?": None}.get(value, value.split(", ")[-1])
    return out


def mechanical():
    k, out = key(), {}
    for doc, _, numbers, _ in ((r + [""] * 4)[:4] for r in list(_rows("ciphertext.tsv"))[1:]):
        for word in numbers.split("|"):
            out.setdefault(doc, []).append([(n, k.get(n)) for n in word.split()])
    return list(out.items())


def _cipher_only(line):
    """Drop the clear text: everything inside round brackets, nested ones included."""
    out, depth = [], 0
    for c in line:
        depth += (c == "(") - (c == ")")
        if depth == 0 and c != ")":
            out.append(c)
    return "".join(out)


def reading():
    out, doc = {}, None
    for line in (HERE / "reading.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"(166\d-\d\d-\d\d)", line)
        if m:
            doc = m.group(1)
        elif doc and line and not line.startswith("#"):
            s = _cipher_only(line)
            s = re.sub(r"\[[35]\]", " ", s)                     # nulls
            s = re.sub(r"\[\d+\]", " [..] ", s)                 # open numbers
            # the genitive is not written after 855, 896 and 918; the editor himself reads 896 both ways
            s = re.sub(r"(King|Anglesey|Hamilton)'s", r"\1", s)
            out[doc] = out.get(doc, "") + " " + re.sub(r"[{}?-]", "", s)
    return out
