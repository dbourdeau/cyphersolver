"""Adapter for docs/_replay.py: felicista1922 (CEHM-Carso DCXXI.4 #10771, #10772, #10770)."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
DOCS = ("10771", "10772", "10770")
SOURCES = {
    "key": "key.tsv",
    "transcription": ", ".join(f"transcription_{d}.txt" for d in DOCS),
    "reading": ", ".join(f"reading_{d}.md" for d in DOCS),
}
POLYPHONY = {}

def _key():
    k = {}
    for ln in open(os.path.join(HERE, "key.tsv"), encoding="utf-8"):
        if ln.startswith("#") or ln.startswith("code\t") or not ln.strip():
            continue
        c, p = ln.rstrip("\n").split("\t")[:2]
        k[c] = p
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
        out.append((f"cat_{d}", words))
    return out

def reading():
    out = {}
    for d in DOCS:
        s = open(os.path.join(HERE, f"reading_{d}.md"), encoding="utf-8").read()
        blk = s.split("```marked")[1].split("```")[0]
        parts = []
        for ln in blk.splitlines():
            if ":" not in ln:
                continue
            t = ln.split(":", 1)[1].strip()
            t = re.sub(r"\{[^}/]*/([^}]*)\}", r"[\1]", t)
            parts.append(t)
        out[f"cat_{d}"] = " ".join(parts)
    return out
