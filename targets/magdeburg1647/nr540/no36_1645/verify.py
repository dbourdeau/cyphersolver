"""Replay the inherited glyph transcription with magdeburg1647/key.tsv."""
import csv
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = HERE.parents[1] / "key.tsv"
MARKED = re.compile(r"(\[[^\]]*\]|\{[^}]*\})")
SOURCE_SHA = "39e455efffc9550255ca729404c94af53f55ba9c980f40813ed188f9db90be45"
LITERAL_SHA = "df7406c6cb344ff2574ee593e2adc50c7f804a56e7f4ba5d685df120f6ad3430"


def load_key():
    with KEY.open() as source:
        rows = csv.DictReader((line for line in source if not line.startswith("#")), delimiter="\t")
        return {row["cipher"]: row["plain"] for row in rows}


def decode(text, key):
    return "".join(key.get(char.lower(), "?") if char.isalpha() else char for char in text)


def main():
    key = load_key()
    assert len(key) == 24
    source = HERE / "cipher_2026-11-12.txt"
    assert hashlib.sha256(source.read_bytes()).hexdigest() == SOURCE_SHA
    rows = dict(line.split("\t", 1) for line in source.read_text().splitlines() if line.startswith("L"))
    assert list(rows) == [f"L{n:02d}" for n in range(1, 39)]
    decoded = {}
    for label, text in rows.items():
        parts = MARKED.split(text)
        decoded[label] = "".join(p if i % 2 else decode(p, key) for i, p in enumerate(parts))
    result = "".join(f"{label}\t{text}\n" for label, text in decoded.items())
    assert result == (HERE / "literal.tsv").read_text()
    assert hashlib.sha256(result.encode()).hexdigest() == LITERAL_SHA
    with (HERE / "anchors.tsv").open() as anchor_file:
        anchors = list(csv.DictReader(anchor_file, delimiter="\t"))
    assert set(row["entry"] for row in anchors) == set("αβγδεζηθ")
    edition = (HERE / "READING.md").read_text()
    for row in anchors:
        tokens = [word for part in MARKED.split(rows[row["cipher_row"]])[::2] for word in part.split()]
        assert row["glyphs"] in tokens, row
        assert decode(row["glyphs"], key) == row["literal"], row
        assert row["clear_words"].lower() in edition.lower(), row
    print(f"{len(rows)} historical cipher rows; 24 key letters; {len(anchors)} anchored comparisons across eight clear-copy entries")
    print(f"Literal output SHA-256 {LITERAL_SHA}")
    print("Source identity and historical word readings require inspection of the linked manuscripts.")


if __name__ == "__main__":
    main()
