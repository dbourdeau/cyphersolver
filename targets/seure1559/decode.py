#!/usr/bin/env python3
"""Deterministic replay decoder for targets/seure1559 (BnF NAF 6638, nos. 4 and 5).

Reads:
  - transcription_f041_f047-f052.tsv (No. 4 f041 block + No. 5 f047-f052)
  - transcription_f053-f055_heldout.tsv (No. 5 f053-f055, originally held out blind)
  - key.tsv (copy code -> plaintext value; blank = null, '?' = unassigned)

Writes:
  - decryption.txt (one line per manuscript line, unedited deterministic output)

Usage:
  python decode.py
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path):
    kv = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if parts[0] == "code":
            continue
        kv[parts[0]] = parts[1] if len(parts) > 1 else ""
    return kv


def load_tsv(path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        if "\t" in line:
            lid, raw = line.split("\t", 1)
            toks = [t for t in raw.split("|") if t]
            rows.append((lid, toks))
    return rows


def decode_token(tok, kv):
    if tok in kv:
        return kv[tok]
    if "/" in tok:
        first = tok.split("/", 1)[0]
        if first in kv:
            return kv[first]
    return "?"


def main():
    kv = load_key(HERE / "key.tsv")
    rows = (
        load_tsv(HERE / "transcription_f041_f047-f052.tsv")
        + load_tsv(HERE / "transcription_f053-f055_heldout.tsv")
    )
    out = [
        "# Deterministic unedited replay of transcription_f041_f047-f052.tsv + transcription_f053-f055_heldout.tsv",
        "# using key.tsv (BnF NAF 6638, Seure, early 1559; seure1558 key family).",
        "# '?' = unassigned held-out singleton mark; nulls emit empty string.",
    ]
    n_tok = 0
    n_unk = 0
    for lid, toks in rows:
        n_tok += len(toks)
        vals = []
        for t in toks:
            v = decode_token(t, kv)
            if v == "?":
                n_unk += 1
            vals.append(v)
        out.append(f"{lid}\t{''.join(vals)}")
    (HERE / "decryption.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Decoded {len(rows)} lines, {n_tok} tokens ({n_unk} unassigned '?' = {n_unk/n_tok:.2%}).")


if __name__ == "__main__":
    main()
