"""Count the cipher words of this telegram by RULE.md. Run: python3 count_words.py

words.tsv: n, word (with the pencil's or the modern spelling), units (pairs of the cipher word), pencil
(the word as the verbatim block of NOTES.md has it, "-" if not whole), second (groups of the second
reception quoted in NOTES.md, already cut into pairs, "-" if none), key (1 = exact in docs/_replay.py).
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
KEY = {}
for ln in (HERE.parent / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    p = ln.split("\t")
    KEY[p[0]] = p[1]


def letters(pairs):
    return [KEY.get(p, "?") for p in pairs]


def agrees(pairs, word):
    """Same length, and each pair with a value gives the letter of the word."""
    got = letters(pairs)
    return len(got) == len(word) and all(g in ("?", w) for g, w in zip(got, word))


rows = [ln.split("\t") for ln in (HERE / "words.tsv").read_text(encoding="utf-8").splitlines()[1:]]

# the pairs of words.tsv must be the whole mechanical output, stops left out
mech = (HERE.parent / "decryption.txt").read_text(encoding="utf-8").split()
mech = [m for m in mech if m != "."]
ours = [KEY.get(p, "[%s]" % p) for r in rows for p in r[2].split()]
assert ours == mech, "words.tsv does not rebuild decryption.txt"

tot = {"A": 0, "B": 0, "C": 0}
out = ["n\tword\tkey output\tpencil\tA key alone\tB strict\tC not claimed\twhy"]
for n, word, units, pencil, second, key in rows:
    w = word.lower()
    pairs = units.split()
    a = key == "1"
    whole = pencil.lower() == w
    why = "key"
    b = c = a
    if not a:
        c = whole
        if not whole:
            why = "pencil does not give the whole word"
        elif agrees(pairs, w):
            b, why = True, "pencil; the key agrees where it has a value"
        elif second != "-" and "".join(letters(second.split())) == w:
            b, why = True, "pencil; the second reception spells it with the key"
        else:
            why = "pencil gives it, the key contradicts it on our copy"
    for k, v in zip("ABC", (a, b, c)):
        tot[k] += v
    out.append("\t".join([n, word, "".join(KEY.get(p, "[%s]" % p) for p in pairs), pencil,
                          *("read" if v else "hole" for v in (a, b, c)), why]))
N = len(rows)
for k, name in (("A", "key alone"), ("B", "strict, with the pencil"), ("C", "without condition 3, not claimed")):
    out.append(f"# {k} {name}: {tot[k]} of {N} ({100 * tot[k] / N:.1f}%), {N - tot[k]} holes")
text = "\n".join(out) + "\n"
(HERE / "count.tsv").write_text(text, encoding="utf-8", newline="\n")
print(text)
