"""Replay adapter for docs/_replay.py on the 1876 Wrexham Eisteddfod peithynen."""
from collections import defaultdict
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "coelbren.tsv",
    "transcription": "transcription.tsv",
    "reading": "reading.md",
}


def load_key():
    with (HERE / "coelbren.tsv").open(encoding="utf-8") as fh:
        return {row["glyph"]: row["value"] for row in csv.DictReader(fh, delimiter="\t")}


def mechanical():
    key = load_key()
    by_stick = defaultdict(lambda: defaultdict(list))
    with (HERE / "transcription.tsv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            s = int(r["stick"])
            w = int(r["word_idx"])
            by_stick[s][w].append((r["glyph"], key[r["glyph"]]))
    for s in sorted(by_stick):
        label = f"stick_{s:02d}"
        words = [by_stick[s][w] for w in sorted(by_stick[s])]
        yield label, words


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    body = text.split("## Reading\n", 1)[1].split("\n## ", 1)[0]
    lines = [ln.strip() for ln in body.splitlines() if ln.strip()]
    return {f"stick_{i:02d}": ln for i, ln in enumerate(lines, 1)}
