#!/usr/bin/env python3
"""Deterministic decoder for five cipher pages of Simon Dörffler's despatch of 6 December 1682
(R0003594_00301 right, 00302 left and right, 00303 left, 00304 left).

Uses key.tsv (transcribed from Riksarkivet Chifferklaver vol. 3, III:20 by Mike German,
Steps Ventures, CC BY 4.0), then key_corrections.tsv, which exchanges two of its
values (223 wie, 225 wir). Nulls: 1-13, 155, >=349. A group partly hidden by the binding
(written with a trailing ~) is printed as [~].
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
NAME = "1682-12-06"


def load_key(path: pathlib.Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        key[parts[0].strip()] = parts[1].strip()
    return key


def decode_token(tok: str, key: dict[str, str]) -> str:
    if tok.endswith("~"):
        return "[~]"
    if tok in key:
        return key[tok]
    n = int(tok)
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
    key = load_key(HERE.parent / "key.tsv")
    key.update(load_key(HERE.parent / "key_corrections.tsv"))
    out_lines = [
        f"# Raw mechanical decryption of transcription_{NAME}.txt via key.tsv and key_corrections.tsv",
        "# Clear-German bridges appear in {braces}; [~] is a group partly hidden by the binding.",
        "",
    ]
    for raw in (HERE / f"transcription_{NAME}.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        lid, body = [x.strip() for x in raw.split("|", 1)]
        dec = decode_line(body, key)
        out_lines.append(f"{lid:4s} | {dec}")
    (HERE / f"decryption_{NAME}.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print("\n".join(out_lines))


if __name__ == "__main__":
    main()
