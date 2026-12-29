#!/usr/bin/env python3
"""Decode cipher.txt with key.tsv and check against decrypt.txt."""
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent


def load_key():
    k = {}
    for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("#"):
            continue
        p = l.split("\t")
        k[p[0]] = p[1]
    return k


KEY = load_key()


def enciphered(tok):
    base = tok.rstrip("^")
    if tok.startswith("[") and tok.endswith("]"):
        return False
    return base in KEY or base == "?"


def value(tok):
    if tok.startswith("[") and tok.endswith("]"):
        return tok
    over = tok.endswith("^")
    base = tok.rstrip("^")
    v = KEY.get(base, "?")
    return (v + "\u0304") if (over and v != "?") else v


def lines():
    out = []
    for l in (H / "cipher.txt").read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("#"):
            continue
        parts = l.split()
        out.append((parts[0], parts[1:]))
    return out


def rows(fname):
    return [l for l in (H / fname).read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]


if __name__ == "__main__":
    tot_tok = 0
    dec_tok = 0
    tot_words = 0
    clean_words = 0
    out_lines = ["# Mechanical sign-by-sign decryption of cipher.txt using key.tsv (Matenadaran MS 9758, f. 12b / p. 16)."]
    for ref, toks in lines():
        words = []
        cur = []
        for t in toks:
            if t == "/":
                words.append(cur)
                cur = []
            else:
                cur.append(t)
        if cur:
            words.append(cur)

        dec_words = []
        for w in words:
            if len(w) == 1 and w[0].startswith("[") and w[0].endswith("]"):
                dec_words.append(w[0])
                continue
            tot_words += 1
            has_q = False
            w_out = []
            for t in w:
                tot_tok += 1
                v = value(t)
                if v == "?":
                    has_q = True
                else:
                    dec_tok += 1
                w_out.append(v)
            if not has_q:
                clean_words += 1
            dec_words.append("".join(w_out))
        line_str = " ".join(dec_words)
        out_lines.append(f"{ref}\t{line_str}")
        print(f"{ref}\t{line_str}")

    print(f"\nCipher signs decoded: {dec_tok}/{tot_tok} ({100.0*dec_tok/tot_tok:.1f}%)")
    print(f"Cipher words with zero '?' signs: {clean_words}/{tot_words} ({100.0*clean_words/tot_words:.1f}%)")
    if "--write" in sys.argv:
        (H / "decrypt.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
        print("Wrote decrypt.txt")
    if "--check" in sys.argv:
        expected = "\n".join(out_lines) + "\n"
        actual = (H / "decrypt.txt").read_text(encoding="utf-8")
        if actual != expected:
            print("ERROR: decrypt.txt differs from mechanical key.tsv output", file=sys.stderr)
            sys.exit(1)
        print("CHECK OK: decrypt.txt matches mechanical key.tsv output byte-for-byte.")
