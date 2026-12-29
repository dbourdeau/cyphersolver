"""Adapter for docs/_replay.py: key.tsv (modified ROT13 d=d, q=q, ij/y=l) on winschoten1878."""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def _load_key():
    return dict(l.split("\t")[:2] for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip())


def _tokenize_word(w: str, key: dict, signs: list):
    units = []
    i = 0
    while i < len(w):
        for c in signs:
            if w[i : i + len(c)].lower() == c:
                units.append((c, key[c]))
                i += len(c)
                break
        else:
            i += 1
    return units


def mechanical():
    key = _load_key()
    signs = sorted(key, key=len, reverse=True)
    out = []
    doc_id = None
    words = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("@ "):
            if doc_id is not None:
                out.append((doc_id, words))
            doc_id = ln[2:].strip()
            words = []
        elif doc_id and ln.strip() and not ln.startswith("#"):
            for tok in ln.strip().split():
                u = _tokenize_word(tok, key, signs)
                if u:
                    words.append(u)
    if doc_id is not None:
        out.append((doc_id, words))
    return out


def reading():
    out = {}
    doc_id = None
    lines = []
    for ln in (HERE / "reading.md").read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            if doc_id is not None:
                out[doc_id] = " ".join(lines)
            doc_id = ln[3:].strip()
            lines = []
        elif doc_id and ln.strip() and not ln.startswith("#"):
            lines.append(ln.strip())
    if doc_id is not None:
        out[doc_id] = " ".join(lines)
    return out
