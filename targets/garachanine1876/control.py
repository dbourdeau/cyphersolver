#!/usr/bin/env python3
"""Matched control for garachanine1876: all 24 shifts of LEXICOGRAPHIE STRATEGIQUE and 2,000 random keys.

    python3 targets/garachanine1876/control.py

Counts fully-valued cipher words of 4+ symbols whose verbatim decode (with u/v and i/j folded)
hits the repository's French lexicon, across:
  1. Each letter's claimed cyclic shift (16, 9, 16, 19);
  2. The best of the other 23 cyclic shifts of LEXICOGRAPHIE STRATEGIQUE;
  3. 2,000 random permutations of the 24-symbol alphabet (fixed seed 1876).
"""
import gzip
import json
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as D

FOLD = str.maketrans({"v": "u", "j": "i"})


def load_french_lexicon():
    for root in (HERE.parents[1], HERE.parents[2]):
        p = root / "lang" / "lexicons" / "fr.json.gz"
        if p.exists():
            with gzip.open(p, "rt", encoding="utf-8") as f:
                return set(json.load(f))
    raise FileNotFoundError("Could not locate lang/lexicons/fr.json.gz")


def extract_words(doc):
    txt = (HERE / f"transcription_{doc}.txt").read_text(encoding="utf-8")
    txt = "\n".join(l for l in txt.splitlines() if not l.lstrip().startswith("#"))
    words = []
    for m in re.finditer(r"\{([^{}]+)\}", txt):
        toks = [t for t, _ in D.tokenize_word(m.group(1)) if t != "?" and t[0].isalpha()]
        if len(toks) >= 4:
            words.append(toks)
    return words


def hits(words, table, lex):
    n = 0
    for w in words:
        vals = [table.get(t) for t in w]
        if any(v is None for v in vals):
            continue
        dec = "".join(vals).translate(FOLD)
        # Check bare word and after French 1-letter elision prefix (l', d', n', m', s', j')
        if dec in lex or (len(dec) >= 5 and dec[0] in "ldnmsiq" and dec[1:] in lex):
            n += 1
    return n


def main():
    lex = load_french_lexicon()
    rng = random.Random(1876)
    errs = D.verify_key_shifts()
    if errs:
        raise SystemExit("Key shift error: " + "; ".join(errs))

    all_words_by_shift = []
    for doc, kfile, shift in D.DOC_KEYS:
        words = extract_words(doc)
        key = D.load_key(kfile)
        real = hits(words, key, lex)
        other_shifts = []
        for s in range(24):
            if s == shift:
                continue
            tbl = {D.PHRASE[i]: D.PLAIN24[(i + s) % 24] for i in range(24)}
            other_shifts.append((hits(words, tbl, lex), s))
        best_other, best_s = max(other_shifts)
        null = []
        for _ in range(2000):
            perm = D.PLAIN24[:]
            rng.shuffle(perm)
            tbl = dict(zip(D.PHRASE, perm))
            null.append(hits(words, tbl, lex))
        null.sort()
        print(
            f"{doc} (shift {shift:2d}): {real:3d}/{len(words):3d} ({real/len(words):5.1%}) French hits; "
            f"best other shift {best_s:2d}: {best_other:2d}; "
            f"2000 random keys: mean {sum(null)/len(null):.2f}, max {null[-1]}"
        )
        all_words_by_shift.append((words, key))


if __name__ == "__main__":
    main()
