"""Adapter for docs/_replay.py: Fritz Salmen -> Franziska Braun postcard (Catalogue #7179)."""
import gzip
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            code, val = line.split("\t", 1)
            key[code.strip()] = val.strip()
    return key


def _load_lex():
    lex = {w: 500 for w in ("franz", "liebe", "deine", "karte", "ist", "ganz", "gut", "aber", "sie", "doch",
                            "nicht", "sondern", "nur", "reizend", "das", "genugt", "heute", "komme", "ich",
                            "morgen", "horst", "du", "uiele", "kusse", "fritz")}
    p = os.path.join(REPO, "lang", "lexicons", "de.json.gz")
    if os.path.isfile(p):
        with gzip.open(p, "rt", encoding="utf-8") as fh:
            for k, v in json.load(fh).items():
                if v > lex.get(k, 0):
                    lex[k] = v
    return lex


def _fold(s):
    return (s.replace("ä", "a").replace("ö", "o").replace("ü", "u")
             .replace("j", "i").replace("v", "u"))


def _atoms(raw):
    out = []
    for ch in raw:
        if ch == "\u0308" and out:
            out[-1] += ch
        elif ch.isdigit():
            out.append(ch)
    return out


def _segment(raw, key, lex):
    atoms = _atoms(raw)
    n = len(atoms)
    paths = []

    def dfs(i, cur):
        if i == n:
            paths.append(cur[:])
            return
        for L in (2, 1):
            if i + L <= n:
                tok = "".join(atoms[i:i + L])
                if tok in key:
                    cur.append(tok)
                    dfs(i + L, cur)
                    cur.pop()

    dfs(0, [])
    if not paths:
        return [("?", None)]

    def score(toks):
        dec = _fold("".join(key[t] for t in toks))
        return (1 if dec in lex else 0, lex.get(dec, 0), -len(toks), dec)

    best = max(paths, key=score)
    return [(t, key[t]) for t in best]


def mechanical():
    key = _load_key()
    lex = _load_lex()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                lbl, rest = line.split(":", 1)
                words = [_segment(g, key, lex) for g in rest.strip().split()]
                out.append((lbl.strip(), words))
    return out


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = m.group(2).strip()
    return out
