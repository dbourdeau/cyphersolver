"""Replay both revised Piccolomini frames through the project comparator."""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "scripts"))
from decrypt import load_key, tokens

DIVIDED = False
POLYPHONY = {"S": ["i"], "G": ["q", "u"]}
FRAMES = ("24874", "24876")
KEY_PATH = HERE / "key_frozen.tsv"
SOURCES = {
    "key": KEY_PATH.name,
    "transcription": "second-reading/frame-24874.tsv and frame-24876.tsv",
    "reading": "second-reading/lettura-24874.txt and lettura-24876.txt",
}


def mechanical():
    key = load_key(KEY_PATH)
    key.update(S="s", G="g", F="f")
    result = []
    for frame in FRAMES:
        words = []
        path = HERE / "second-reading" / f"frame-{frame}.tsv"
        with path.open(encoding="utf-8") as source:
            for row in csv.DictReader(source, delimiter="\t"):
                for group in row["signs"].split():
                    if group in {"<SA>", "<VE>"}:
                        continue
                    words.append([(sign, key.get(sign, sign) if sign != "?" else None) for sign in tokens(group)])
        result.append((frame, words))
    return result


def reading():
    clear = {"24874": "[S. A.?]", "24876": "V. E."}
    return {
        frame: (HERE / "second-reading" / f"lettura-{frame}.txt")
        .read_text(encoding="utf-8")
        .replace(clear[frame], "")
        for frame in FRAMES
    }
