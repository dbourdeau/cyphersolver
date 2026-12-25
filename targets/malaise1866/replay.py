"""Vigenere, key word and alphabet from key.tsv. The dot takes one key letter and stays open ([.]). Run: python replay.py [--write]"""
import csv, sys
from pathlib import Path
H = Path(__file__).resolve().parent
K = {r["item"]: r["value"] for r in csv.DictReader((H / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t")}
A, W = K["alphabet"], K["keyword"].lower()
i, out = 0, []
for line in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if line.startswith("#"): continue
    for word in line.split():
        s = ""
        for ch in word:
            s += "[.]" if ch == "." else A[(A.index(ch) - A.index(W[i % len(W)])) % len(A)]
            i += 1
        out.append(s)
print(" ".join(out))
if "--write" in sys.argv: (H / "decryption.txt").write_text(" ".join(out) + "\n", encoding="utf-8")
