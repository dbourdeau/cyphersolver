"""Replay adapter for docs/_replay.py (Frankfurt am Main, UB, Ms. germ. qu. 8)."""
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


def _token_units(tok, key):
    units = []
    i = 0
    while i < len(tok):
        if tok[i] == "(":
            j = tok.index(")", i)
            for c in tok[i + 1 : j]:
                units.append((None, c))
            i = j + 1
        else:
            ch = tok[i]
            if ch in key:
                units.append((ch, key[ch]))
            elif ch == "?":
                units.append(("?", None))
            else:
                units.append((None, ch))
            i += 1
    return units


def mechanical():
    key = _load_key()
    words = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#") or s.startswith("@ "):
            continue
        w = []
        for tok in s.split():
            w.extend(_token_units(tok, key))
        words.append(w)
    return [("germqu8", words)]


def reading():
    rows = [l.split("\t") for l in (HERE / "words.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    return {"germqu8": " ".join(r[4] for r in rows)}
