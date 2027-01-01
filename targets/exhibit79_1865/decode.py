#!/usr/bin/env python3
"""Deterministic decoder and self-check for Lincoln Assassination Trial Exhibit 79 (exhibit79_1865)."""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path=None):
    p = pathlib.Path(path) if path else HERE / "key.tsv"
    key = {}
    for line in p.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        sym, plain, *_ = line.split("\t")
        key[sym] = plain
    for up in ("W", "J", "P", "G", "R"):
        key[up] = up.lower()
    return key


def parse_transcription(path=None):
    p = pathlib.Path(path) if path else HERE / "transcription.txt"
    rows = []
    for line in p.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        label, body = s.split("\t", 1)
        words = [w.strip() for w in body.split("|")]
        rows.append((label, words))
    return rows


def decode_word(word, key):
    if word.startswith("[PLAIN:") and word.endswith("]"):
        return word[7:-1]
    if word == "[STRUCK]":
        return None
    out = []
    for tok in word.split():
        if tok == "-":
            out.append("-")
        elif tok == "[BLOT]":
            out.append("[?]")
        else:
            out.append(key[tok])
    return "".join(out)


def render(rows, key):
    lines = ["# Mechanical decryption of Exhibit 79 (transcription.txt decoded with key.tsv)", ""]
    for label, words in rows:
        dec = []
        for w in words:
            dw = decode_word(w, key)
            if dw is not None:
                dec.append(dw)
        lines.append(f"{label}\t" + " ".join(dec))
    return "\n".join(lines) + "\n"


def main():
    key = load_key()
    rows = parse_transcription()
    out = render(rows, key)
    if "--check" in sys.argv:
        expected = (HERE / "decryption.txt").read_text(encoding="utf-8")
        if out != expected:
            print("FAIL: decode.py output differs from decryption.txt", file=sys.stderr)
            sys.exit(1)
        cw = holes = tokens = blotted = 0
        for _, words in rows:
            for w in words:
                if w == "[STRUCK]" or w.startswith("[PLAIN:"):
                    continue
                cw += 1
                toks = [t for t in w.split() if t != "-"]
                tokens += len(toks)
                if "[BLOT]" in toks:
                    holes += 1
                    blotted += toks.count("[BLOT]")
        print(f"OK: decryption.txt matches decode.py ({cw - holes}/{cw} cipher words exact = {(cw - holes)/cw:.4f}, "
              f"{holes} blotted holes, {tokens - blotted}/{tokens} cipher tokens decoded)")
        return
    sys.stdout.write(out)


if __name__ == "__main__":
    main()
