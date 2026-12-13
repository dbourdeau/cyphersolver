"""Reproduce both notices with the May value J for 2 retained throughout."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
DOCS = ("6005", "6006")
SOURCES = dict(key="key.tsv", transcription="6005_transcription.txt, 6006_transcription.txt",
               reading="6005_reading.txt, 6006_reading.txt")

def read(name):
    return (ROOT / name).read_text(encoding="utf-8").replace("\r", "")


def marked(name):
    return " ".join(re.findall(r"⟦([^⟧]*)⟧", read(name)))


def measures(text):
    words = text.split()
    holes = sum("[" in w for w in words)
    return dict(cipher_words=len(words), holes=holes, read_share=round(1 - holes / len(words), 6))


def pairs():
    return [pair for _, words in mechanical() for word in words for pair in word]


def check():
    import hashlib
    import json

    prof = json.loads(read("profile.json"))
    entries = prof["outcome"]["texts"]
    docs = prof["documents"]
    total = holes = 0
    for entry, doc, (label, words) in zip(entries, docs, mechanical(), strict=True):
        assert entry["doc"] == label == doc["id"]
        counts = measures(reading()[label])
        assert all(entry[k] == v for k, v in counts.items())
        units = [u for word in words for u, _ in word]
        assert (len(units), len(set(units))) == (doc["length"]["tokens"], doc["length"]["distinct"])
        total += counts["cipher_words"]
        holes += counts["holes"]
        assert read(entry["decryption"]) == decrypt(label)
        print(label, counts)
    assert prof["outcome"]["fraction_read"] == round(1 - holes / total, 6)
    expected = [(u, v or "?") for u, v in pairs()]
    assert [tuple(row.split("\t")) for row in read("validation.tsv").splitlines()
            if not row.startswith("#")] == expected
    for line in read("SHA256SUMS.txt").splitlines():
        digest, name = line.split("  ", 1)
        assert hashlib.sha256(read(name).encode("utf-8")).hexdigest() == digest, name
    print("Decryption, validation pairs, counts and SHA-256 agree.")


def key(name):
    return {r["cipher"]: r["plain"] for r in
            csv.DictReader(read(name).splitlines(), delimiter="\t") if r["plain"] != "?"}


def groups(doc):
    s = marked(doc + "_transcription.txt")
    return s.replace("^", "").replace("×", "x").replace("\n", "").split(".")


def mechanical():
    table = key("key.tsv")
    return [(doc, [[(c, table[c]) for c in word] for word in groups(doc)]) for doc in DOCS]


def reading():
    return {doc: marked(doc + "_reading.txt") for doc in DOCS}


def decrypt(label):
    table = key("key.tsv")

    def apply(m):
        s = m[1].replace("^", "").replace("×", "x")
        return "⟦" + "".join(table[c].upper() if c in table else c for c in s) + "⟧"

    return re.sub("⟦([^⟧]*)⟧", apply, read(label + "_transcription.txt"))


if __name__ == "__main__":
    check()
