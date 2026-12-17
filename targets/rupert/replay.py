"""Replay only the two Warburton 1644 passages in key 118."""
from pathlib import Path
import hashlib
import json
import re

from keys import K118_LET, K118_NULLS

HERE = Path(__file__).resolve().parent
DOCS = ("charles1644", "digby1644")
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": ["keys.py", "key118.tsv"],
           "transcription": [d + "_transcription.txt" for d in DOCS],
           "reading": [d + "_reading.txt" for d in DOCS]}
PASSAGE = re.compile("⟦([^⟧]+)⟧")


def text(name):
    return (HERE / name).read_text(encoding="utf-8")


def rows(name):
    for line in text(name).splitlines():
        if line and not line.startswith("#"):
            yield line.split("\t")


KEY = {str(n): c for n, c in K118_LET.items()}
KEY.update({str(n): "" for n in K118_NULLS})
exported = {g: "" if v == "-" else v for g, v in rows("key118.tsv")}
assert {g: v for g, v in exported.items() if g != "a1"} == KEY
KEY["a1"] = exported["a1"]


def passage(doc, kind):
    body = "\n".join(line for line in text(f"{doc}_{kind}.txt").splitlines()
                     if not line.startswith("#")).strip()
    run, = PASSAGE.findall(body)
    return run, PASSAGE.sub("", body)


def mechanical():
    for doc in DOCS:
        groups, clear = passage(doc, "transcription")
        assert clear == passage(doc, "reading")[1], f"clear text changed in {doc}"
        tokens = re.sub(r"[,.:]", " ", groups.replace("A 1", "a1")).split()
        yield doc, [[(g, KEY.get(g)) for g in tokens]]


def reading():
    return {doc: passage(doc, "reading")[0] for doc in DOCS}


def check():
    for line in text("SHA256SUMS.txt").splitlines():
        digest, filename = line.split("  ", 1)
        data = (HERE / filename).read_bytes().replace(b"\r\n", b"\n")
        assert hashlib.sha256(data).hexdigest() == digest, filename
    profile = json.loads(text("profile.json"))
    pairs = []
    for doc, (units,) in mechanical():
        length = next(d["length"] for d in profile["documents"] if d["id"] == doc)
        assert (len(units), len(set(units))) == (length["tokens"], length["distinct"])
        entry = next(t for t in profile["outcome"]["texts"] if t["doc"] == doc)
        words = reading()[doc].split()
        holes = sum(w.startswith("[") for w in words)
        assert (len(words), holes, 1 - holes/len(words)) == (
            entry["cipher_words"], entry["holes"], entry["read_share"])
        expected = ["# Key 118. A dot is a null. Brackets mark unvalued groups.",
                    "# One line of groups followed by the literal output, in order.",
                    " ".join(g for g, _ in units),
                    " ".join(f"[{g}]" if v is None else v or "." for g, v in units)]
        assert text(doc + "_decryption.txt").splitlines() == expected
        pairs.extend([g, "?" if v is None else v or "-"] for g, v in units)
        print(doc, len(units), "printed groups,", len(words)-holes, "/", len(words), "printed slots")
    assert list(rows("validation.tsv")) == pairs
    passed = total = 0
    for page, groups, gloss in rows("carte1645.tsv"):
        if groups == "a1":
            assert KEY[groups] == gloss
            continue
        got = "".join(K118_LET[int(g)] for g in groups.split())
        total += 1
        if got == gloss.lower().replace("u", "v").replace("j", "i"):
            passed += 1
        else:
            print(page, got, gloss)
    print("Carte:", passed, "/", total)
    assert (passed, total) == (15, 18)


if __name__ == "__main__":
    check()
