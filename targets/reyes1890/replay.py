"""Adapter for docs/_replay.py: reyes1890 (CEHM-Carso DLI-1 #10749, #10745, #10751, #10752 and DLI-1.7.3788)."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
DOCS = ("10749", "10745", "10751", "10752", "3788")   # 3788 is DLI-1.7.3788, not a catalogue number
SOURCES = {
    "key": "key.tsv",
    "transcription": ", ".join(f"transcription_{d}.txt" for d in DOCS),
    "reading": ", ".join(f"reading_{d}.md" for d in DOCS),
}
POLYPHONY = {}


def _id(d):
    return "dli-1-7-3788" if d == "3788" else f"cat_{d}"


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
        out.append((_id(d), words))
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
        out[_id(d)] = " ".join(parts)
    return out
