#!/usr/bin/env python3
"""Deterministic decoder for targets/macdonald1900_consular (British 4-figure consular code)."""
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


def decode_tokens(tokens, key, slug=""):
    out = []
    for idx, tok in enumerate(tokens):
        # In img259 (Telegram No. 109), the leading 4-digit token `1091` precedes the
        # opening enciphered word (`8304` = "pressing" in Blue Book No. 116) and is the
        # unenciphered telegram serial/header prefix (matching Lasry's segmentation), not
        # a consular codebook entry. Setting it aside yields 57 body code units (vs. 58).
        if slug == "img259" and idx == 0 and tok == "1091":
            out.append((None, "HEADER_1091"))
            continue
        if re.fullmatch(r"\d{2,3}", tok):
            out.append((None, "FILLER"))
            continue
        if not re.fullmatch(r"\d{4}", tok):
            out.append((None, tok))
            continue
        out.append((tok, key.get(tok)))
    return out


def main():
    key = load_key()
    targets = sys.argv[1:] or ["img255", "img259"]
    for slug in targets:
        toks = load_tokens(HERE / f"transcription_{slug}.txt")
        dec = decode_tokens(toks, key, slug=slug)
        print(f"=== {slug} ===")
        for code, val in dec:
            if code is None:
                if val in ("HEADER_1091", "FILLER"):
                    print(f"[{val}]")
                else:
                    print(f"{val} -> {val} [clear]")
            elif val is None:
                print(f"{code} -> [?]")
            else:
                print(f"{code} -> {val}")


if __name__ == "__main__":
    main()
