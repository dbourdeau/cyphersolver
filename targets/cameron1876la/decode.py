#!/usr/bin/env python3
"""Apply key.tsv mechanically to transcription.txt for cameron1876la."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("cipher\t"):
                continue
            parts = line.split("\t")
            key[parts[0].lower()] = parts[1].lower()
    return key

def load_cipher_lines():
    out = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            out.append(s)
    return out

def decode_line(line, key):
    res = []
    for ch in line:
        if ch.isalpha():
            p = key.get(ch.lower(), "?")
            res.append(p.upper() if ch.isupper() else p)
        else:
            res.append(ch)
    return "".join(res)

def decode_all():
    key = load_key()
    lines = load_cipher_lines()
    return [(ln, decode_line(ln, key)) for ln in lines]

def main():
    pairs = decode_all()
    out_lines = [p for _, p in pairs]
    words = [w for ln, _ in pairs for w in ln.split()]
    letters = [ch.lower() for ln, _ in pairs for ch in ln if ch.isalpha()]
    if "--check" in sys.argv:
        expected = []
        with open(os.path.join(HERE, "decryption.txt"), encoding="utf-8") as f:
            for line in f:
                s = line.strip()
                if not s or s.startswith("#"):
                    continue
                expected.append(s)
        assert out_lines == expected, f"Mismatch:\n{out_lines}\nvs\n{expected}"
        print(f"PASS: {len(words)} cipher words, {len(letters)} cipher letters, {len(set(letters))} distinct cipher letters")
    else:
        for p in out_lines:
            print(p)

if __name__ == "__main__":
    main()
