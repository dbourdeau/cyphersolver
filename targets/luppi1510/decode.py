#!/usr/bin/env python3
"""Deterministic sign-by-sign decoder for BNCF Carte Machiavelli I/3 (targets/luppi1510).

Reads the frozen blind transcription (transcription_blind.txt) and applies key.tsv
(strictly from BNCF VI/82 c.2r/c.3v, aligned with targets/machiavelli1510v134/key/KEY.tsv)
mechanically, without any dictionary lookup, word splitting, or post-editing.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY_PATH = HERE / "key.tsv"
TRANS_PATH = HERE / "transcription_blind.txt"
OUT_PATH = HERE / "decryption_blind.txt"


def load_key(path: Path) -> dict[str, tuple[str, str]]:
    table: dict[str, tuple[str, str]] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split("\t")
        tok, plain, src = parts[0], parts[1], parts[2]
        table[tok] = (plain, src)
    return table


def main() -> None:
    key = load_key(KEY_PATH)
    trans_bytes = TRANS_PATH.read_bytes()
    sha = hashlib.sha256(trans_bytes).hexdigest()
    lines = trans_bytes.decode("utf-8").splitlines()

    total_toks = 0
    mapped_toks = 0
    null_toks = 0
    extra_toks = 0
    ambig_toks = 0
    unknown_toks: list[tuple[str, str]] = []
    out_lines = [
        "# Unedited mechanical decode of transcription_blind.txt using key.tsv",
        f"# transcription_blind.txt SHA-256: {sha}",
        "# Ambiguous shapes show primary reading (first listed in key.tsv); {a/b} = blind glyph uncertainty.",
        "# Nulls ('-') are dropped from the concatenated stream; '?' = token absent from key.tsv.",
        "",
    ]

    for raw in lines:
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        lid, body = s.split(":", 1)
        lid = lid.strip()
        body = body.strip()
        if body.startswith("[CLEAR:") and body.endswith("]"):
            out_lines.append(f"{lid}: {body[7:-1]}")
            continue
        toks = body.split()
        decoded_parts: list[str] = []
        raw_stream: list[str] = []
        for tok in toks:
            if tok.startswith("[CLEAR:") and tok.endswith("]"):
                decoded_parts.append(tok)
                raw_stream.append(tok[7:-1])
                continue
            total_toks += 1
            if tok.startswith("{") and tok.endswith("}"):
                ambig_toks += 1
                decoded_parts.append(tok)
                raw_stream.append("?")
                continue
            entry = key.get(tok)
            if entry is None:
                unknown_toks.append((lid, tok))
                decoded_parts.append(f"?{tok}")
                raw_stream.append("?")
                continue
            plain, src = entry
            mapped_toks += 1
            if src == "VI/82-extra":
                extra_toks += 1
            if plain == "-":
                null_toks += 1
                decoded_parts.append(".")
                continue
            primary = plain.split("|")[0]
            decoded_parts.append(primary)
            raw_stream.append(primary)
        out_lines.append(f"{lid}: " + "".join(raw_stream))

    OUT_PATH.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"SHA-256(transcription_blind.txt): {sha}")
    print(f"Total cipher tokens: {total_toks}")
    print(f"Mapped tokens: {mapped_toks} ({100*mapped_toks/total_toks:.1f}%)")
    print(f"  of which nulls: {null_toks}")
    print(f"  of which VI/82-extra dictions: {extra_toks}")
    print(f"Ambiguous {{a/b}} tokens: {ambig_toks}")
    print(f"Unmapped tokens: {len(unknown_toks)} -> {unknown_toks}")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
