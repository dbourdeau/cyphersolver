#!/usr/bin/env python3
"""Mechanical replay adapter for docs/_replay.py."""
import os, re

DIVIDED = True
HERE = os.path.dirname(os.path.abspath(__file__))

def load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2:
                key[parts[0].strip()] = parts[1].strip()
    return key

def mechanical():
    key = load_key()
    out = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            m = re.match(r"^(L\d+):\s*(.+)$", line)
            if not m:
                continue
            label, body = m.group(1), m.group(2)
            words = []
            for grp in re.split(r"\s{2,}|\s*/\s*", body.strip()):
                toks = [t for t in grp.strip().split() if t]
                if toks:
                    words.append([(t, key.get(t, "?")) for t in toks])
            out.append((label, words))
    return out

def reading():
    res = {}
    with open(os.path.join(HERE, "reading.md"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^#\s*@(L\d+):\s*(.+)$", line.strip())
            if m:
                res[m.group(1)] = m.group(2).strip()
    return res

if __name__ == "__main__":
    for label, words in mechanical():
        dec = " ".join("".join(v for _, v in w) for w in words)
        print(f"{label}: {dec}")
