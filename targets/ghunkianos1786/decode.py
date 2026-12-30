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


def is_clear(tok):
    return (tok.startswith("{") and tok.endswith("}")) or (tok.startswith("[") and tok.endswith("]"))


def value(tok):
    if is_clear(tok):
        return tok
    return KEY.get(tok, "?")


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
    clear_words = 0
    clear_inline = 0
    all_words = 0
    prose_words = 0
    drill_words = 0

    out_lines = [
        "# Mechanical sign-by-sign decryption of cipher.txt using key.tsv (Ghunkianos Ashtaraketsi, Matenadaran MS 10853, 1786-1788).",
        "# Clear-text plain Armenian words, titles, and plain-letter openings in braces {...} are excluded from cipher sign and word counts.",
    ]
    for ref, toks in lines():
        words = []
        cur = []
        for t in toks:
            if t == "/":
                if cur:
                    words.append(cur)
                    cur = []
            else:
                cur.append(t)
        if cur:
            words.append(cur)

        dec_words = []
        for w in words:
            if all(is_clear(t) for t in w):
                clear_words += 1
                dec_words.append("".join(w))
                continue
            w_out = []
            for t in w:
                if is_clear(t):
                    clear_inline += 1
                    w_out.append(t)
                    continue
                tot_tok += 1
                v = value(t)
                if v != "?":
                    dec_tok += 1
                w_out.append(v)
            dec_words.append("".join(w_out))
            all_words += 1
            if ref.startswith(("P01.", "P02.")):
                drill_words += 1
            else:
                prose_words += 1

        out_lines.append(f"{ref}\t" + " ".join(dec_words))
        print(f"{ref}\t" + " ".join(dec_words))

    print(f"\nClear-text words excluded: {clear_words} (plus {clear_inline} inline plain-Armenian prefixes)")
    print(f"Cipher signs decoded: {dec_tok}/{tot_tok} ({100.0*dec_tok/tot_tok:.1f}%)")
    print(f"Cipher words/groups: {all_words} total ({drill_words} alphabet drill groups in P01-P02; {prose_words} text words/names in P03-P05)")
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
