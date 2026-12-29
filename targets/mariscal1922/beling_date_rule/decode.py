#!/usr/bin/env python3
"""Deterministic decoder and self-check for mariscal1922/beling_date_rule."""
from __future__ import annotations
import argparse
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_keys(path: pathlib.Path | None = None) -> dict[str, dict[str, str]]:
    p = path or (HERE / "key.tsv")
    out: dict[str, dict[str, str]] = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        doc, dt, sa, wm, num, val = line.split("\t")
        out.setdefault(doc.strip(), {})[num.strip()] = val.strip()
    return out


def load_runs(path: pathlib.Path | None = None):
    p = path or (HERE / "transcription.txt")
    runs = []
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        doc, pg, rid, ct, ctx = line.split("\t", 4)
        runs.append((doc.strip(), pg.strip(), rid.strip(), ct.strip().split("-"), ctx.strip()))
    return runs


def reading_by_doc(path: pathlib.Path | None = None) -> dict[str, str]:
    p = path or (HERE / "reading.md")
    out: dict[str, list[str]] = {}
    cur = None
    for line in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^##\s+(DCXXI\.[0-9.]+)", line)
        if m:
            cur = m.group(1)
            out[cur] = []
            continue
        if cur and line.startswith("- **"):
            _, rhs = line.split("): ", 1)
            out[cur].append(rhs.strip())
    return {k: " ".join(v) for k, v in out.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    ks = load_keys()
    runs = load_runs()
    lines = [
        "# Mechanical decryption of mariscal1922/beling_date_rule using key.tsv (verbatim, no emendation)",
        "# Format: doc TAB run_id TAB cipher_tokens TAB mechanical_plaintext",
    ]
    for doc, _, rid, toks, _ in runs:
        dec = "".join(ks[doc][t] for t in toks)
        lines.append(f"{doc}\t{rid}\t{'-'.join(toks)}\t{dec}")
    produced = "\n".join(lines) + "\n"
    if args.check:
        expected = (HERE / "decryption.txt").read_text(encoding="utf-8")
        if produced != expected:
            print("MISMATCH between decode.py output and decryption.txt", file=sys.stderr)
            sys.exit(1)
        print(f"OK: decode.py reproduces decryption.txt ({len(runs)} runs, {sum(len(r[3]) for r in runs)} tokens)")
    else:
        sys.stdout.write(produced)


if __name__ == "__main__":
    main()
