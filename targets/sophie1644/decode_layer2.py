#!/usr/bin/env python3
"""Replay of the Layer-2 (inline letter cipher) key of sophie1644.

Reads letter_cipher.tsv (cipher words as read from the frames by Luca Müller with Claude, 13 Dec 2026, issue #2097),
applies the one-to-one key below and prints cipher -> plain per word. Checks that the key is injective and that
every letter of every word has a value. The plain column of the tsv is the contributor's reading with u/v and
spelling as he gives it; this script prints the letter-for-letter decode.
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
# cipher -> plain (issue #2097). 's long s' is folded to s, K to k before lookup.
KEY = dict(b="g", c="h", d="c", e="i", f="l", g="a", h="m", i="e", k="n", l="b", m="o",
           s="s", t="t", u="u", w="w", y="r", z="d")
KEY["\u00ff"] = "y"


def fold(word):
    return word.replace("\u017f", "s").replace("K", "k").lower()


def decode(word):
    out = []
    for ch in fold(word):
        if ch in KEY:
            out.append(KEY[ch])
        elif ch in ".,-":
            continue
        else:
            return None
    return "".join(out)


def main():
    assert len(set(KEY.values())) == len(KEY), "key is not one-to-one"
    lines = [l for l in (HERE / "letter_cipher.tsv").read_text(encoding="utf-8").splitlines() if not l.startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    n = letters = bad = 0
    for r in rows:
        if r["kind"] != "word":
            continue
        d = decode(r["cipher"])
        n += 1
        if d is None:
            bad += 1
            print("NO VALUE", r["cipher"])
            continue
        letters += len(d)
        flag = "" if d.replace("u", "v") == r["plain"].lower().replace("u", "v").replace("-", "") or d == r["plain"].lower().replace("-", "") else "  (tsv plain: " + r["plain"] + ")"
        print(f"{r['letter']}  {r['cipher']:<14} {d}{flag}")
    print(f"{n} words, {letters} letters decoded, {bad} words with an unknown sign, key of {len(KEY)} letters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
