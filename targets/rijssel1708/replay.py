"""Adapter for docs/_replay.py for rijssel1708 (NL-HaNA 1.01.02 inv. 9190).

The cipher does not mark word division (DIVIDED = False). Plain numbers 1-200
encode static homophonic letters (including ij); 203-223 encode descending
numerals; 231-992 encode a reverse-alphabetical 18th-century Dutch word and
syllable list; overlined numbers (_358, _427, _543, _554 on 1708oct16; written
without overbars as 371, 447, 543, 985 on 1708nov10) encode places, titles, and
large quantities. Open codes (59, 794, 831) and binding-gutter cuts (?1-?4) are
emitted as open units (value None) and matched to [...] or bracketed emendations
in reading().
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [
    "1708oct16",
    "1708nov10",
]

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": ["key.tsv"],
    "transcription": [f"{d}_transcription.txt" for d in DOCS],
    "reading": [f"{d}_reading.md" for d in DOCS],
}

TOKEN_RE = re.compile(r"[_^]?\d+|\?\d+")


def _load_key():
    key = {}
    with open(HERE / "key.tsv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key[row["code"]] = row["value"]
    return key


def mechanical():
    key = _load_key()
    out = []
    for doc_id in DOCS:
        words = []
        src = HERE / f"{doc_id}_transcription.txt"
        for raw in src.read_text(encoding="utf-8").splitlines():
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            body = re.sub(r"^[0-9]+[RL]\.[0-9]+:\s*", "", s)
            for tok in TOKEN_RE.findall(body):
                val = key.get(tok, None)
                words.append([(tok, val)])
        out.append((doc_id, words))
    return out


def reading():
    out = {}
    for doc_id in DOCS:
        src = HERE / f"{doc_id}_reading.md"
        body = "\n".join(
            l for l in src.read_text(encoding="utf-8").splitlines()
            if not l.lstrip().startswith("#")
        )
        text = " ".join(re.findall(r"⟦(.*?)⟧", body, flags=re.S))
        out[doc_id] = re.sub(r"\s+", " ", text).strip()
    return out
