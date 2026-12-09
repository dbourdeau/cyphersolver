#!/usr/bin/env python3
"""Deterministic decoder for Simon Dörffler's 17 May 1689 despatch (R0003596_00502R-00503L).

Uses key.tsv (transcribed from Riksarkivet Chifferklaver vol. 3, III:20 by Mike German,
Steps Ventures, CC BY 4.0), then key_corrections.tsv (223 wie, 225 wir, exchanged in round 32). Nulls: 1-13, 155, >=349.
"""
import pathlib
import re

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


def main() -> None:
    key = load_key(HERE / "key.tsv")
    key.update(load_key(HERE / "key_corrections.tsv"))  # 223 wie, 225 wir (round 32)
    out_lines = [
        "# Raw mechanical decryption of transcription_1689-05-17.txt via key.tsv and key_corrections.tsv",
        "# Gutter-clipped tokens appear in [brackets]; clear-German bridges in {braces}.",
        "",
    ]
    for raw in (HERE / "transcription_1689-05-17.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        lid, body = [x.strip() for x in raw.split("|", 1)]
        dec = decode_line(body, key)
        out_lines.append(f"{lid:4s} | {dec}")
    (HERE / "decryption_1689-05-17.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print("\n".join(out_lines))


if __name__ == "__main__":
    main()
