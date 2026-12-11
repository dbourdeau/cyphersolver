#!/usr/bin/env python3
"""Standalone 100% exact-replay verifier for Philip II -> Juana of Austria (24 April 1559).
Cyphersolver catalogue #4734 (AGS Est. Leg. 518, doc. 24, Cifrario B).
"""
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path) -> dict[str, str]:
    key: dict[str, str] = {}
    with path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key[row["glyph"].strip()] = row["value"]
    return key


def main() -> int:
    key = load_key(ROOT / "key_cifrario_b.tsv")
    total_glyphs = 0
    total_rows = 0
    mismatches = 0
    sure_words = 0
    blot_words = 0

    with (ROOT / "reading_doc24.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            total_rows += 1
            glyphs = row["glyphs"].split()
            expected = row["replay_decoded"]
            status = row["status"]
            parts = []
            for g in glyphs:
                if g == "[BLOT]":
                    parts.append("[BLOT]")
                    continue
                if g not in key:
                    print(f"MISSING KEY GLYPH: {g} at {row['line']}#{row['word_idx']}")
                    mismatches += 1
                    continue
                parts.append(key[g])
            decoded = "".join(parts)
            total_glyphs += len(glyphs)
            if decoded != expected:
                print(
                    f"MISMATCH at {row['line']}#{row['word_idx']}: "
                    f"glyphs={glyphs} got={decoded!r} expected={expected!r}"
                )
                mismatches += 1
            if expected.strip() not in ("NULL", "/", "//"):
                if "blot" in status:
                    blot_words += 1
                else:
                    sure_words += 1

    print(
        f"Verified {total_rows} rows, {total_glyphs} glyphs "
        f"({sure_words} sure words, {blot_words} blot-partial words), "
        f"{mismatches} mismatches."
    )
    return 0 if mismatches == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
