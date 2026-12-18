"""Decode transcription.txt with key.tsv; write decryption.txt. Run: python3 decode.py"""
from pathlib import Path
H = Path(__file__).resolve().parent
K = {l.split("\t")[0]: l.split("\t")[1] for l in (H / "key.tsv").read_text().splitlines()[1:] if l.strip()}
out = ["# decryption of transcription.txt with key.tsv (number groups only); [ ] = code group for a word"]
for l in (H / "transcription.txt").read_text().splitlines():
    if l.startswith("#") or not l.strip():
        continue
    lab, rest = l.split(":", 1)
    groups = rest.split("|")[0].split()
    out.append(f"{lab}: " + "".join(K.get(g, "#") for g in groups))
(H / "decryption.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
