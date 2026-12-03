#!/usr/bin/env python3
"""Deterministic decoder for targets/voikov1921b/ applying targets/voikov1921/keyA3.json (0 free key parameters) at gap = 130."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def decode_rows() -> list[str]:
    cfg = json.loads((HERE / "keyA3_gap130.json").read_text(encoding="utf-8"))
    b1 = re.sub(r"\s+", "", (HERE / "msgB1.txt").read_text(encoding="utf-8")).lower()
    b2 = re.sub(r"\s+", "", (HERE / "msgB2.txt").read_text(encoding="utf-8")).lower()
    s = b1 + ("?" * cfg["interference_gap"]) + b2
    order = cfg["order"]
    n, w = len(s), len(order)
    h, r = divmod(n, w)
    lens = [h + (1 if c < r else 0) for c in range(w)]
    cols = [""] * w
    pos = 0
    for k in order:
        cols[k] = s[pos : pos + lens[k]]
        pos += lens[k]
    return ["".join(cols[c][row] for c in range(w) if row < len(cols[c])) for row in range(h + (1 if r > 0 else 0))]


if __name__ == "__main__":
    txt = "\n".join(decode_rows()) + "\n"
    if "--check" in sys.argv:
        assert (HERE / "decryption.txt").read_text(encoding="utf-8") == txt, "decryption.txt mismatch"
    else:
        (HERE / "decryption.txt").write_text(txt, encoding="utf-8")
        print(f"Wrote decryption.txt ({len(txt.splitlines())} rows)")
