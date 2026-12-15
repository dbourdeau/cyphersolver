"""Replay the marked groups and verify the literal tables and word counts."""
import csv
import json
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = True
SOURCES = dict(key="key.tsv", transcription="notices/*/transcription.txt",
               reading="notices/*/reading.txt")
with (HERE / "key.tsv").open(encoding="utf-8") as f:
    KEY = {row["sign"]: row["values"].split("/") for row in csv.DictReader(f, delimiter="\t")}
POLYPHONY = {s: v[1:] for s, v in KEY.items() if len(v) > 1}
SPAN = re.compile("⟦([^⟦⟧]+)⟧")
DOCS = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))["outcome"]["texts"]


def groups(doc, field):
    text = (HERE / doc[field]).read_text(encoding="utf-8")
    return [(n, word) for n, line in enumerate(text.splitlines(), 1) for word in SPAN.findall(line)]


def mechanical():
    return [(d["doc"], [[(s, None if s == "?" else KEY[s][0]) for s in word.lower()]
                        for _, word in groups(d, "transcription")]) for d in DOCS]


def reading():
    return {d["doc"]: " ".join(w for _, w in groups(d, "reading")) for d in DOCS}


def verify():
    pairs = ["# model: fr-modern", "# source: transcription.txt groups in print order"]
    for d in DOCS:
        rows = ["line\tcipher\tkey_output\treading"]
        holes = 0
        for (line, word), (_, proposed) in zip(groups(d, "transcription"), groups(d, "reading"), strict=True):
            choices = [KEY[s] for s in word.lower()]
            literal = "".join(v[0] if len(v) == 1 else "{" + "/".join(v) + "}" for v in choices)
            rows.append(f"{line}\t{word}\t{literal}\t{proposed}")
            plain = re.sub("[^a-z]", "", unicodedata.normalize("NFD", proposed.lower()))
            marked = "[" in proposed
            holes += marked
            if not marked and (len(plain) != len(word) or any(p not in v for p, v in zip(plain, choices))):
                raise ValueError(f"{word} does not give {proposed}")
            for i, (s, values) in enumerate(zip(word.lower(), choices)):
                value = values[0] if len(values) == 1 else plain[i]
                pairs.append(f"{s}\t{value}")
        n = len(rows) - 1
        if (n, holes) != (d["cipher_words"], d["holes"]) or abs(1 - holes / n - d["read_share"]) > 1e-5:
            raise ValueError(f"Wrong counts for {d['doc']}")
        if (HERE / d["decryption"]).read_text(encoding="utf-8").splitlines() != rows:
            raise ValueError(d["decryption"])
        print(d["doc"], f"{n-holes}/{n} cipher words")
    if (HERE / "validation.tsv").read_text(encoding="utf-8").splitlines() != pairs:
        raise ValueError("validation.tsv")


if __name__ == "__main__":
    verify()
