#!/usr/bin/env python3
"""Mechanically decode targets/este1585/transcription.txt with key.tsv (value_reading).

Careful with comment skipping: '#' is a cipher token (value 'i') in key.tsv,
so only real comment lines (starting with '# ' or lacking tabs) are skipped,
never data rows beginning with '#\\t'.
"""
from __future__ import annotations

from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
KEY_PATH = HERE / "key.tsv"
TRANSCRIPTION_PATH = HERE / "transcription.txt"
OUT_PATH = HERE / "decryption.txt"

HEADER = [
    "# este1585 - mechanical decryption of transcription.txt with the reading key (key.tsv, value_reading), line by line,",
    "# no correction. Updated 21 Dec 2026 (#2991): oob=(null), y=[Espagne], A=[fait], venT=[faire], L4 t4 M, L4 t32 y, L15 t24 venT.",
    "# Each line: tokens as token=value, then the letters. [word] = code word; ? = sign with no value; nulls give nothing (-).",
]


def load_key(path: Path) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        # Only skip prose comment lines; keep data rows such as "#\thash\ti\ti\t..."
        if raw.startswith("# ") or raw.strip() == "#" or "\t" not in raw:
            continue
        cols = raw.split("\t")
        token = cols[0]
        if token == "token":
            continue
        if len(cols) < 4:
            raise ValueError(f"Malformed key row: {raw!r}")
        mapping[token] = cols[3].strip()
    return mapping


def decode_token(tok: str, key: dict[str, str]) -> tuple[str, str]:
    val = key.get(tok)
    if val is None or val in ("(no value)", "(not in key)", "?"):
        return "?", "?"
    if val in ("(null)", ""):
        return "-", ""
    return val, val


def main() -> None:
    key = load_key(KEY_PATH)
    if key.get("#") != "i":
        raise SystemExit(f"Expected '#' -> 'i' in {KEY_PATH}, got {key.get('#')!r}")

    out_lines = list(HEADER)
    line_re = re.compile(r"^(L\d+)\s+(.*)$")
    for raw in TRANSCRIPTION_PATH.read_text(encoding="utf-8").splitlines():
        m = line_re.match(raw)
        if not m:
            continue
        label, body = m.group(1), m.group(2).strip()
        tokens = body.split()
        pairs: list[str] = []
        letters: list[str] = []
        for tok in tokens:
            disp, ch = decode_token(tok, key)
            pairs.append(f"{tok}={disp}")
            letters.append(ch)
        out_lines.append(f"{label:<5}" + " ".join(pairs))
        out_lines.append("     " + "".join(letters))

    OUT_PATH.write_text("\n".join(out_lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
