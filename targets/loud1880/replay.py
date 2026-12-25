#!/usr/bin/env python3
"""Deterministic replay for loud1880 (Catalogue #1424: Charles H. Loud -> Annette 'Nettie' Carruth)."""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def load_key(path=None):
    path = path or os.path.join(HERE, "key.tsv")
    mapping = {}
    with open(path, "r", encoding="utf-8") as f:
        f.readline()
        for line in f:
            line = line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            mapping[parts[0]] = parts[1]
    return mapping


def _iter_cipher_lines(transcription_path=None):
    transcription_path = transcription_path or os.path.join(HERE, "transcription.txt")
    card = "card"
    ln_no = 0
    with open(transcription_path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\r\n")
            if line.startswith("## "):
                card = line[3:].split(":")[0].strip()
                ln_no = 0
                continue
            if not line or line.startswith("#"):
                continue
            ln_no += 1
            yield f"{card}:L{ln_no:02d}", line


def mechanical():
    key = load_key()
    for label, line in _iter_cipher_lines():
        words = []
        cur = []
        for t in line.split():
            if t == "/":
                if cur:
                    words.append(cur)
                    cur = []
            elif t in key:
                cur.append((t, key[t].lower()))
            elif t.startswith("s") and len(t) == 3 and t[1:].isdigit():
                cur.append((t, None))
            else:
                # clear-text punctuation/numerals/watermark markers skipped from cipher replay
                if cur:
                    words.append(cur)
                    cur = []
        if cur:
            words.append(cur)
        if words:
            yield label, words


def reading():
    key = load_key()
    out = {}
    for label, line in _iter_cipher_lines():
        words = []
        cur = []
        for t in line.split():
            if t == "/":
                if cur:
                    words.append("".join(cur))
                    cur = []
            elif t in key:
                cur.append(key[t].lower())
            elif t.startswith("s") and len(t) == 3 and t[1:].isdigit():
                cur.append("[?]")
            else:
                if cur:
                    words.append("".join(cur))
                    cur = []
        if cur:
            words.append("".join(cur))
        if words:
            out[label] = " ".join(words)
    return out


def render_decryption(transcription_path=None, key_path=None):
    transcription_path = transcription_path or os.path.join(HERE, "transcription.txt")
    key = load_key(key_path)
    out_lines = []
    total_cipher = 0
    decoded_cipher = 0
    with open(transcription_path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\r\n")
            if not line or line.startswith("#"):
                out_lines.append(line)
                continue
            buf = []
            for t in line.split():
                if t == "/":
                    buf.append(" ")
                elif t in key:
                    total_cipher += 1
                    decoded_cipher += 1
                    buf.append(key[t])
                elif t.startswith("s") and len(t) == 3 and t[1:].isdigit():
                    total_cipher += 1
                    buf.append("?")
                else:
                    buf.append(t)
            out_lines.append("".join(buf))
    return "\n".join(out_lines) + "\n", total_cipher, decoded_cipher


def main():
    ap = argparse.ArgumentParser(description="Replay loud1880 (catalogue #1424)")
    ap.add_argument("--write", action="store_true", help="Write decryption.txt")
    args = ap.parse_args()
    text, total, dec = render_decryption()
    if args.write:
        out_path = os.path.join(HERE, "decryption.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print(f"Wrote {out_path} ({dec}/{total} cipher tokens decoded, {100.0*dec/total:.2f}%)")
    else:
        print(f"Replay: {dec}/{total} cipher tokens decoded ({100.0*dec/total:.2f}%)")


if __name__ == "__main__":
    main()
