"""Replay adapter for docs/_replay.py on the Amgueddfa Cymru Meirionnydd peithynen."""
from collections import defaultdict
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "coelbren_variant.tsv",
    "transcription": "transcription.tsv",
    "reading": "reading.md",
}


def load_key():
    with (HERE / "coelbren_variant.tsv").open(encoding="utf-8") as fh:
        return {r["glyph"]: r["value"] for r in csv.DictReader(fh, delimiter="\t")}


def mechanical():
    key = load_key()
    by_face = defaultdict(lambda: defaultdict(list))
    with (HERE / "transcription.tsv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            by_face[int(r["face"])][int(r["word_idx"])].append((r["glyph"], key[r["glyph"]]))
    for f in sorted(by_face):
        yield f"face_{f:02d}", [by_face[f][w] for w in sorted(by_face[f])]


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    body = text.split("## Reading\n", 1)[1].split("\n## ", 1)[0]
    lines = [ln.strip() for ln in body.splitlines() if ln.strip()]
    return {f"face_{i:02d}": ln for i, ln in enumerate(lines, 1)}
