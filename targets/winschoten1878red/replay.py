"""Adapter for docs/_replay.py: key.tsv (standard 26-letter ROT13) on winschoten1878red."""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_*.txt",
    "reading": "reading_*.md",
}
DOCS = ["1878-05-01", "1878-05-08"]


def _load_key():
    return dict(l.split("\t")[:2] for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip())


def mechanical():
    key = _load_key()
    out = []
    for doc_id in DOCS:
        words = []
        in_doc = False
        for ln in (HERE / f"transcription_{doc_id}.txt").read_text(encoding="utf-8").splitlines():
            if ln.startswith("@ "):
                in_doc = True
                continue
            if in_doc and ln.strip() and not ln.startswith("#"):
                for tok in ln.strip().split():
                    u = [(ch.lower(), key[ch.lower()]) for ch in tok if ch.lower() in key]
                    if u:
                        words.append(u)
        out.append((doc_id, words))
    return out


def reading():
    out = {}
    for doc_id in DOCS:
        lines = []
        for ln in (HERE / f"reading_{doc_id}.md").read_text(encoding="utf-8").splitlines():
            s = ln.strip()
            if not s or s.startswith("#") or s.startswith("<!--") or s.startswith("Clear "):
                continue
            lines.append(s)
        out[doc_id] = " ".join(lines)
    return out
