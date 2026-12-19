"""Decode transcription_f28r_pass2.txt with key.json and write decryption_f28r_pass2.txt.
'?' alone = sign not read (#); b/p share B and the reading takes the letter the word needs.
Run: python3 decode_f28r_pass2.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
KEY = json.loads((HERE / "key.json").read_text())["key"]

def letter(t):
    t = t.rstrip("?")
    if t == "" or t not in KEY:
        return "#"
    return KEY[t].split(" ")[0]

def lines():
    for l in (HERE / "transcription_f28r_pass2.txt").read_text().splitlines():
        if not l or l.startswith("#"):
            continue
        lab, rest = l.split(":", 1)
        yield lab, ["".join(letter(t) for t in w.split()) for w in rest.split("|")]

if __name__ == "__main__":
    out = ["# letter-by-letter decryption of transcription_f28r_pass2.txt with key.json; '#' = not read; B is written b (b/p one sign)"]
    out += [f"{lab}: {' '.join(ws)}" for lab, ws in lines()]
    (HERE / "decryption_f28r_pass2.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out))
