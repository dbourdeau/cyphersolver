"""Replay adapter for docs/_replay.py on the Amgueddfa Cymru twelve-stave peithynen (PCW 576972)."""
from collections import defaultdict
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "coelbren_hybrid.tsv",
    "transcription": "transcription.tsv",
    "reading": "reading.md",
}


def load_key():
    with (HERE / "coelbren_hybrid.tsv").open(encoding="utf-8") as fh:
        return {row["glyph"]: row["value"] for row in csv.DictReader(fh, delimiter="\t")}


def mechanical():
    key = load_key()
    by_face = defaultdict(lambda: defaultdict(list))
    with (HERE / "transcription.tsv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            f = int(r["face_idx"])
            w = int(r["word_idx"])
            by_face[f][w].append((r["glyph"], key[r["glyph"]]))
    for f in sorted(by_face):
        label = f"face_{f:02d}"
        words = [by_face[f][w] for w in sorted(by_face[f])]
        yield label, words


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    body = text.split("## Reading\n", 1)[1].split("\n## ", 1)[0]
    lines = [ln.strip() for ln in body.splitlines() if ln.strip()]
    return {f"face_{i:02d}": ln for i, ln in enumerate(lines, 1)}
