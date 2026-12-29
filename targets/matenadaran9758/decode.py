#!/usr/bin/env python3
"""Decode cipher.txt with key.tsv and check against decrypt.txt."""
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent

WRAP_LINES = {"L02", "L03", "L04", "L06", "L13", "L15", "L22", "L25", "L26"}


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


def enciphered(tok):
    if is_clear(tok):
        return False
    base = tok.rstrip("^")
    return base in KEY or base == "?"


def value(tok):
    if is_clear(tok):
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
    tot_strict_tok = 0
    dec_strict_tok = 0
    clear_words = 0
    whole_cipher_words = []
    pending_wrap = False

    out_lines = [
        "# Mechanical sign-by-sign decryption of cipher.txt using key.tsv (Matenadaran MS 9758, f. 12b / p. 16).",
        "# Clear-text tokens in braces ({Rx}, {առ}, {և}) are excluded from cipher sign and word counts.",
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
        line_cipher_words = []
        for w in words:
            if len(w) == 1 and is_clear(w[0]):
                clear_words += 1
                dec_words.append(w[0])
                continue
            w_out = []
            for t in w:
                tot_tok += 1
                v = value(t)
                if t.rstrip("^") != "s36":
                    tot_strict_tok += 1
                    if v != "?":
                        dec_strict_tok += 1
                if v != "?":
                    dec_tok += 1
                w_out.append(v)
            dec_words.append("".join(w_out))
            line_cipher_words.append(w)

        if pending_wrap and line_cipher_words:
            whole_cipher_words[-1] = whole_cipher_words[-1] + line_cipher_words[0]
            line_cipher_words = line_cipher_words[1:]
        whole_cipher_words.extend(line_cipher_words)
        pending_wrap = ref in WRAP_LINES

        line_str = " ".join(dec_words)
        out_lines.append(f"{ref}\t{line_str}")
        print(f"{ref}\t{line_str}")

    clean_whole = sum(1 for w in whole_cipher_words if all(value(t) != "?" for t in w))
    tot_whole = len(whole_cipher_words)
    print(f"\nClear-text tokens excluded: {clear_words} (24 standalone '{{և}}', 2 '{{Rx}}', 2 '{{առ}}')")
    print(f"Cipher signs decoded: {dec_tok}/{tot_tok} ({100.0*dec_tok/tot_tok:.1f}%; excl. 7 in-word plain և: {dec_strict_tok}/{tot_strict_tok} = {100.0*dec_strict_tok/tot_strict_tok:.1f}%)")
    print(f"Whole cipher words (9 line-wraps joined) with zero '?' signs: {clean_whole}/{tot_whole} ({100.0*clean_whole/tot_whole:.1f}%)")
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
