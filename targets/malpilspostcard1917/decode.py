"""Apply key.tsv to transcription.txt and count the words of reading.txt that the key gives exactly. Standard library only.

    python decode.py            writes decryption.txt
    python decode.py --check    compares it, and checks reading.txt against it word by word"""
import pathlib
import re
import sys
import unicodedata

H = pathlib.Path(__file__).resolve().parent
KEY = {r[0]: r[1] for r in (l.split("\t") for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:])}


def rows(name):
    return [l for l in (H / name).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def words():
    """Cipher words in order; a word that runs over the end of a line is joined."""
    out, joined = [], False
    for row in rows("transcription.txt"):
        for w in row.split("\t")[1].split(" / "):
            signs = w.split()
            more = signs[-1] == "~"
            signs = signs[:-1] if more else signs
            if joined:
                out[-1] += signs
            else:
                out.append(signs)
            joined = more
    return out


def decryption():
    out = []
    for row in rows("transcription.txt"):
        n, text = row.split("\t")
        out.append(n + "\t" + " ".join("".join({"?": "?", "~": "-"}.get(s, KEY.get(s)) for s in w.split()) for w in text.split(" / ")))
    return "# Output of key.tsv, not corrected, line by line. ? = a sign that cannot be named; - = the word runs on.\n\n" + "\n".join(out) + "\n"


def fold(s):
    """Lower case, without the strokes over long vowels: the cipher letters do not carry them."""
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalpha())


def reading():
    return " ".join(rows("reading.txt")).split()


def count():
    """A reading word with [ ] is a hole. Every other word must be exactly what the key gives."""
    cipher, text, exact, holes = words(), reading(), [], []
    if len(cipher) != len(text):
        sys.exit(f"{len(cipher)} cipher words, {len(text)} words in reading.txt")
    for signs, w in zip(cipher, text):
        out = "".join(KEY.get(s, "?") for s in signs)
        if "[" in w:
            holes.append((w, out))
        elif fold(w) == fold(out) and "?" not in out:
            exact.append(w)
        else:
            sys.exit(f"reading.txt departs from the key output without a mark: {w} / {out}")
    return exact, holes


if __name__ == "__main__":
    if "--check" not in sys.argv:
        with open(H / "decryption.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(decryption())
    same = (H / "decryption.txt").read_text(encoding="utf-8") == decryption()
    exact, holes = count()
    n = len(exact) + len(holes)
    print("decryption.txt", "same" if same else "DIFFERS")
    print(f"{n} cipher words; {len(exact)} exact ({len(exact) / n:.4f}); not counted: " + ", ".join(f"{w} (key: {o})" for w, o in holes))
    sys.exit(not same)
