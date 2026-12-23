#!/usr/bin/env python3
"""Adapter for docs/_replay.py: applies key.tsv to the 34 joined cipher words of transcription.txt
against the 34 ⟦...⟧ cipher words of reading.md (Catalogue #11882).
Joins line-wrapped cipher words ending with '-' in transcription.txt (ferdinand1619 convention).
Zero word-specific string replacements; pure 1-to-1 Greek-to-ASCII transliteration (no j/v).
"""
import os
import re
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

GR_TO_ASCII = {
    "α": "a", "β": "b", "γ": "g", "δ": "d", "ε": "e", "ζ": "z", "η": "h", "θ": "q",
    "ι": "i", "κ": "k", "λ": "l", "μ": "m", "ν": "n", "ξ": "x", "ο": "o", "π": "p",
    "ρ": "r", "σ": "s", "ς": "s", "τ": "t", "υ": "u", "φ": "f", "χ": "c", "ψ": "y", "ω": "w",
}


def _to_ascii(s):
    s = unicodedata.normalize("NFD", s.lower())
    out = []
    for ch in s:
        if unicodedata.category(ch) == "Mn":
            continue
        if ch in GR_TO_ASCII:
            out.append(GR_TO_ASCII[ch])
        elif ch in ("#", "[", "]"):
            out.append(ch)
    return "".join(out)


def _load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("token\t"):
                continue
            tok, gr, asc, st, _ = line.split("\t")
            if asc == "?":
                key[tok] = None
            elif asc == "-":
                key[tok] = ""
            else:
                key[tok] = asc
    return key


def mechanical():
    """Yield ONLY the 34 joined cipher words (excluding {...} clear Greek words and PI3 stops)."""
    key = _load_key()
    words = []
    carry = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            _, rest = line.split(": ", 1)
            for grp in rest.split("|"):
                grp = grp.strip()
                if not grp or grp.startswith("{"):
                    continue
                wrap = grp.endswith(" -")
                core = grp[:-2].strip() if wrap else grp
                toks = core.split()
                if toks == ["PI3"]:
                    continue
                units = [(t, key.get(t)) for t in toks]
                if carry:
                    units = carry + units
                    carry = []
                if wrap:
                    carry = units
                elif units:
                    words.append(units)
    if carry:
        words.append(carry)
    return [("11882", words)]


def reading():
    """Extract ONLY the 34 ⟦...⟧ cipher words from reading.md (joining line-wrap hyphens generically)."""
    raw = open(os.path.join(HERE, "reading.md"), encoding="utf-8").read()
    lines = [l.strip() for l in raw.splitlines() if l.strip() and not l.strip().startswith("<!--")]
    text = "\n".join(lines)
    text = re.sub(r"-\s*\n\s*", "", text)
    spans = re.findall(r"⟦([^⟧]+)⟧", text)
    words = []
    for sp in spans:
        sp = re.sub(r"\{\+([^}]+)\}", r"[\1]", sp)
        sp = re.sub(r"\[\.+\]", "###", sp)
        asc = _to_ascii(sp)
        if asc:
            words.append(asc)
    return {"11882": " ".join(words)}
