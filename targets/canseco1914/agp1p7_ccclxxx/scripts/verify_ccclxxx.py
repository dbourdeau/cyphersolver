#!/usr/bin/env python3
"""Mechanically verify and decode all 7 ciphered telegrams in CEHM Fondo CCCLXXX."""

import csv
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
TEXTS = BASE / "texts"


def load_key(tsv_path: Path) -> dict[str, str]:
    mapping: dict[str, str] = {}
    with tsv_path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            code = row["code"].strip()
            pt = row["plaintext"].strip()
            if code in mapping and mapping[code] != pt:
                raise ValueError(f"Duplicate/conflicting key {code}: {mapping[code]} vs {pt}")
            mapping[code] = pt
    return mapping


def decode_file(item_id: str, key: dict[str, str]) -> tuple[int, int, list[str]]:
    src = TEXTS / f"{item_id}_transcription.txt"
    dst = TEXTS / f"{item_id}_decryption.txt"
    lines = src.read_text(encoding="utf-8").splitlines()

    total_tokens = 0
    decoded_tokens = 0
    unknowns: list[str] = []
    out_lines: list[str] = []

    token_re = re.compile(r"(?<!\[PT:)\b\d+\b(?!\])")

    for line in lines:
        if line.startswith("#") or line.startswith("["):
            if "[PAGE 2 - PERIOD CLEAR TRANSCRIPTION]" in line or "[PERIOD CLEAR TRANSCRIPTION]" in line:
                out_lines.append("")
                out_lines.append(line)
                # Copy remaining lines verbatim
                idx = lines.index(line)
                out_lines.extend(lines[idx + 1 :])
                break
            out_lines.append(line)
            continue

        # Tokenize preserving plaintext words and punctuation
        def repl(m: re.Match[str]) -> str:
            nonlocal total_tokens, decoded_tokens
            tok = m.group(0)
            total_tokens += 1
            if tok in key:
                decoded_tokens += 1
                return f"[{key[tok]}]"
            unknowns.append(tok)
            return f"[UNK:{tok}]"

        # Handle hyphenated or dot-separated cipher numbers cleanly
        decoded_line = token_re.sub(repl, line)
        out_lines.append(decoded_line)

    dst.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    return decoded_tokens, total_tokens, unknowns


def main() -> None:
    syllabary = load_key(BASE / "oaxaca_syllabary_key.tsv")
    clave_uno = load_key(BASE / "clave_uno_circular_key.tsv")

    items = [
        ("1.30", syllabary, "Oaxaca Governor Syllabary"),
        ("1.31", syllabary, "Oaxaca Governor Syllabary"),
        ("1.32", syllabary, "Oaxaca Governor Syllabary"),
        ("1.39", syllabary, "Oaxaca Governor Syllabary"),
        ("1.48", clave_uno, "Clave uno circular"),
        ("1.71", clave_uno, "Clave uno circular"),
        ("1.74", clave_uno, "Clave uno circular"),
    ]

    grand_dec = 0
    grand_tot = 0
    print(f"{'Item':<8} {'System':<28} {'Decoded/Total':<15} {'Coverage':<10} {'Unknowns'}")
    print("-" * 80)
    for item_id, key, sys_name in items:
        dec, tot, unks = decode_file(item_id, key)
        grand_dec += dec
        grand_tot += tot
        pct = (100.0 * dec / tot) if tot else 100.0
        unk_str = ", ".join(sorted(set(unks))) if unks else "None"
        print(f"{item_id:<8} {sys_name:<28} {dec:>4}/{tot:<10} {pct:>6.2f}%   {unk_str}")

    print("-" * 80)
    grand_pct = (100.0 * grand_dec / grand_tot) if grand_tot else 100.0
    print(f"{'TOTAL':<8} {'All 7 ciphered telegrams':<28} {grand_dec:>4}/{grand_tot:<10} {grand_pct:>6.2f}%")


if __name__ == "__main__":
    main()
