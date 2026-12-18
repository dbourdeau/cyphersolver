"""Apply the printed substitution, and supply the CypherSolver replay interface."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
LABEL = "CFCE_3430"


def text(name):
    return (ROOT / name).read_text(encoding="utf-8")


def key():
    rows = dict(line.split("\t") for line in text("key.tsv").splitlines())
    return dict(zip(rows["cipher"], rows["plain"].lower()))


def groups():
    s = text("transcription.txt").replace("-", "")
    # The two proposed joins affect scoring only. The literal output keeps both breaks.
    s = s.replace("VSFYOK BMON", "VSFYOKBMON").replace("KDZSO\nFC", "KDZSOFC")
    return [w for w in s.split() if w.isalpha()]


def mechanical():
    table = key()
    return [(LABEL, [[(ch, table[ch]) for ch in w] for w in groups()])]


def reading():
    s = text("reading.md").split("## Lectura\n", 1)[1]
    return {LABEL: " ".join(re.findall("⟦([^⟧]+)⟧", s))}


if __name__ == "__main__":
    print(text("transcription.txt").translate(str.maketrans(key())), end="")
