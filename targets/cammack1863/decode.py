#!/usr/bin/env python3
"""Deterministic mechanical decoder and audit script for cammack1863 (Bates 1907, pp. 73 & 77)."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
KEY = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
G2C = KEY["glyph_to_char"]
GAL = KEY["glyph_alphabet"]


def parse_lines(filename="transcription.txt"):
    rows = []
    for raw in (HERE / filename).read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        lid, body = s.split(":", 1)
        rows.append((lid.strip(), body.strip()))
    return rows


def split_words(body):
    words = []
    cur = []
    for tok in body.split():
        if tok in (",", "."):
            if cur:
                words.append((cur, tok))
                cur = []
        else:
            cur.append(tok)
    if cur:
        words.append((cur, ""))
    return words


def decode_word(glyphs):
    if len(glyphs) == 1 and glyphs[0].startswith("PLAIN:"):
        return glyphs[0].split(":", 1)[1], True, [], 0, 0
    out = []
    alphs = set()
    known = 0
    unknown = 0
    for g in glyphs:
        if g in G2C:
            out.append(G2C[g])
            known += 1
        else:
            out.append("[?]")
            unknown += 1
        a = GAL.get(g, -1)
        if a > 0:
            alphs.add(a)
    return "".join(out), False, sorted(alphs), known, unknown


def run(write_decryption=False):
    lines = parse_lines("transcription.txt")
    dec_lines = [
        "# Raw mechanical decode of transcription.txt under strict Bates (1907, p. 77) key.json.",
        "# Zero manual corrections applied; PLAIN:* tokens are marked in parentheses.",
    ]
    total_words = 0
    plain_words = 0
    cipher_words = 0
    alpha_cipher_words = 0
    num_cipher_words = 0
    total_glyphs = 0
    known_glyphs = 0
    unknown_glyphs = 0
    mixed_L01_L06 = 0
    words_L01_L06 = 0
    mixed_L07_L21 = 0
    words_L07_L21 = 0
    max_alph_word = ("", 0)

    for lid, body in lines:
        lnum = int(lid[1:])
        parts = []
        for glyphs, punct in split_words(body):
            total_words += 1
            text, is_plain, alphs, kn, unk = decode_word(glyphs)
            if is_plain:
                plain_words += 1
                parts.append(f"({text}){punct}")
            else:
                cipher_words += 1
                total_glyphs += kn + unk
                known_glyphs += kn
                unknown_glyphs += unk
                if any(c.isalpha() for c in text) or unk > 0:
                    alpha_cipher_words += 1
                else:
                    num_cipher_words += 1
                if lnum <= 6:
                    words_L01_L06 += 1
                    if len(alphs) > 1:
                        mixed_L01_L06 += 1
                else:
                    words_L07_L21 += 1
                    if len(alphs) > 1:
                        mixed_L07_L21 += 1
                if len(alphs) > max_alph_word[1]:
                    max_alph_word = (f"{lid}:{text}", len(alphs))
                parts.append(f"{text}{punct}")
        dec_lines.append(f"{lid}: " + " ".join(parts))

    dec_text = "\n".join(dec_lines) + "\n"
    if write_decryption:
        (HERE / "decryption.txt").write_text(dec_text, encoding="utf-8")

    return {
        "total_words": total_words,
        "plain_words": plain_words,
        "cipher_words": cipher_words,
        "alpha_cipher_words": alpha_cipher_words,
        "num_cipher_words": num_cipher_words,
        "total_glyphs": total_glyphs,
        "known_glyphs": known_glyphs,
        "unknown_glyphs": unknown_glyphs,
        "mixed_L01_L06": mixed_L01_L06,
        "words_L01_L06": words_L01_L06,
        "mixed_L07_L21": mixed_L07_L21,
        "words_L07_L21": words_L07_L21,
        "max_alph_word": max_alph_word,
        "dec_text": dec_text,
    }


def main():
    check = "--check" in sys.argv
    res = run(write_decryption=not check)
    if check:
        existing = (HERE / "decryption.txt").read_text(encoding="utf-8")
        if existing != res["dec_text"]:
            print("FAIL: decryption.txt does not match mechanical decode!", file=sys.stderr)
            sys.exit(1)
        assert res["total_words"] == 98, res
        assert res["cipher_words"] == 96, res
        assert res["plain_words"] == 2, res
        assert res["alpha_cipher_words"] == 92, res
        assert res["num_cipher_words"] == 4, res
        assert res["total_glyphs"] == 413, res
        assert res["known_glyphs"] == 412, res
        assert res["unknown_glyphs"] == 1, res
        print(
            f"OK cammack1863 decode --check: {res['cipher_words']} cipher words "
            f"({res['alpha_cipher_words']} alphabetic + {res['num_cipher_words']} numeric) + "
            f"{res['plain_words']} plain words; {res['known_glyphs']}/{res['total_glyphs']} "
            f"glyphs mapped in strict p. 77 key ({res['unknown_glyphs']} open variant D_4M); "
            f"intra-word alphabet mixing L01-L06: {res['mixed_L01_L06']}/{res['words_L01_L06']} "
            f"({100*res['mixed_L01_L06']/res['words_L01_L06']:.1f}%), "
            f"L07-L21: {res['mixed_L07_L21']}/{res['words_L07_L21']} "
            f"({100*res['mixed_L07_L21']/res['words_L07_L21']:.1f}%), max={res['max_alph_word']}."
        )
    else:
        print(res["dec_text"])


if __name__ == "__main__":
    main()
