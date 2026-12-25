#!/usr/bin/env python3
"""Standalone replay and consistency verifier for targets/palm1727 (DECODE R7927).

Verifies:
  1. 100% token parity between ct.txt and groups.txt (185 cipher tokens).
  2. Exact 24-letter parity-interleaved boustrophedon rule on every attested code in 1..48.
  3. Byte-for-byte replay of key.tsv onto ct.txt against decryption.txt.
"""
from __future__ import annotations

import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ALF24 = "abcdefghiklmnopqrstuvwxz"


def load_key(path: pathlib.Path) -> tuple[dict[str, str], dict[str, str]]:
    vals: dict[str, str] = {}
    cats: dict[str, str] = {}
    with path.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            code = row["code"].strip()
            vals[code] = row["value"]
            cats[code] = row["category"].strip()
    return vals, cats


def check_boustrophedon(vals: dict[str, str]) -> None:
    expected: dict[str, str] = {}
    for i in range(12):
        expected[str(2 * (i + 1))] = ALF24[i]        # Row 1 even ascending: 2..24 = a..m
        expected[str(23 - 2 * i)] = ALF24[12 + i]    # Row 1 odd descending: 23..1 = n..z
        expected[str(25 + 2 * i)] = ALF24[i]         # Row 2 odd ascending:  25..47 = a..m
        expected[str(48 - 2 * i)] = ALF24[12 + i]    # Row 2 even descending: 48..26 = n..z
    for code, exp in expected.items():
        got = vals.get(code)
        assert got == exp, f"Boustrophedon mismatch at {code}: expected {exp!r}, got {got!r}"


def replay_ct(ct_text: str, vals: dict[str, str], cats: dict[str, str]) -> tuple[str, list[str]]:
    out_lines: list[str] = []
    cipher_tokens: list[str] = []
    for ln in ct_text.splitlines():
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        parts: list[str] = []
        buf: list[str] = []
        for tok in s.split():
            if tok.isdigit():
                cipher_tokens.append(tok)
                cat = cats.get(tok, "open")
                if cat == "null":
                    continue
                if cat == "letter":
                    buf.append(vals[tok])
                else:
                    if buf:
                        parts.append("".join(buf))
                        buf = []
                    parts.append(f"[{tok}]")
            else:
                if buf:
                    parts.append("".join(buf))
                    buf = []
                parts.append(tok)
        if buf:
            parts.append("".join(buf))
        out_lines.append(" ".join(parts))
    return "\n".join(out_lines) + "\n", cipher_tokens


def main() -> int:
    vals, cats = load_key(HERE / "key.tsv")
    check_boustrophedon(vals)

    ct_text = (HERE / "ct.txt").read_text(encoding="utf-8")
    groups = (HERE / "groups.txt").read_text(encoding="utf-8").split()
    decoded, ct_tokens = replay_ct(ct_text, vals, cats)

    assert ct_tokens == groups, (
        f"Token parity mismatch: ct.txt has {len(ct_tokens)} tokens, groups.txt has {len(groups)}"
    )

    dec_path = HERE / "decryption.txt"
    if "--write" in sys.argv:
        dec_path.write_text(decoded, encoding="utf-8")
        print(f"Wrote {dec_path.name}")
    else:
        actual = dec_path.read_text(encoding="utf-8")
        assert actual == decoded, "decryption.txt does not match exact replay of key.tsv on ct.txt"

    n_tok = len(ct_tokens)
    n_let = sum(1 for t in ct_tokens if cats.get(t) == "letter")
    n_nul = sum(1 for t in ct_tokens if cats.get(t) == "null")
    n_opn = sum(1 for t in ct_tokens if cats.get(t) == "open")
    print(f"OK: {n_tok}/{n_tok} token parity (ct.txt == groups.txt), 48/48 boustrophedon rule intact")
    print(f"Decoded: {n_let + n_nul}/{n_tok} ({(n_let + n_nul)/n_tok:.1%}) [letters={n_let}, nulls={n_nul}, open={n_opn}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
