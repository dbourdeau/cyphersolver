"""Reapply frozen DJA key.tsv and audit word counts for figaro1879jun03 (Cat. 8289)."""
import csv
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCES = dict(key="key.tsv", reading="notices/*/reading.txt",
               transcription="notices/*/transcription.txt")
DIVIDED = True
POLYPHONY = {}
DOCS = json.loads((ROOT / "profile.json").read_text(encoding="utf8"))["outcome"]["texts"]


def table(name):
    with (ROOT / name).open(encoding="utf8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


KEY = {(row["table"], row["sign"]): row["value"] for row in table("key.tsv")}


def spans(doc, field):
    return re.findall("⟦([^⟧]*)⟧", (ROOT / doc[field]).read_text(encoding="utf8"))


def words(doc):
    for group in spans(doc, "transcription"):
        yield [tuple(unit.split(":", 1)) for unit in group.split()]


def mechanical():
    return [(d["doc"], [[(k + ":" + s, KEY[k, s] or None) for k, s in w]
                        for w in words(d)]) for d in DOCS]


def reading():
    return {d["doc"]: " ".join(spans(d, "reading")) for d in DOCS}


def check(d):
    count = holes = 0
    for units, word, row in zip(words(d), spans(d, "reading"), table(d["decryption"]), strict=True):
        count += 1
        raw = "".join(KEY[k, s] or "?" for k, s in units)
        shown = " ".join(s for k, s in units)
        if (shown, raw, word) != (row["signs"], row["literal"], row["reading"].rstrip(".,!?")):
            raise ValueError((d["doc"], row))
        if "[" in word:
            holes += 1
        else:
            plain = unicodedata.normalize("NFD", word.lower().replace("œ", "oe"))
            if raw != re.sub("[^a-z]", "", plain):
                raise ValueError((d["doc"], word, raw))
    if (count, holes) != (d["cipher_words"], d["holes"]) or abs(1 - holes/count - d["read_share"]) > 1e-5:
        raise ValueError(d["doc"])
    print(d["doc"], f"{count-holes}/{count}")


if __name__ == "__main__":
    for document in DOCS:
        check(document)
