"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md. The signs are in groups, one group for each word."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def key():
    rows = [x.split("\t") for x in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if x.strip()]
    return {r[0]: r[2][0] for r in rows}


def groups():
    """Words as strings of signs; a word broken at a line end (|) is joined."""
    text = " ".join(x[4:] for x in (H / "transcription.txt").read_text(encoding="utf-8").splitlines() if x.startswith("L"))
    return re.sub(r"\|\s*", "", text).split()


def mechanical():
    k = key()
    return [("cloth", [[(c, k.get(c)) for c in g if c != "?"] for g in groups()])]


def reading():
    lines = (H / "reading.md").read_text(encoding="utf-8").splitlines()
    text = " ".join(x for x in lines[3:] if x.strip())
    return {"cloth": text.replace("[..]to", "[..] to").replace("?]", "]")}


if __name__ == "__main__":
    k = key()
    out = [" ".join("".join(k.get(c, "." if c == "_" else c) for c in g if c != "?") for g in x[4:].split())
           for x in (H / "transcription.txt").read_text(encoding="utf-8").splitlines() if x.startswith("L")]
    old = [x[4:] for x in (H / "decryption.txt").read_text(encoding="utf-8").splitlines() if x.startswith("L")]
    states = [x.split("\t")[5] for x in (H / "words.tsv").read_text(encoding="utf-8").splitlines()[1:]]
    print("decryption.txt is the output of key.tsv:", out == old)
    print(len(states), "words:", {s: states.count(s) for s in sorted(set(states))})
