"""Adapter for docs/_replay.py: reyes1902 (CEHM-Carso DLI-1.39.19527, #10748)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {"key": "key.tsv", "transcription": "transcription_10748.txt", "reading": "reading_10748.md"}
POLYPHONY = {}

def _key():
    k = {}
    for ln in open(os.path.join(HERE, "key.tsv"), encoding="utf-8"):
        if ln.startswith("#") or ln.startswith("code\t") or not ln.strip():
            continue
        parts = ln.rstrip("\n").split("\t")
        k[parts[0]] = parts[1] if len(parts) > 1 and parts[1] else None
    return k

def mechanical():
    k = _key()
    words = []
    for ln in open(os.path.join(HERE, "transcription_10748.txt"), encoding="utf-8"):
        if ln.startswith("#") or not ln.strip():
            continue
        grps = ln.rstrip("\n").split("\t")[2].split("-")
        words.append([(g, k.get(g)) for g in grps])
    return [("cat_10748", words)]

def reading():
    s = open(os.path.join(HERE, "reading_10748.md"), encoding="utf-8").read()
    blk = s.split("```marked")[1].split("```")[0]
    parts = [ln.split(":", 1)[1].strip() for ln in blk.splitlines() if ":" in ln]
    return {"cat_10748": " ".join(parts)}
