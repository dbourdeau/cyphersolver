"""Adapter for docs/_replay.py: escudero1891 (CEHM-Carso DLI.31.6043.1 and its repetition DLI.31.6047.1)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
DOCS = ("6043", "6047")
SOURCES = {
    "key": "key_frozen.tsv",
    "transcription": ", ".join(f"transcription_{d}.txt" for d in DOCS),
    "reading": "reading_6043.md",
}
POLYPHONY = {}


def _key():
    k = {}
    for ln in open(os.path.join(HERE, "key_frozen.tsv"), encoding="utf-8"):
        if ln.startswith("#") or not ln.strip():
            continue
        c, p = ln.rstrip("\n").split("\t")[:2]
        k[c] = None if p == "?" else p
    return k


def mechanical():
    k = _key()
    out = []
    for d in DOCS:
        words = []
        for ln in open(os.path.join(HERE, f"transcription_{d}.txt"), encoding="utf-8"):
            if ln.startswith("#") or not ln.strip():
                continue
            grps = ln.rstrip("\n").split("\t")[2].split("-")
            words.append([(g, k.get(g)) for g in grps])
        out.append((f"DLI.31.{d}.1", words))
    return out


def reading():
    s = open(os.path.join(HERE, "reading_6043.md"), encoding="utf-8").read()
    blk = s.split("```marked")[1].split("```")[0]
    out = {}
    for ln in blk.splitlines():
        if ":" not in ln:
            continue
        lab, t = ln.split(":", 1)
        d = lab.split()[0]
        out.setdefault(f"DLI.31.{d}.1", []).append(t.strip())
    return {k: " ".join(v) for k, v in out.items()}
