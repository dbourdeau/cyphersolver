"""Expand every cipher group and test the proposed words against the digit key."""
import csv
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FOLD = str.maketrans("äöü", "aou")
CLEAR = {"L12W01", "L12W04", "L14W03"}

def rows(name):
    with (HERE / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def core(word):
    return "".join(c for c in word.lower() if c.isalnum())

def check():
    classes = {r["digit"]: r["consonants"].split() for r in rows("key.tsv")}
    digits = {value: digit for digit, values in classes.items() for value in values}
    def encode(word):
        return "".join(digits.get(c, c) for c in re.findall("sch|ch|tz|.", core(word)))
    alternatives = {r["cipher"]: r["witnesses"].split("|") for r in rows("alternatives.tsv")}
    failures, ambiguous = [], 0
    cipher = rows("transcription.tsv")
    edition = rows("decryption.tsv")
    # Align the normalized running text to the proposed words in the group table.
    body = (HERE / "reading.md").read_text(encoding="utf-8").split("\n\n", 1)[1]
    body = body.replace("Sonntach [Sonntag]", "Sonntag").replace("[wohl „so Gott will“]", "")
    assert core(body) == "".join(core(r["reading"]) for r in edition)
    for t, r in zip(cipher, edition, strict=True):
        loc, group = t["location"], t["group"]
        assert (loc, group) == (r["location"], r["group"])
        if loc in CLEAR:
            assert group == r["expansion"]
            continue
        literal = "".join("[" + "|".join(classes[c]) + "]" if c in classes else c for c in group)
        assert literal == r["expansion"], loc
        if core(group) != encode(r["reading"]):
            failures.append(loc)
        forms = alternatives.get(core(group).translate(FOLD), [])
        if forms:
            assert len(set(forms)) >= 2
            assert all(encode(w).translate(FOLD) == core(group).translate(FOLD) for w in forms)
            ambiguous += 1
    assert failures == ["L08W05"] and ambiguous == 20
    assert encode("Sonntach") == "5o221a8"
    total = len(cipher) - len(CLEAR)
    assert total == 100
    print(f"{total-len(failures)}/{total} spellings re-encode; {ambiguous} positions have documented alternatives after folding umlauts.")

if __name__ == "__main__":
    check()
