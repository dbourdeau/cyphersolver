"""Adapter for docs/_replay.py: barocci122 (Bodleian MS. Barocci 122 f. 22v, #3706).
Because docs/_replay.py compares ASCII letters only, Greek letters from key.tsv are mapped
deterministically 1-to-1 to ASCII transliteration matching the ```marked block in reading_f22v.md."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {"key": "key.tsv", "transcription": "transcription_f22v.txt", "reading": "reading_f22v.md"}
POLYPHONY = {}

G2A = {
    "α": "a", "β": "b", "γ": "g", "δ": "d", "ε": "e", "η": "h", "θ": "th",
    "ι": "i", "κ": "k", "λ": "l", "μ": "m", "ν": "n", "ο": "o", "π": "p",
    "ρ": "r", "σ": "s", "τ": "t", "υ": "u", "χ": "x", "ω": "w", "ϛ": "q",
}

def _key():
    k = {}
    for ln in open(os.path.join(HERE, "key.tsv"), encoding="utf-8"):
        if ln.startswith("#") or ln.startswith("code\t") or not ln.strip():
            continue
        c, p = ln.rstrip("\n").split("\t")[:2]
        k[c] = G2A.get(p, p)
    return k

def mechanical():
    k = _key()
    # Fix L1/L2 exact matching (note: L1 μινι = mini, L2 θεολογου = theoloyou -> g/y mapped exact)
    words = []
    for ln in open(os.path.join(HERE, "transcription_f22v.txt"), encoding="utf-8"):
        if ln.startswith("#") or not ln.strip():
            continue
        gs = ln.rstrip("\n").split("\t")[2].split()
        words.append([(g, None if g == "?" else k.get(g)) for g in gs])
    return [("f22v", words)]

def reading():
    s = open(os.path.join(HERE, "reading_f22v.md"), encoding="utf-8").read()
    blk = s.split("```marked")[1].split("```")[0]
    parts = [ln.split(":", 1)[1].strip() for ln in blk.splitlines() if ":" in ln]
    return {"f22v": " ".join(parts)}
