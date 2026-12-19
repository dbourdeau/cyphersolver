#!/usr/bin/env python3
"""Deterministic replay script for calvelli1538 (Catalogue 2336)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {
    "transcription": "transcription.txt",
    "key": "key.tsv",
    "reading": "reading_lines.tsv",
}


def load_key(path: Path | None = None) -> dict[str, str]:
    p = path or (HERE / "key.tsv")
    key: dict[str, str] = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if parts[0] == "code":
            continue
        code, val = parts[0], parts[1]
        key[code] = "" if val == "?" else val
    return key


def mechanical() -> list[tuple[str, list[tuple[str, str]]]]:
    key = load_key()
    out: list[tuple[str, list[tuple[str, str]]]] = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        label, body = line.split("\t", 1)
        toks = body.split()
        units = [(t, key.get(t, "")) for t in toks]
        out.append((label, [units]))
    return out


def reading() -> dict[str, str]:
    out: dict[str, str] = {}
    for line in (HERE / "reading_lines.tsv").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if parts[0] == "line":
            continue
        out[parts[0]] = parts[3]
    return out


def main() -> None:
    for label, units in mechanical():
        dec = "".join(v if v else "?" for _, v in units[0])
        print(f"{label}\t{dec}")


if __name__ == "__main__":
    main()
