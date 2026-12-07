#!/usr/bin/env python3
"""Deterministic decoder for Adriaan Paets to Gaspar Fagel, 1-2 Feb 1673 (NL-HaNA 3.01.18 inv. 385, scans 0029R-0031R).

Uses key.tsv (Alphabets 2 and 3 + 3 contemporarily glossed nomenclator codes from duplicate scan 0027L).
Unglossed 3-digit nomenclator codes remain as [NNN].
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        key[parts[0].strip()] = parts[1].strip()
    return key


def decode_token(tok: str, key: dict[str, str]) -> str:
    if tok in key:
        return key[tok]
    return f"[{tok}]"


def main() -> None:
    key = load_key(HERE / "key.tsv")
    out_lines = [
        "# Mechanical decryption of transcription_1673-02-01.txt via key.tsv",
        "# Contemporarily glossed nomenclator codes appear in {braces}; unglossed 3-digit codes in [brackets].",
        "",
    ]
    for raw in (HERE / "transcription_1673-02-01.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        rid, cue, nums = [x.strip() for x in raw.split("|", 2)]
        toks = [t for t in nums.replace(",", " ").split() if t]
        dec = "".join(decode_token(t, key) for t in toks)
        out_lines.append(f"{rid:6s} | {cue:32s} | {dec}")
    (HERE / "decryption_1673-02-01.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print("\n".join(out_lines))


if __name__ == "__main__":
    main()
