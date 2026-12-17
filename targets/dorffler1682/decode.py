#!/usr/bin/env python3
"""Deterministic decoder for Simon Dörffler's despatches in this folder's top level:
6 December 1682 (R0003594_00304R) and 17 May 1689 (R0003596_00502R-00503L).

Uses key.tsv (transcribed from Riksarkivet Chifferklaver vol. 3, III:20 by Mike German,
Steps Ventures, CC BY 4.0), then key_corrections.tsv (223 wie, 225 wir, exchanged in round 32). Nulls: 1-13, 155, >=349.
Gutter-clipped tokens (written with a trailing ~, only in the 1689 transcription) decode in [brackets].

The 17 May 1689 despatch had its own copy of this script in targets/dorffler1689/ until that folder was merged
here (10 Dec 2026); the two scripts differed only in the ~ handling and the file names. The other despatches
(p303/, p386/, v101p209/, p540/, v103p17/) keep their own decode.py.

    python3 decode.py              decode both
    python3 decode.py 1689-05-17   decode one
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent

DESPATCHES = {
    "1682-12-06": "# Clear-German/Latin bridges appear in {braces}.",
    "1689-05-17": "# Gutter-clipped tokens appear in [brackets]; clear-German bridges in {braces}.",
}


def load_key(path: pathlib.Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        key[parts[0].strip()] = parts[1].strip()
    return key


def decode_token(tok: str, key: dict[str, str]) -> str:
    clipped = tok.endswith("~")
    num_s = tok.rstrip("~")
    if num_s in key:
        val = key[num_s]
        return f"[{val}]" if clipped else val
    n = int(num_s)
    if 1 <= n <= 13 or n == 155 or n >= 349:
        return ""
    return f"[?{tok}]"


def decode_line(body: str, key: dict[str, str]) -> str:
    out: list[str] = []
    for part in re.split(r"(\{[^}]+\})", body):
        if not part.strip():
            continue
        if part.startswith("{") and part.endswith("}"):
            out.append(f" {part} ")
        else:
            toks = [t for t in re.split(r"[.\s]+", part.strip()) if t]
            out.append("".join(decode_token(t, key) for t in toks))
    return "".join(out).strip()


def decode(date: str, key: dict[str, str]) -> list[str]:
    out_lines = [
        f"# Raw mechanical decryption of transcription_{date}.txt via key.tsv and key_corrections.tsv",
        DESPATCHES[date],
        "",
    ]
    for raw in (HERE / f"transcription_{date}.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        lid, body = [x.strip() for x in raw.split("|", 1)]
        dec = decode_line(body, key)
        out_lines.append(f"{lid:4s} | {dec}")
    (HERE / f"decryption_{date}.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    return out_lines


def main() -> None:
    key = load_key(HERE / "key.tsv")
    key.update(load_key(HERE / "key_corrections.tsv"))  # 223 wie, 225 wir (round 32)
    for date in sys.argv[1:] or list(DESPATCHES):
        print("\n".join(decode(date, key)))
        print()


if __name__ == "__main__":
    main()
