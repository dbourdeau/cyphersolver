#!/usr/bin/env python3
"""Deterministic decoder and self-check for mina1922/beling_10_991_2."""
from __future__ import annotations
import argparse
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path | None = None) -> dict[str, str]:
    p = path or (HERE / "key.tsv")
    mp: dict[str, str] = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        mp[parts[0].strip()] = parts[1].strip()
    return mp


def load_runs(path: pathlib.Path | None = None):
    p = path or (HERE / "transcription.txt")
    runs = []
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        pg, rid, ct, ctx = line.split("\t", 3)
        runs.append((pg.strip(), rid.strip(), ct.strip().split("-"), ctx.strip()))
    return runs


def reading_text(path: pathlib.Path | None = None) -> str:
    p = path or (HERE / "reading.md")
    parts = []
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("- **"):
            _, rhs = line.split("): ", 1)
            parts.append(rhs.strip())
    return " ".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    k = load_key()
    runs = load_runs()
    lines = [
        "# Mechanical decryption of DCXXI.10.991.2 using key.tsv (verbatim, no emendation)",
        "# Format: run_id TAB cipher_tokens TAB mechanical_plaintext",
    ]
    for _, rid, toks, _ in runs:
        dec = "".join(k.get(t, "?") for t in toks)
        lines.append(f"{rid}\t{'-'.join(toks)}\t{dec}")
    produced = "\n".join(lines) + "\n"
    if args.check:
        expected = (HERE / "decryption.txt").read_text(encoding="utf-8")
        if produced != expected:
            print("MISMATCH between decode.py output and decryption.txt", file=sys.stderr)
            sys.exit(1)
        print(f"OK: decode.py reproduces decryption.txt ({len(runs)} runs, {sum(len(r[2]) for r in runs)} tokens)")
    else:
        sys.stdout.write(produced)


if __name__ == "__main__":
    main()
