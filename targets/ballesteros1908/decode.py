#!/usr/bin/env python3
"""Deterministic replay decoder for targets/ballesteros1908/ (catalogue #11489).

Usage:
    python3 targets/ballesteros1908/decode.py            # write decryption.txt & print summary
    python3 targets/ballesteros1908/decode.py --counts   # print per-telegram token statistics
"""
import argparse
import pathlib
import re
import sys


def load_key(path: pathlib.Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        code, val = parts[0].strip(), parts[1].strip()
        if code in key:
            raise ValueError(f"Duplicate key code: {code}")
        key[code] = val
    return key


def decode_body(line: str, key: dict[str, str]) -> tuple[str, int, int, list[str]]:
    total = 0
    mapped = 0
    unmapped: list[str] = []

    def repl(m: re.Match[str]) -> str:
        nonlocal total, mapped
        toks = m.group(1).split()
        out = []
        for tok in toks:
            total += 1
            if tok in key:
                mapped += 1
                out.append(key[tok])
            else:
                unmapped.append(tok)
                out.append(f"[{tok}]")
        return "{" + "".join(out) + "}"

    decoded = re.sub(r"\[([0-9 ]+)\]", repl, line)
    return decoded, total, mapped, unmapped


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--counts", action="store_true", help="Print per-telegram counts")
    ap.add_argument("--check", action="store_true", help="Verify decryption.txt matches deterministic decode")
    args = ap.parse_args()

    tdir = pathlib.Path(__file__).resolve().parent
    key = load_key(tdir / "key.tsv")
    trans = (tdir / "transcription.txt").read_text(encoding="utf-8").splitlines()

    out_lines = [
        "# Deterministic decode of targets/ballesteros1908/transcription.txt via key.tsv",
        "# Clear Spanish text outside {...}; decoded cipher runs inside {...}.",
        "",
    ]
    cur_id = None
    grand_tot = 0
    grand_map = 0
    grand_unmap: list[str] = []
    per_t: list[tuple[str, int, int, list[str]]] = []

    for line in trans:
        if line.startswith("## "):
            cur_id = line.split()[1]
            out_lines.append(line)
        elif line.startswith("#") or not line.strip():
            continue
        else:
            dec, tot, mp, unm = decode_body(line, key)
            out_lines.append(dec)
            out_lines.append("")
            grand_tot += tot
            grand_map += mp
            grand_unmap.extend(unm)
            if cur_id:
                per_t.append((cur_id, tot, mp, unm))

    rendered = "\n".join(out_lines) + "\n"
    dec_path = tdir / "decryption.txt"
    if args.check:
        if not dec_path.exists() or dec_path.read_text(encoding="utf-8") != rendered:
            print("FAIL: decryption.txt differs from deterministic replay", file=sys.stderr)
            return 1
    else:
        dec_path.write_text(rendered, encoding="utf-8")

    if args.counts:
        for tid, tot, mp, unm in per_t:
            print(f"  {tid}: {mp}/{tot} mapped ({100.0*mp/tot:.1f}%) unmapped={unm}")
    print(f"Total: {len(per_t)} telegrams, {grand_map}/{grand_tot} tokens mapped ({100.0*grand_map/grand_tot:.2f}%), unmapped={len(grand_unmap)}")
    return 0 if not grand_unmap else 1


if __name__ == "__main__":
    raise SystemExit(main())
