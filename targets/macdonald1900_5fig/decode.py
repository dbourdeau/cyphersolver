#!/usr/bin/env python3
"""Deterministic decoder for targets/macdonald1900_5fig (British 5-figure China code)."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_key(path=HERE / "key.tsv"):
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        code, plain, *_ = line.split("	")
        key[code.strip()] = plain.strip()
    return key


def load_tokens(path):
    toks = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        toks.extend(line.split())
    return toks


def decode_tokens(tokens, key):
    multi = sorted([k for k in key if " " in k], key=lambda x: -len(x.split()))
    out = []
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if not re.fullmatch(r"\d{5}", tok):
            out.append((None, tok))
            i += 1
            continue
        matched = False
        for mk in multi:
            parts = mk.split()
            if tokens[i:i+len(parts)] == parts:
                out.append((mk, key[mk]))
                i += len(parts)
                matched = True
                break
        if matched:
            continue
        out.append((tok, key.get(tok)))
        i += 1
    return out


def main():
    key = load_key()
    targets = sys.argv[1:] or ["img049", "img069", "img073"]
    for slug in targets:
        toks = load_tokens(HERE / f"transcription_{slug}.txt")
        dec = decode_tokens(toks, key)
        print(f"=== {slug} ===")
        for code, val in dec:
            if code is None:
                print(f"{val} -> {val} [clear]")
            elif val is None:
                print(f"{code} -> [?]")
            else:
                print(f"{code} -> {val}")


if __name__ == "__main__":
    main()
