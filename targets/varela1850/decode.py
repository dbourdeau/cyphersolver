#!/usr/bin/env python3
"""Deterministic decoder for targets/varela1850 (Catalogue #1500).

Applies key.tsv strictly token-by-token to transcription.txt (12 runs + 6 standalone codes).
Produces unedited decryption.txt and validation.tsv.
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path=HERE / "key.tsv"):
    key = {}
    status = {}
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        code, val, cls, st = parts[0].strip(), parts[1].strip(), parts[2].strip(), parts[3].strip()
        key[code] = val
        status[code] = st
    return key, status


def main():
    key, status = load_key()
    out_lines = [
        "# Unedited deterministic decryption of Benito Varela -> Manuel Moreira de Castro (13 Feb 1850, Catalogue #1500)",
        "# Source: transcription.txt (from research/latam_vetting/1500_sample.txt) decoded strictly via key.tsv.",
        "# Confirmed odd-number vowels (1,3,5,7,9 = u,a,e,i,o) and consonants (13..45) decode directly;",
        "# inferred-only alphabet slots (19=g, 21=h, 35=ñ, 49=z) are printed in parentheses (e.g. (g)),",
        "# and open codebook/name numbers are kept in brackets [98], [C:25], [C:1], [C:116], [C:BARRED_CIRCLE].",
        "",
    ]
    val_pairs = []
    total_toks = 0
    alpha_toks = 0

    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("=="):
            out_lines.append("")
            out_lines.append(s)
            continue
        if s.startswith("# clear:"):
            out_lines.append("  {" + s.split(":", 1)[1].strip() + "}")
            continue
        if s.startswith("#"):
            out_lines.append(s)
            continue

        pieces = []
        for tok in s.split():
            total_toks += 1
            val = key.get(tok, "?")
            st = status.get(tok, "open")
            if st == "confirmed":
                alpha_toks += 1
                pieces.append(val)
                val_pairs.append((tok, val))
            elif st == "inferred_alphabet":
                alpha_toks += 1
                pieces.append(f"({val})")
                val_pairs.append((tok, "?"))
            else:
                pieces.append(f"[{tok}]")
                val_pairs.append((tok, "?"))
        out_lines.append("  " + "".join(pieces))

    (HERE / "decryption.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")

    val_lines = [
        "# model: es-1600-letters",
        "# source: transcription.txt via decode.py (Benito Varela 13 Feb 1850, 90 run tokens + 6 standalone codes)",
    ]
    for tok, val in val_pairs:
        val_lines.append(f"{tok}\t{val}")
    (HERE / "validation.tsv").write_text("\n".join(val_lines) + "\n", encoding="utf-8")
    print(f"Decoded {total_toks} tokens ({alpha_toks} alphabetic, {len([p for p in val_pairs if p[1] != '?'])} confirmed) -> decryption.txt & validation.tsv")


if __name__ == "__main__":
    main()
