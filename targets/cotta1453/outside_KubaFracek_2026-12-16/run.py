"""Decode eleven Milanese slips of about 1453 with two key sheets of ms. Albertoni 97.

Ten are in Pietro Cotta's key (f. 48r), one, R5445, in Johannes Bonus's (f. 47r).
signs_r*.txt and the key tables are our own readings of the DECODE images; no
image is needed here and none is stored in the repository.
"""
import argparse
from collections import Counter
import csv
from difflib import SequenceMatcher
from pathlib import Path
import random
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = ROOT / "data/processed/cotta_reading.tsv"
RECORDS = "5443 5499 5437 5444 5467 5507 5496 5497 5498 5495 5445".split()


def read_key(record):
    name = "key_r5445.tsv" if record == "5445" else "key.tsv"
    with open(HERE / name, encoding="utf8") as f:
        return {r["sign"]: r["value"] for r in csv.DictReader(f, delimiter="\t", quoting=3)}


def read_signs(record):
    """Map a row number to its tokens; {..} is clear text, [..] a gap or blot."""
    rows = {}
    for s in (HERE / f"signs_r{record}.txt").read_text(encoding="utf8").splitlines():
        if s and s[0] != "#":
            n, rest = s.split(" ", 1)
            rows[n] = re.findall(r"\{[^}]*\}|\[[^\]]*\]|\S+", rest)
    return rows


def decode(record, key=None):
    """One dict a sign: row, sign, value ('' for a null or gap), kind."""
    key, out = key or read_key(record), []
    for n, tokens in read_signs(record).items():
        for t in tokens:
            if t[0] == "{":
                out.append(dict(row=n, sign="", value=t, kind="clear"))
                continue
            if t[0] == "[":
                out.append(dict(row=n, sign=t, value="", kind="gap"))
                continue
            doubt, null = t.endswith("?"), t.endswith("!")
            s = t.strip("<>").rstrip("?!")
            value = "-" if null else key[s]
            kind = "null" if value == "-" else "doubtful" if doubt else "sign"
            out.append(dict(row=n, sign=t, value="" if value == "-" else value, kind=kind))
    return out


def letters(text):
    """Bare letters: no clear text, no editorial additions, v written u."""
    text = re.sub(r"\{[^}]*\}", "", text)
    text = re.sub(r"\[[^\]<]*<([^\]]*)\]", r"\1", text)     # [a<o]: a for the cipher's o
    text = re.sub(r"\[[^\]]*\]", "", text)
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in text if c.isascii() and c.isalpha()).replace("v", "u")


def cipher_text(records):
    return "".join(letters(r["value"]) for r in records if r["kind"] != "clear")


def read_edition():
    return dict(s.split(" ", 1) for s in (HERE / "edition.txt").read_text(encoding="utf8").splitlines())


def departures(edition):
    """Rows where the edition is not the key's output."""
    bad = []
    for rec in RECORDS:
        records = decode(rec)
        for n in dict.fromkeys(r["row"] for r in records):
            ours = cipher_text([r for r in records if r["row"] == n])
            if ours != letters(edition.get(f"{rec}.{n}", "")):
                bad.append((f"{rec}.{n}", ours, letters(edition.get(f"{rec}.{n}", ""))))
    return bad


def likeness(a, b, key):
    return SequenceMatcher(None, *(cipher_text(decode(r, key)) for r in (a, b)), autojunk=False).ratio()


def control(a, b, trials=200, seed=27):
    """Likeness of two copies under the key, and under keys with shuffled letter values.

    The two copies choose homophones afresh, so the test uses no language model.
    """
    key, rng = read_key(a), random.Random(seed)
    signs = [s for s, v in key.items() if v.isalpha() and len(v) <= 2 and v.islower()]
    shuffled = []
    for _ in range(trials):
        values = [key[s] for s in signs]
        rng.shuffle(values)
        shuffled.append(likeness(a, b, {**key, **dict(zip(signs, values))}))
    return likeness(a, b, key), max(shuffled)


def table():
    rows = ["record\trow\tsign\tvalue\tkind"]
    for rec in RECORDS:
        rows += ["\t".join((rec, r["row"], r["sign"], r["value"], r["kind"])) for r in decode(rec)]
    return "\n".join(rows) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()
    edition = read_edition()
    for n, text in edition.items():
        print(n, text)
    bad = departures(edition)
    for row in bad:
        print(*row, sep="\n  ")
    if bad:
        raise ValueError(f"Edition departs from the decode in {len(bad)} rows")
    for rec in RECORDS:
        print(rec, dict(Counter(r["kind"] for r in decode(rec))))
    if args.control:
        for pair in (("5443", "5499"), ("5496", "5497")):
            print(*pair, "key %.3f, best of 200 shuffled keys %.3f" % control(*pair))
    if args.write:
        OUT.write_text(table(), encoding="utf8", newline="\n")
    elif OUT.read_text(encoding="utf8") != table():
        raise ValueError("Saved table differs")


if __name__ == "__main__":
    main()
