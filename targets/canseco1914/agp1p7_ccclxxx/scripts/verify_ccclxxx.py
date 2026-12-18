#!/usr/bin/env python3
"""Mechanically replay both cipher systems in CEHM Fondo CCCLXXX (lead 1450).

Reports the two keys separately (Oaxaca Governor Syllabary vs. Clave uno circular)
and distinguishes unambiguous table lookups from ambiguous (multi-value '/') entries
and unglossed/faint-gloss tokens on the leaf.
"""

import csv
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
TEXTS = BASE / "texts"

# Per-telegram counts of tokens without a clear interlinear pencil gloss on the leaf
# (determined by direct inspection of the CEHM scans):
# - 1.30: 1 boxed/unclear token (973 in 'pu [973] che s'); 353 clearly glossed
# - 1.74: 1 faint/unclear gloss (24 in '14-24-50'); 23 clearly glossed
UNGLOSSED_OR_FAINT = {
    "1.30": 1,
    "1.31": 0,
    "1.32": 0,
    "1.39": 0,
    "1.48": 0,
    "1.71": 0,
    "1.74": 1,
}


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


def decode_file(item_id: str, key: dict[str, str]) -> tuple[int, int, int, list[str]]:
    src = TEXTS / f"{item_id}_transcription.txt"
    dst = TEXTS / f"{item_id}_decryption.txt"
    lines = src.read_text(encoding="utf-8").splitlines()

    total_tokens = 0
    unambiguous = 0
    ambiguous = 0
    unknowns: list[str] = []
    out_lines: list[str] = []

    token_re = re.compile(r"(?<!\[PT:)\b\d+\b(?!\])")

    for line in lines:
        if line.startswith("#") or line.startswith("["):
            if "[PAGE 2 - PERIOD CLEAR TRANSCRIPTION]" in line or "[PERIOD CLEAR TRANSCRIPTION]" in line:
                out_lines.append("")
                out_lines.append(line)
                idx = lines.index(line)
                out_lines.extend(lines[idx + 1 :])
                break
            out_lines.append(line)
            continue

        def repl(m: re.Match[str]) -> str:
            nonlocal total_tokens, unambiguous, ambiguous
            tok = m.group(0)
            total_tokens += 1
            if tok in key:
                val = key[tok]
                if "/" in val:
                    ambiguous += 1
                else:
                    unambiguous += 1
                return f"[{val}]"
            unknowns.append(tok)
            return f"[UNK:{tok}]"

        out_lines.append(token_re.sub(repl, line))

    dst.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    return unambiguous, ambiguous, total_tokens, unknowns


def run_group(title: str, items: list[str], key: dict[str, str]) -> None:
    print(f"\n=== {title} ===")
    print(f"{'Item':<8} {'Total':>6} {'Glossed':>8} {'TableOnly':>10} {'Unambig':>8} {'Ambig(/)':>9} {'Unknown':>8}")
    print("-" * 66)
    g_tot = g_gl = g_to = g_un = g_am = g_uk = 0
    for item_id in items:
        un, am, tot, unks = decode_file(item_id, key)
        to = UNGLOSSED_OR_FAINT.get(item_id, 0)
        gl = tot - to
        uk = len(unks)
        g_tot += tot; g_gl += gl; g_to += to; g_un += un; g_am += am; g_uk += uk
        print(f"{item_id:<8} {tot:>6} {gl:>8} {to:>10} {un:>8} {am:>9} {uk:>8}")
    print("-" * 66)
    print(f"{'SUBTOTAL':<8} {g_tot:>6} {g_gl:>8} {g_to:>10} {g_un:>8} {g_am:>9} {g_uk:>8}")


def main() -> None:
    syllabary = load_key(BASE / "oaxaca_syllabary_key.tsv")
    clave_uno = load_key(BASE / "clave_uno_circular_key.tsv")

    run_group("System 1: Oaxaca Governor Syllabary (1.30–1.39)", ["1.30", "1.31", "1.32", "1.39"], syllabary)
    run_group("System 2: Clave uno circular (1.48, 1.71, 1.74)", ["1.48", "1.71", "1.74"], clave_uno)


if __name__ == "__main__":
    main()
