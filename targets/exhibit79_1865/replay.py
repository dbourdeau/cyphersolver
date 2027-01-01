"""docs/_replay.py adapter for Lincoln Assassination Trial Exhibit 79 (exhibit79_1865)."""
import pathlib
import re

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
        if not line.strip():
            continue
        sym, plain, *_ = line.split("\t")
        key[sym] = plain
    for up in ("W", "J", "P", "G", "R"):
        key[up] = up.lower()
    return key


def mechanical():
    key = _load_key()
    pages = {"page1": [], "page2": []}
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        label, body = s.split("\t", 1)
        bucket = "page1" if label.startswith("P1") else "page2"
        for raw in (w.strip() for w in body.split("|")):
            if raw == "[STRUCK]":
                continue
            if raw.startswith("[PLAIN:") and raw.endswith("]"):
                continue
            word_units = []
            for tok in raw.split():
                if tok == "-":
                    continue
                if tok == "[BLOT]":
                    word_units.append(("[BLOT]", None))
                else:
                    norm_t = tok.lower() if tok in ("W", "J", "P", "G", "R") else tok
                    word_units.append((norm_t, key[tok]))
            if word_units:
                pages[bucket].append(word_units)
    return [("page1", pages["page1"]), ("page2", pages["page2"])]


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    buckets = {"page1": [], "page2": []}
    current = None
    in_fence = False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("### Page 1"):
            current = "page1"
            continue
        if s.startswith("### Page 2"):
            current = "page2"
            continue
        if s.startswith("## "):
            current = None
            in_fence = False
            continue
        if current and s.startswith("```"):
            in_fence = not in_fence
            continue
        if current and in_fence and s:
            # Strip unenciphered plain segments (15-65, O B) so replay aligns strictly over the 245 cipher words
            body = re.sub(r"\b15-65\b", "", s)
            body = re.sub(r"\bO B\b", "", body)
            body = " ".join(body.split())
            buckets[current].append(body)
    return {
        "page1": " ".join(buckets["page1"]),
        "page2": " ".join(buckets["page2"]),
    }
