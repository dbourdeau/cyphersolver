#!/usr/bin/env python3
"""Deterministic decoder and self-check for De Sturler's 1796-1797 Berlin cipher (NL-HaNA 2.01.08 inv. 252 & 253).

Usage:
    python3 decode.py                # decode transcription_no92.txt
    python3 decode.py --check        # verify key.json, worked example Dresden, paired tokens, and reading_lines.txt
    python3 decode.py --strict       # alias for --check
    python3 decode.py <file>         # decode another tagged transcription file in this folder
"""
import argparse
import json
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
KEY = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
TOKEN_RE = re.compile(r"\[(S|N|C|P|D|O):([^\]]+)\]")
SPAN_RE = re.compile(r"⟦([^⟧]+)⟧")
# 367: blank slot on inv. 252 scan 0346 (value from the 1797 clerk gloss). 438: its cover word Canards also stands
# for 45 Argent on scan 0344, so the booklet alone does not settle it (the clerk gloss does).
BOOKLET_ONLY_EXCLUDED = {"367", "438"}


def _fold(s: str) -> str:
    out = []
    for c in unicodedata.normalize("NFD", s.lower()):
        if c.isascii() and c.isalpha():
            out.append({"v": "u", "j": "i"}.get(c, c))
    return "".join(out)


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


def decode_token(kind: str, code: str):
    if kind == "S":
        txt, ok = decode_spelling(code)
        return (txt if ok else None), ok
    if kind == "N":
        val = KEY["nomenclator_numbers"].get(code)
        return val, (val is not None)
    if kind == "C":
        val = KEY["cover_words"].get(code)
        return val, (val is not None)
    if kind == "P":
        if "+" not in code:
            return None, False
        cw, num = code.split("+", 1)
        v_cw = KEY["cover_words"].get(cw)
        v_num = KEY["nomenclator_numbers"].get(num)
        if v_cw is not None and v_num is not None and v_cw == v_num:
            return v_num, True
        return None, False
    if kind == "D":
        # Pair whose number is not the booklet number of its cover word: the cover word gives the
        # entry, the number is the writer's slip (key.json number_slips). Never counted as resolved.
        return KEY["cover_words"].get(code.split("+", 1)[0]), False
    return None, False


def token_entry_id(kind: str, code: str):
    """Canonical nomenclator entry id (or None for spelling runs)."""
    if kind == "S":
        return None
    if kind == "N" or kind == "O":
        return code
    if kind == "P":
        return code.split("+", 1)[1]
    if kind == "D":
        return KEY["number_slips"][code].split(".", 1)[0]
    if kind == "C":
        # Map cover word to its entry number in key_booklet_provenance / nomenclator_numbers
        val = KEY["cover_words"].get(code)
        for num, v in KEY["nomenclator_numbers"].items():
            if v == val:
                return num
        return code
    return None


def parse_lines(filename: str):
    path = pathlib.Path(filename)
    if not path.is_absolute():
        cand = HERE / filename
        if cand.exists():
            path = cand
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
        return f"[{val}]" if kind == "D" and val else "[..]"

    decoded = TOKEN_RE.sub(repl, body)
    return decoded, total, holes


def _matches_with_polyphony(kind: str, code: str, mech_val: str, read_val: str) -> bool:
    if _fold(mech_val) == _fold(read_val):
        return True
    if kind == "S":
        parts = [p for p in code.split(".") if p]
        rf = _fold(read_val)
        if len(parts) != len(rf):
            return False
        poly = KEY.get("spelling_polyphony", {})
        for p, rc in zip(parts, rf):
            allowed = {_fold(KEY["spelling"][p])} | {_fold(a) for a in poly.get(p, [])}
            if rc not in allowed:
                return False
        return True
    return False


def run_check() -> int:
    errors = []

    # 1. Verify 3-column homophonic spelling table structure (inv. 252 scan 0353)
    expected_alpha = "abcdefghiklmnopqrstuvxyz"  # 24-letter French alphabet: I/J and V/W merged
    spelling = KEY["spelling"]
    if len(spelling) != 72:
        errors.append(f"spelling table has {len(spelling)} entries, expected 72")
    for idx, ch in enumerate(expected_alpha):
        for col in (7, 31, 55):
            k = str(col + idx)
            if spelling.get(k) != ch:
                errors.append(f"spelling[{k}] = {spelling.get(k)!r}, expected {ch!r}")

    # 2. Verify worked example from inv. 252 scan 0352 (Dresden = 10.71.35.24.34.59.19)
    ex_val, ex_ok = decode_spelling("10.71.35.24.34.59.19")
    if not ex_ok or ex_val != "dresden":
        errors.append(f"worked example Dresden decoded as {ex_val!r} (ok={ex_ok})")

    # 3. Verify transcription_no92.txt against key.json and reading_lines.txt
    trans_lines = list(parse_lines("transcription_no92.txt"))
    read_lines = dict(parse_lines("reading_lines.txt"))
    if [lbl for lbl, _ in trans_lines] != list(read_lines.keys()):
        errors.append("line labels differ between transcription_no92.txt and reading_lines.txt")

    total = 0
    resolved = 0
    booklet_only = 0
    holes = 0
    distinct_tags = set()
    distinct_nom_entries = set()

    for lbl, body in trans_lines:
        rbody = read_lines.get(lbl, "")
        rspans = SPAN_RE.findall(rbody)
        tokens = list(TOKEN_RE.finditer(body))
        if len(tokens) != len(rspans):
            errors.append(f"{lbl}: {len(tokens)} cipher token(s) vs {len(rspans)} reading span(s)")
            continue
        for m, rval in zip(tokens, rspans):
            kind, code = m.group(1), m.group(2)
            total += 1
            distinct_tags.add(f"{kind}:{code}")
            eid = token_entry_id(kind, code)
            if eid is not None:
                distinct_nom_entries.add(eid)
            val, ok = decode_token(kind, code)
            if kind == "O":
                holes += 1
                if rval.strip() != "[..]":
                    errors.append(f"{lbl} [{kind}:{code}]: open token reading is {rval!r}, expected '[..]'")
            elif kind == "D":
                holes += 1
                cw, num = code.split("+", 1)
                entry = KEY["nomenclator_numbers"].get(eid)
                if code not in KEY["number_slips"] or val is None or val != entry:
                    errors.append(f"{lbl} [{kind}:{code}]: cover word gives {val!r}, entry {eid} gives {entry!r}")
                if KEY["nomenclator_numbers"].get(num) == val:
                    errors.append(f"{lbl} [{kind}:{code}]: number agrees with the cover word, use [P:...]")
                if rval.strip() != f"[{val}]":
                    errors.append(f"{lbl} [{kind}:{code}]: marked reading is {rval!r}, expected '[{val}]'")
            else:
                if not ok or val is None:
                    errors.append(f"{lbl} [{kind}:{code}]: failed to decode")
                else:
                    resolved += 1
                    if eid not in BOOKLET_ONLY_EXCLUDED:
                        booklet_only += 1
                    if not _matches_with_polyphony(kind, code, val, rval):
                        errors.append(f"{lbl} [{kind}:{code}]: mechanical {val!r} != reading {rval!r}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    print(
        f"OK: spelling table 72/72 (I/J and V/W merged); worked example Dresden = {ex_val}; "
        f"Dispatch N° 92: {resolved}/{total} ({100.0*resolved/total:.1f}%) resolved mechanically, "
        f"{booklet_only}/{total} ({100.0*booklet_only/total:.1f}%) from inv. 252 booklet alone, "
        f"{holes} holes (open cover word Carlovingien; number slip poulardes 340 for 440), {len(distinct_tags)} distinct tagged tokens, "
        f"{len(distinct_nom_entries)} distinct nomenclator entries."
    )
    return 0


def main():
    ap = argparse.ArgumentParser(description="Deterministic decoder for desturler1797.")
    ap.add_argument("--check", "--strict", dest="check", action="store_true",
                    help="Run key, worked-example, and transcription-to-reading verification.")
    ap.add_argument("files", nargs="*", help="Transcription files to decode (default: transcription_no92.txt)")
    args = ap.parse_args()

    if args.check:
        sys.exit(run_check())

    files = args.files or ["transcription_no92.txt"]
    for fn in files:
        tot = 0
        hol = 0
        for lbl, body in parse_lines(fn):
            dec, t, h = decode_line(body)
            tot += t
            hol += h
            print(f"{lbl:8s} {dec}")
        pct = 100.0 * (tot - hol) / tot if tot else 0.0
        print(f"-- {fn}: {tot - hol}/{tot} cipher tokens resolved mechanically ({pct:.2f}%, {hol} open)")


if __name__ == "__main__":
    main()
