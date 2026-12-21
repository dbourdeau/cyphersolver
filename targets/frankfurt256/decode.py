"""Decode transcription.txt with the f. 54v table (key.md) and the keyword אליעזר; writes decryption.txt.
Run: python3 decode.py"""
from pathlib import Path
H = Path(__file__).resolve().parent
H1, H2 = list("אבגדהוזחטיכ"), list("למנסעפצקרשת")
FOLD = {"ך": "כ", "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ"}
ROWS = {"אב": 0, "גד": 6, "הו": 10, "זח": 5, "טי": 9, "כל": 4, "מנ": 8, "סע": 3, "פצ": 2, "קר": 7, "שת": 1}
KEY = "אליעזר"

def shift(k):
    return next(s for lab, s in ROWS.items() if k in lab)

def decode(words):
    out, i = [], 0
    for w in words:
        d = ""
        for c in w:
            c = FOLD.get(c, c); s = shift(KEY[i % 6]); i += 1
            d += H2[(H1.index(c) + s) % 11] if c in H1 else H1[(H2.index(c) - s) % 11]
        out.append(d)
    return out

if __name__ == "__main__":
    lines = ["# decryption of transcription.txt with key.md (keyword אליעזר from the start of each note)"]
    for l in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if l.startswith("block"):
            lab, rest = l.split(":", 1)
            lines.append(f"{lab}: " + " ".join(decode(rest.split("|")[0].split())))
    (H / "decryption.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
