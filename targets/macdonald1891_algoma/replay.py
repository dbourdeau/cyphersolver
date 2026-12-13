"""Slater 1888, decode with Matthew Brown's +1013. Run this file for the cross-checks."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = dict(key="key.tsv", transcription="transcription.txt", reading="reading.txt")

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


def key():
    table = {}
    for i, row in enumerate(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"), 1):
        assert int(row["position"]) == i
        cipher, plain = int(row["cipher_row"]), int(row["plain_row"])
        assert plain == (cipher - 1 + 1013) % 25000 + 1
        word = row["word"]
        assert row["Brown"] == ("?" if i == 9 else word.upper())
        token = row["checked_form"].lower()
        assert table.setdefault(token, word) == word
    return table


def mechanical():
    words = re.findall("[a-z]+", marked("transcription.txt").lower())
    records = list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"))
    assert [r["checked_form"].lower() for r in records] == words
    table = key()
    return [("557813", [[(token, table[token])] for token in words])]


def decrypt(label):
    table = key()
    return re.sub("⟦([^⟧]*)⟧", lambda m: "⟦" + re.sub(
        "[a-zA-Z]+", lambda w: table[w[0].lower()], m[1]) + "⟧", read("transcription.txt"))


def reading():
    return {"557813": marked("reading.txt")}


if __name__ == "__main__":
    check()
