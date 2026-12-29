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
        if p[0] == "cipher":
            continue
        k[p[0]] = p[1]
    return k


KEY = load_key()


def sections(fname):
    """Yield (doc_id, ref, body) from a tab-delimited text file."""
    doc = "default"
    for l in (H / fname).read_text(encoding="utf-8").splitlines():
        s = l.strip()
        if not s:
            continue
        if s.startswith("# =="):
            doc = s.strip("#= ").strip()
            continue
        if s.startswith("#"):
            continue
        ref, body = l.split("\t", 1)
        yield doc, ref, body


def decode_str(s):
    out = []
    for ch in s:
        if ch == " ":
            out.append(" ")
        elif ch == "?":
            out.append("?")
        else:
            out.append(KEY.get(ch, ch))
    return "".join(out)


if __name__ == "__main__":
    out_lines = [
        "# Mechanical letter-by-letter decryption of cipher.txt using key.tsv (RSL Fond 299 No. 154).",
    ]
    cur_doc = None
    tot_chars = 0
    dec_chars = 0
    for doc, ref, body in sections("cipher.txt"):
        if doc != cur_doc:
            out_lines.append(f"\n# == {doc} ==")
            cur_doc = doc
        dec = decode_str(body)
        for ch in body:
            if ch == " ":
                continue
            tot_chars += 1
            if ch != "?":
                dec_chars += 1
        out_lines.append(f"{ref}\t{dec}")
        print(f"{ref}\t{dec}")

    print(f"\nCipher letters decoded: {dec_chars}/{tot_chars} ({100.0 * dec_chars / tot_chars:.2f}%)")
    expected = "\n".join(out_lines) + "\n"
    if "--write" in sys.argv:
        (H / "decrypt.txt").write_text(expected, encoding="utf-8")
        print("Wrote decrypt.txt")
    if "--check" in sys.argv:
        actual = (H / "decrypt.txt").read_text(encoding="utf-8")
        if actual != expected:
            print("ERROR: decrypt.txt differs from mechanical key.tsv output", file=sys.stderr)
            sys.exit(1)
        print("CHECK OK: decrypt.txt matches mechanical key.tsv output byte-for-byte.")
