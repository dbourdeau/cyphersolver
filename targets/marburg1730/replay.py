"""Apply the collated consonants and points. Run directly to check counts and hashes."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = dict(key="KEY.tsv, REFINEMENTS.tsv", transcription="transcription.txt", reading="reading.txt")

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


def table(name):
    return {k: v.strip("[?]") for k, v, _ in
            (line.split("\t", 2) for line in read(name).splitlines()[1:])}


def decode(group):
    key = {**BASE, **REFINED}
    for token in re.findall(r"[a-zA-Z][^a-zA-Z]*", group):
        base, marks = token[0], token[1:]
        if base == "a" and "^" in marks:
            base, marks = "a^", marks.replace("^", "")
        pre = "".join(key[m] for m in marks if m in "+'\"{}")
        post = "".join(key[m] for m in marks if m in ":._<>")
        n = 2 if "^" in marks or "/" in marks else 1
        value = key.get(base)
        if value:
            yield token, pre + value * n + post
        else:
            yield base, None
            for mark in marks:
                yield mark, key[mark]


BASE, REFINED = table("KEY.tsv"), table("REFINEMENTS.tsv")


def mechanical():
    return [("5516", [list(decode(g)) for g in marked("transcription.txt").split()])]


def reading():
    return {"5516": marked("reading.txt")}


def decrypt(label):
    def output(m):
        return "⟦" + "".join(v or "?" for _, v in decode(m[1])) + "⟧"
    return re.sub("⟦([^⟧]*)⟧", output, read("transcription.txt"))


if __name__ == "__main__":
    check()
