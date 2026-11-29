#!/usr/bin/env python3
"""
Deterministic decoder and verifier for DECODE R7524
(Józef Wandalin Mniszech to Jakub Dunin, Dukla, 18 March 1714).

Reads r7524-words.txt and key_r7524.tsv, checks 232/232 figures, 53/53 words,
77/77 non-homophonic signs, and 0 alphabetical order inversions across both
the single-letter section (12-39) and the CV-syllabary section (42-157).

Usage:
    python3 decrypt_r7524.py             # verify against decryption_r7524.txt and validation.tsv
    python3 decrypt_r7524.py --write     # regenerate decryption_r7524.txt and validation.tsv
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ALPHA_ORDER = {c: i for i, c in enumerate("aąbcdefghiklłmnopqrstuvwxyz")}


def sort_key(s: str) -> tuple[int, ...]:
    return tuple(ALPHA_ORDER[c] for c in s)


def load_key(path: str) -> dict[int, str]:
    key: dict[int, str] = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            k, v = line.split("\t")
            num = int(k)
            assert num not in key, f"Duplicate key code: {num}"
            key[num] = v
    return key


def main() -> None:
    write_mode = "--write" in sys.argv
    key = load_key(os.path.join(HERE, "key_r7524.tsv"))

    # 1. Verify strict alphabetical monotonicity (0 inversions) and non-homophony
    singles = [(k, key[k]) for k in sorted(key) if k <= 39]
    sylls = [(k, key[k]) for k in sorted(key) if k >= 42]
    for section in (singles, sylls):
        for (k1, v1), (k2, v2) in zip(section, section[1:]):
            assert sort_key(v1) < sort_key(v2), f"Order inversion: {k1}={v1} vs {k2}={v2}"
    assert len(set(key.values())) == len(key), "Duplicate plaintext value (homophone) found"

    # 2. Decode r7524-words.txt mechanically
    cipher_path = os.path.join(HERE, "r7524-words.txt")
    with open(cipher_path, encoding="utf-8") as f:
        lines = [l.strip() for l in f if l.strip() and not l.strip().startswith("#")]

    dec_lines = [
        "# R7524 Mniszech 18 March 1714: unedited mechanical decryption of r7524-words.txt using key_r7524.tsv",
        "# Clear words from the manuscript are kept in [brackets].",
    ]
    val_lines = [
        "# source: r7524-words.txt + key_r7524.tsv",
        "# note: 232/232 cipher figures mapped by non-homophonic alphabetical letter+CV-syllabary table (12-157)",
    ]

    n_figs = n_words = 0
    used = set()
    for li, line in enumerate(lines, 1):
        dec_toks = []
        syl_toks = []
        for tok in re.findall(r"\[[^\]]+\]|\S+", line):
            if tok.startswith("["):
                dec_toks.append(tok)
                syl_toks.append(tok)
            else:
                nums = [int(x) for x in tok.split(".")]
                n_words += 1
                n_figs += len(nums)
                used.update(nums)
                parts = [key[n] for n in nums]
                dec_toks.append("".join(parts))
                syl_toks.append(".".join(parts))
                for n, p in zip(nums, parts):
                    # Normalize ł -> l for ASCII-safe n-gram validation while preserving exact reading in decryption
                    val_lines.append(f"{n}\t{p.replace('ł', 'l')}")
        dec_lines.append(f"L{li:02d} cipher: {line}")
        dec_lines.append(f"L{li:02d} split:  {' '.join(syl_toks)}")
        dec_lines.append(f"L{li:02d} decode: {' '.join(dec_toks)}")
        dec_lines.append("")

    assert n_figs == 232 and n_words == 53 and used == set(key.keys())

    dec_text = "\n".join(dec_lines).rstrip() + "\n"
    val_text = "\n".join(val_lines) + "\n"

    dec_path = os.path.join(HERE, "decryption_r7524.txt")
    val_path = os.path.join(HERE, "validation.tsv")

    if write_mode:
        with open(dec_path, "w", encoding="utf-8") as f:
            f.write(dec_text)
        with open(val_path, "w", encoding="utf-8") as f:
            f.write(val_text)
        print(f"Wrote {dec_path} and {val_path}")
    else:
        with open(dec_path, encoding="utf-8") as f:
            assert f.read() == dec_text, "decryption_r7524.txt does not match mechanical key output!"
        with open(val_path, encoding="utf-8") as f:
            assert f.read() == val_text, "validation.tsv does not match mechanical key output!"

    print(
        f"VERIFIED OK: {n_figs}/232 figures, {n_words}/53 words, {len(key)}/77 non-homophonic signs "
        f"({len(singles)} letters 12..39, {len(sylls)} CV syllables 42..157, 0 order inversions)."
    )


if __name__ == "__main__":
    main()
