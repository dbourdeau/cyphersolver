"""Look up every group of transcription.txt in key.tsv. Raised endings are given in round brackets; ? = not in the key (nulls included).
Run: python replay.py [--write]"""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = dict(l.split("\t") for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines() if "\t" in l and not l.startswith("#"))
def one(x):
    m = re.fullmatch(r"([^()]+)(?:\((.*)\))?", x); v = KEY.get(m[1])
    if v is None: v = "" if m[1][0] in "25690" and m[1].isdigit() else "[" + m[1] + "]"
    return v + (f"({KEY.get(m[2], m[2])})" if m[2] else "")
out = []
for l in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("#") or not l.strip(): continue
    letter, ref, g = l.split("\t")
    out.append(f"{letter}\t{ref}\t" + " ".join("".join(one(x) for x in w.split()) for w in g.split(" · ")))
if "--write" in sys.argv: (H / "decryption.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
else: print("\n".join(out))
