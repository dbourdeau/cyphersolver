"""Adapter for docs/_replay.py: unchanged frozen KEY_v10.tsv applied to units.tsv."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {
    "key": "../despatches/keys/KEY_v10.tsv",
    "transcription": "units.tsv",
    "reading": "units.tsv",
}
POLYPHONY = {}


def _key():
    K = {}
    for line in (HERE / "../despatches/keys/KEY_v10.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        K[parts[0].strip()] = parts[1].strip()
    return K


def _rows():
    rows = []
    for line in (HERE / "units.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        rows.append(line.split("\t"))
    return rows


def mechanical():
    K = _key()
    stream = []
    for uid, loc, toks, dec, rdg, status in _rows():
        for t in toks.split():
            stream.append((t, K.get(t, None)))
    return [("despatch_1677-12-22_bare", [stream])]


def reading():
    words = [row[4] for row in _rows()]
    return {"despatch_1677-12-22_bare": " ".join(words)}
