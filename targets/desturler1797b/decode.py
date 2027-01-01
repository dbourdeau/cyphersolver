#!/usr/bin/env python3
"""Deterministic 5-layer decoder for De Sturler's System B (NL-HaNA 2.01.08 inv. 252/253, 1797)."""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
KEY = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
TOKEN_RE = re.compile(r"\[(B|N|S|G|D|O):([^\]]+)\]")

DEFAULT_FILES = [
    "transcription_no11.txt",
    "transcription_no12.txt",
    "transcription_no22.txt",
    "transcription_sr07oct.txt",
]


def decode_spelling(code: str):
    parts = [p for p in code.split(".") if p]
    out = []
    ok = True
    for p in parts:
        val = KEY["spelling"].get(p)
        if val is None:
            out.append(f"[{p}?]")
            ok = False
        else:
            out.append(val)
    return "".join(out), ok


def decode_digits(code: str):
    out = []
    ok = True
    for ch in code:
        if ch == ".":
            continue
        val = KEY["digits"].get(ch)
        if val is None:
            out.append(f"[{ch}?]")
            ok = False
        else:
            out.append(val)
    return "".join(out), ok


def decode_token(kind: str, code: str):
    if kind == "B":
        val = KEY["marin1786"].get(code)
        return val, (val is not None)
    if kind == "N":
        val = KEY["nomenclator"].get(code)
        return val, (val is not None)
    if kind == "S":
        txt, ok = decode_spelling(code)
        return (txt if ok else None), ok
    if kind == "G":
        val = KEY["grammar"].get(code)
        return val, (val is not None)
    if kind == "D":
        txt, ok = decode_digits(code)
        return (txt if ok else None), ok
    if kind == "O":
        return None, False
    return None, False


def parse_lines(filename: str):
    path = HERE / filename
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            lbl, body = line.split(":", 1)
            yield lbl.strip(), body.strip()


def decode_line(body: str):
    total = 0
    holes = 0

    def repl(m):
        nonlocal total, holes
        kind, code = m.group(1), m.group(2)
        total += 1
        val, ok = decode_token(kind, code)
        if ok and val is not None:
            return val
        holes += 1
        return "[..]"

    decoded = TOKEN_RE.sub(repl, body)
    return decoded, total, holes


def main():
    args = [a for a in sys.argv[1:] if a != "--check"]
    check_mode = "--check" in sys.argv[1:]
    files = args or DEFAULT_FILES
    grand_total = 0
    grand_holes = 0
    for fn in files:
        if not check_mode:
            print(f"=== {fn} ===")
        tot = 0
        hol = 0
        for lbl, body in parse_lines(fn):
            dec, t, h = decode_line(body)
            tot += t
            hol += h
            if not check_mode:
                print(f"{lbl:9s} {dec}")
        grand_total += tot
        grand_holes += hol
        pct = 100.0 * (tot - hol) / tot if tot else 0.0
        print(f"-- {fn}: {tot - hol}/{tot} cipher tokens resolved mechanically ({pct:.2f}%, {hol} unmapped)")
    if len(files) > 1:
        gpct = 100.0 * (grand_total - grand_holes) / grand_total if grand_total else 0.0
        print(f"TOTAL: {grand_total - grand_holes}/{grand_total} cipher tokens resolved mechanically ({gpct:.2f}%, {grand_holes} unmapped)")
    if check_mode:
        assert grand_total > 200, f"Expected > 200 cipher tokens, got {grand_total}"
        assert grand_holes <= 5, f"Unexpected unmapped count: {grand_holes}"
        print("decode.py --check: OK")


if __name__ == "__main__":
    main()
