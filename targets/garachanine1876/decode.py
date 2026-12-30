#!/usr/bin/env python3
"""Mechanically apply each letter's shift key file to every cipher word {...} in garachanine1876.

Usage:
    python3 decode.py          # print per-document cipher word/token counts
    python3 decode.py --write  # regenerate decryption_<doc>.txt from transcription_<doc>.txt
    python3 decode.py --check  # verify key shifts and that decryption_<doc>.txt match mechanical decode
"""
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent

PHRASE = [
    "l", "e", "x", "i", "c", "o", "g", "r", "a", "p", "h", "i2",
    "e2", "s", "t", "r2", "a2", "t2", "e3", "g2", "i3", "q", "u", "e4",
]
PLAIN24 = list("abcdefghijlmnopqrstuvxyz")

DOC_KEYS = [
    ("180517", "key_s16.tsv", 16),
    ("180532", "key_s9.tsv", 9),
    ("180548", "key_s16.tsv", 16),
    ("180569", "key_s19.tsv", 19),
]
DOCS = [d for d, _, _ in DOC_KEYS]


def load_key(filename):
    key = {}
    for line in (H / filename).read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        key[p[0].strip()] = p[1].strip()
    return key


def verify_key_shifts():
    errors = []
    seen = set()
    for _doc, fname, shift in DOC_KEYS:
        if fname in seen:
            continue
        seen.add(fname)
        key = load_key(fname)
        expected = {PHRASE[i]: PLAIN24[(i + shift) % 24] for i in range(24)}
        if key != expected:
            errors.append(f"{fname}: does not match LEXICOGRAPHIE STRATEGIQUE shift {shift}")
    return errors


def tokenize_word(w):
    toks = []
    i = 0
    while i < len(w):
        ch = w[i]
        if ch == "?":
            toks.append(("?", False))
            i += 1
        elif ch.isalpha():
            tok = ch.lower()
            up = ch.isupper()
            if i + 1 < len(w) and w[i + 1] in "1234":
                tok += w[i + 1]
                i += 2
            else:
                i += 1
            toks.append((tok, up))
        else:
            toks.append((ch, False))
            i += 1
    return toks


def decode_word(w, key):
    out = []
    n = 0
    for tok, up in tokenize_word(w):
        if tok == "?":
            out.append("?")
            n += 1
        elif tok[0].isalpha():
            n += 1
            p = key.get(tok, "?")
            out.append(p.upper() if up and p != "?" else p)
        else:
            out.append(tok)
    return "".join(out), n


def decode_doc(text, key):
    n_words = 0
    n_toks = 0

    def repl(m):
        nonlocal n_words, n_toks
        d, n = decode_word(m.group(1), key)
        n_words += 1
        n_toks += n
        return "[" + d + "]"

    lines = []
    for line in text.splitlines(keepends=True):
        if line.lstrip().startswith("#"):
            lines.append(line)
        else:
            lines.append(re.sub(r"\{([^{}]+)\}", repl, line))
    return "".join(lines), n_words, n_toks


def main():
    write = "--write" in sys.argv[1:]
    check = "--check" in sys.argv[1:]
    errors = verify_key_shifts()
    tot_w = tot_t = 0
    for doc, kfile, shift in DOC_KEYS:
        key = load_key(kfile)
        tr = (H / f"transcription_{doc}.txt").read_text(encoding="utf-8")
        dec, nw, nt = decode_doc(tr, key)
        tot_w += nw
        tot_t += nt
        out_path = H / f"decryption_{doc}.txt"
        if write:
            out_path.write_text(dec, encoding="utf-8")
        if check:
            if not out_path.exists():
                errors.append(f"missing {out_path.name}")
            elif out_path.read_text(encoding="utf-8") != dec:
                errors.append(f"{out_path.name} differs from mechanical decode of transcription_{doc}.txt with {kfile}")
        print(f"{doc} ({kfile}, shift {shift}): {nw} cipher words, {nt} cipher tokens")
    print(f"Total: {tot_w} cipher words, {tot_t} cipher tokens")
    if check:
        if errors:
            for e in errors:
                print(f"FAIL: {e}", file=sys.stderr)
            sys.exit(1)
        print("CHECK OK: all 3 shift keys and all 4 decryption files match verbatim.")


if __name__ == "__main__":
    main()
