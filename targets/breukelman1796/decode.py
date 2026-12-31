#!/usr/bin/env python3
"""Deterministic decoder for Breukelman's 1796 four-layer cipher (NL-HaNA 2.01.08 inv. 343)."""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
KEY = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
TOKEN_RE = re.compile(r"\[(S|B|D|G|O):([^\]]+)\]")

DEFAULT_FILES = [
    "transcription_no1.txt",
    "transcription_no3.txt",
    "transcription_no4.txt",
    "transcription_no5.txt",
    "transcription_no6.txt",
    "transcription_noC.txt",
]


def decode_spelling(code: str):
    """Decode a Layer 1 dotted spelling run. Returns (text, ok)."""
    parts = [p for p in code.split(".") if p]
    out = []
    ok = True
    for p in parts:
        dbl = p.endswith("^")
        base = p[:-1] if dbl else p
        val = KEY["spelling"].get(base)
        if val is None:
            out.append(f"[{p}?]")
            ok = False
        else:
            out.append(val * 2 if dbl else val)
    return "".join(out), ok


def decode_digits(code: str):
    """Decode a Layer 3 capital-letter numeral run. Returns (text, ok)."""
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
    """Decode one tagged cipher token. Returns (plaintext_or_None, resolved_bool)."""
    if kind == "S":
        txt, ok = decode_spelling(code)
        return (txt if ok else None), ok
    if kind == "B":
        val = KEY["marin1787"].get(code)
        return val, (val is not None)
    if kind == "D":
        txt, ok = decode_digits(code)
        return (txt if ok else None), ok
    if kind == "G":
        val = KEY["grammar"].get(code)
        return val, (val is not None)
    if kind == "O":
        return None, False
    return None, False


def parse_lines(filename: str):
    """Yield (label, text) for non-comment lines in a transcription file."""
    path = HERE / filename
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            lbl, body = line.split(":", 1)
            yield lbl.strip(), body.strip()


def decode_line(body: str):
    """Decode one line, returning (decoded_text, total_cipher_words, open_holes)."""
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
        print(f"-- {fn}: {tot - hol}/{tot} cipher tokens resolved mechanically ({pct:.2f}%, {hol} open)")
    if len(files) > 1:
        gpct = 100.0 * (grand_total - grand_holes) / grand_total if grand_total else 0.0
        print(f"TOTAL: {grand_total - grand_holes}/{grand_total} cipher tokens resolved mechanically ({gpct:.2f}%, {grand_holes} open)")
    if check_mode:
        assert grand_total > 1000, f"Expected > 1000 cipher tokens, got {grand_total}"
        print("decode.py --check: OK")


if __name__ == "__main__":
    main()
