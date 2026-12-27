"""Apply key.tsv to transcription.txt and compare with the reading, letter by letter (standard library only).

D is Q before P (= U) and S elsewhere. --check compares the output with decryption.txt and counts the words
that the key gives without a change.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
WANTED = "QUEDIA PASARA USTED PORAQUI SABERLO GRAL HURTADO".split()


def rows(name):
    return [l.split("\t") for l in (HERE / name).read_text(encoding="utf-8").splitlines() if l and l[0] != "#"]


KEY = {}
for c, p in rows("key.tsv"):
    KEY.setdefault(c, []).append(p)


def decipher(group):
    out = ""
    for i, c in enumerate(group):
        out += ("Q" if group[i + 1:i + 2] == "P" else "S") if c == "D" else KEY[c][0]
    return out


def main():
    text = "".join(n + "\t" + " ".join(map(decipher, g.split())) + "\n" for n, g in rows("transcription.txt"))
    if "--check" not in sys.argv:
        print(text, end="")
        return 0
    kept = "".join("\t".join(r) + "\n" for r in rows("decryption.txt"))
    got = " ".join(r.split("\t")[1] for r in text.splitlines()).split()
    letters = sum(map(len, got))
    wrong = [(g, w) for g, w in zip(got, WANTED) if g != w]
    bad = sum(a != b for g, w in wrong for a, b in zip(g, w))
    print("decryption.txt matches:", kept == text)
    print(f"{len(got) - len(wrong)} of {len(got)} cipher groups and {letters - bad} of {letters} letters straight from the key; changed: {wrong}")
    return 0 if kept == text and len(wrong) == 2 and bad == 2 else 1


if __name__ == "__main__":
    sys.exit(main())
