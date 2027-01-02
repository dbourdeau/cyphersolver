"""Adapter for docs/_replay.py: key_A.tsv on the signs of f. 85 and key_B.tsv on those of f. 87 (Alex4DB, issue
#6130), passage by passage, against the cipher passages ("> ") of reading.txt; key_C.tsv on the letters of 26 and 28 April
(C ff. 132, 135 and D f. 138, issue #6138) against reading_C.txt and reading_D.txt. Nulls are left out.
python replay.py prints the word count of counts.tsv.
"""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key_A.tsv, key_B.tsv, key_C.tsv", "transcription": "transcription.txt, transcription_C.txt, transcription_D.txt",
           "reading": "reading.txt, reading_C.txt, reading_D.txt"}
LETTERS = {"A": "f. 85", "B": "f. 87"}


def later(doc):
    """(sign, value) of letter C or D, with key_C.tsv"""
    rows = [l.split("\t") for l in (H / "key_C.tsv").read_text(encoding="utf-8").splitlines() if l.count("\t") == 2]
    k, out = {r[0]: r[1] for r in rows if r[0] != "sign"}, []
    for l in (H / f"transcription_{doc}.txt").read_text(encoding="utf-8").splitlines():
        if "\t" in l:
            s = l.split("\t", 1)[1].replace("/ven[im ?]/", "/venim/")
            for t in re.sub(r"\([^()]*\)|\[[^\]]*\]", " ", s).split():
                t = t[1:-1] if len(t) > 2 and t[0] == t[-1] == "/" else t
                if k[t] not in ("null", "?"):
                    out.append((t, k[t]))
    return out


def later_text(doc):
    return " ".join(re.findall(r"(?m)^> (.*)$", (H / f"reading_{doc}.txt").read_text(encoding="utf-8")))


def key(letter):
    rows = [l.split("\t") for l in (H / f"key_{letter}.tsv").read_text(encoding="utf-8").splitlines() if "\t" in l]
    return {r[0].replace("/T", "/t"): r[1] for r in rows if r[0] != "sign"}  # /Totum/ = /totum/


def signs(letter):
    """The sign list of one letter, cut where the clear text stands: one list for each cipher passage."""
    t = ""
    for l in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if l.startswith(LETTERS[letter]):
            t += " " + l.split("\t", 1)[1]
    out = [p.split() for p in re.sub(r"\[(cut|blot)\]", "", t).replace("/T", "/t").split("(clear)")]
    return [p for p in out if p]


def passages(letter):
    t = (H / "reading.txt").read_text(encoding="utf-8")
    a, b = t.split("#### B. To Brulart")
    return re.findall(r"(?m)^> (.*)$", a if letter == "A" else b)


def mechanical():
    out = []
    for n in LETTERS:
        k = key(n)
        out += [(f"{n} {i:02d}", [[(t, k[t]) for t in p if k[t] != "null"]]) for i, p in enumerate(signs(n), 1)]
    return out + [(d, [later(d)]) for d in "CD"]


def reading():
    def lost(t):  # the two line ends lost in the binding have no signs
        return t.replace("[er qu'il]", " [..]").replace("[r rien]", " [..]")

    out = {f"{n} {i:02d}": lost(t) for n in LETTERS for i, t in enumerate(passages(n), 1)}
    return out | {d: re.sub(r"\[\?(\w)", r"[\1", later_text(d)) for d in "CD"}


def count(text):
    """Words split at spaces and apostrophes; a word with any part in [ ] is a hole."""
    n = holes = depth = 0
    for w in re.split(r"[\s'’]+", text):
        if re.search(r"\w", w) or ".." in w or "…" in w:
            n += 1
            holes += depth > 0 or "[" in w or "]" in w
        depth += w.count("[") - w.count("]")
    return n, holes


if __name__ == "__main__":
    for n in LETTERS:
        print(n, "signs", sum(map(len, signs(n))), "passages", len(signs(n)), len(passages(n)), "words, holes", *count(" ".join(passages(n))))
    for d in "CD":
        print(d, "values", len(later(d)), "words, holes", *count(later_text(d)))
