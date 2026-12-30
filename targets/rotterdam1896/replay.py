"""Adapter for docs/_replay.py: key.tsv (dotted A=1..Z=26, em-dash word dividers) on rotterdam1896."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def _load_key():
    return dict(l.split("\t")[:2] for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip())


def mechanical():
    key = _load_key()
    out = []
    doc_id = None
    raw_lines = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("@ "):
            if doc_id is not None:
                out.append((doc_id, _split_words(raw_lines, key)))
            doc_id = ln[2:].strip()
            raw_lines = []
        elif doc_id and ln.strip() and not ln.startswith("#"):
            cleaned = re.sub(r"\{[^}]*\}", "", ln).strip()
            if cleaned:
                raw_lines.append(cleaned)
    if doc_id is not None:
        out.append((doc_id, _split_words(raw_lines, key)))
    return out


def _split_words(raw_lines: list, key: dict) -> list:
    joined = "".join(raw_lines)
    words = []
    for part in re.split(r"\s*—\s*", joined):
        nums = re.findall(r"\d+", part)
        if nums:
            words.append([(n, key[n]) for n in nums])
    return words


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
