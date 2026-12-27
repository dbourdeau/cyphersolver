"""Decipher the telegram with the square and key word kept in the same file (standard library only).

The square is a Vigenere square on the alphabet GONZALESBCDFHIJKMPQRTUVWXY. The key word starts again at
every group. --check compares the result with decryption.txt and repeats the archive's own worksheet.
"""
import re, sys
from pathlib import Path

HERE = Path(__file__).parent
SQUARE = "GONZALESBCDFHIJKMPQRTUVWXY"
KEY = "KIOSO"
IX = {c: i for i, c in enumerate(SQUARE)}


def decipher(group, key=KEY):
    return "".join(SQUARE[(IX[c] - IX[key[i % len(key)]]) % 26] for i, c in enumerate(group))


def encipher(text, key):
    return "".join(SQUARE[(IX[c] + IX[key[i % len(key)]]) % 26] for i, c in enumerate(text))


def main():
    out = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        out.append(" ".join(g if g.startswith("[") else decipher(g) for g in line.split()))
    text = "\n".join(out) + "\n"
    if "--check" in sys.argv:
        kept = "\n".join(l for l in (HERE / "decryption.txt").read_text(encoding="utf-8").splitlines() if not l.startswith("#")) + "\n"
        n = len(re.sub(r"\[.*?\]|\s", "", text))
        print("decryption.txt matches:", kept == text, "|", n, "letters")
        sheet = encipher("SOLEDADGONZALEZ", "DUBLO") == "PVIFFJLBEZIYIFA"
        print("the archive's worksheet (leaf 170) repeats:", sheet)
        return 0 if kept == text and sheet else 1
    print(text, end="")


if __name__ == "__main__":
    sys.exit(main())
