#!/usr/bin/env python3
"""key_count.tsv applied group by group to transcription_cipher.txt; nothing edited, [n] = code without a value."""
import re
from pathlib import Path
H = Path(__file__).resolve().parent
key = {l.split("\t")[0]: l.split("\t")[1] for l in open(H / "key_count.tsv", encoding="utf-8") if not l.startswith(("#", "code\t"))}
FR = re.compile(r"p(178H|179|180|207H|208|209)")
out = ["# Unedited output of key_count.tsv on ../transcription_cipher.txt (Swedish letters; the French enclosures are left out).",
       "# Groups separated by a middle dot; [n] = code without a value; clear words are not in the transcription. Written by decrypt.py."]
n = v = 0
for l in open(H.parent / "transcription_cipher.txt", encoding="utf-8"):
    if l.startswith("#") or ":" not in l or FR.match(l):
        continue
    a, b = l.rstrip("\n").split(": ", 1)
    g = b.split()
    n += len(g); v += sum(c in key for c in g)
    out.append(a + ": " + "·".join(key.get(c, f"[{c}]") for c in g))
(H / "decryption.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"{v} of {n} Swedish groups have a value ({v / n:.3f})")
