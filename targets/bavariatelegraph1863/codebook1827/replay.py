"""Look up every group of transcription/*.txt in key_book.tsv. Blank numbers come out as [blank], numbers outside the book as [not in book].
Run: python replay.py [--write]   (--write rewrites decryption/*.txt)"""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = {}
for l in (H / "key_book.tsv").read_text(encoding="utf-8").splitlines():
    if l[:4].isdigit():
        n, v = l.split("\t")[:2]; KEY[n] = v or "[blank]"
total = 0
for f in sorted((H / "transcription").glob("*.txt")):
    out = []
    for l in f.read_text(encoding="utf-8").splitlines():
        if l.startswith("#"): continue
        cells = re.findall(r'"[^"]*"|\S+', l)
        total += sum(c.isdigit() for c in cells)
        out.append(" | ".join(f"{c} {KEY.get(c, '[not in book]')}" if c.isdigit() else c for c in cells))
    if "--write" in sys.argv:
        (H / "decryption").mkdir(exist_ok=True); (H / "decryption" / f.name).write_text("\n".join(out) + "\n", encoding="utf-8")
    else: print(f.stem); print("\n".join(out))
print(total, "groups")
