"""Replay adapter for docs/_replay.py (Munich, BSB, Cgm 399, eight folios)."""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def _load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if line.strip():
            cols = line.split("\t")
            key[cols[0]] = cols[1]
    return key


def mechanical():
    key = _load_key()
    words = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#") or s.startswith("@ "):
            continue
        words.append([(t, key[t]) for t in s.split()])
    return [("cgm399", words)]


def reading():
    rows = [l.split("\t") for l in (HERE / "words.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    out = []
    for r in rows:
        w = r[4].replace(" ", "")
        out.append(w)
    return {"cgm399": " ".join(out)}
