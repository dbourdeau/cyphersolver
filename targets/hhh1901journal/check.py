#!/usr/bin/env python3
"""Deterministic decoder for targets/hhh1901journal (word-reversed Caesar +1)."""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = json.loads((HERE / "key.json").read_text(encoding="utf-8"))["key"]

def decode_word(w: str) -> str:
    rev = w[::-1]
    out = []
    for ch in rev:
        lo = ch.lower()
        if lo in KEY:
            r = KEY[lo]
            out.append(r.upper() if ch.isupper() else r)
        else:
            out.append(ch)
    return "".join(out)

def decode(ct: str) -> str:
    parts = re.split(r"(\{[^}]*\})", ct)
    res = []
    for p in parts:
        if p.startswith("{") and p.endswith("}"):
            res.append(p)
        else:
            res.append(re.sub(r"[A-Za-z]+", lambda m: decode_word(m.group(0)), p))
    return "".join(res)

def rows(fname: str):
    out = []
    for line in (HERE / fname).read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        doc_id, text = line.split("\t", 1)
        out.append((doc_id, text))
    return out

def run():
    return [(doc_id, decode(ct)) for doc_id, ct in rows("transcription.txt")]

if __name__ == "__main__":
    out = "# Straight output of key.json over transcription.txt, nothing corrected. {} = in clear.\n"
    out += "".join(f"{a}\t{b}\n" for a, b in run())
    print(out, end="")
    dec = (HERE / "decryption.txt").read_text(encoding="utf-8")
    assert out == dec, "decryption.txt differs!"
    print("decryption.txt agrees")
