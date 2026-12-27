"""Reapply key.tsv, check coverage against the print and audit the word counts."""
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
    out = []
    for d in DOCS:
        for i, w in enumerate(words(d), 1):
            out.append((f"{d['doc']}:w{i}", [[(k + ":" + s, KEY[k, s] or None) for k, s in w]]))
    return out


def reading():
    out = {}
    for d in DOCS:
        for i, w in enumerate(spans(d, "reading"), 1):
            out[f"{d['doc']}:w{i}"] = w
    return out


def check(d):
    body = (ROOT / d["transcription"]).with_name("print.txt").read_text(encoding="utf8")
    signs = re.sub(r"\{[^}]*\}", "", body.lower())
    alphabet = r"[^a-z0-9+,;]"
    printed = re.sub(alphabet, "", signs)
    stream = "".join(s for w in words(d) for _, s in w)
    # A comma after n is punctuation. Commas after digits belong to the key.
    if printed.replace('n,', 'n') != stream:
        raise ValueError((d["doc"], printed, stream))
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
