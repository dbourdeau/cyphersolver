#!/usr/bin/env python3
"""Mechanical decoder and cipher-word counter for DECODE R4339 (targets/oxenstierna1633).

Reads key.tsv and transcription_r4339.txt with zero hardcoded readings and produces
decode_r4339.txt strictly by applying key.tsv token by token. Also reports exact
automated counts of sure cipher words and holes across every cipher group in R4339.

Usage:
  python3 targets/oxenstierna1633/scripts/decode_r4339.py           # print stats + preview
  python3 targets/oxenstierna1633/scripts/decode_r4339.py --write   # write decode_r4339.txt
  python3 targets/oxenstierna1633/scripts/decode_r4339.py --check   # verify decode_r4339.txt
"""
from __future__ import annotations

import argparse
import collections
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent
KEY_PATH = TARGET / "key.tsv"
TX_PATH = TARGET / "transcription_r4339.txt"
OUT_PATH = TARGET / "decode_r4339.txt"

RUN_RE = re.compile(r"^\d{2}(?:\.\d{2})+$")
WRAP_RE = re.compile(r"<<([^>\n]+)-\n([A-Z0-9_]+\s+)-([^>\n]+)>>")
GROUP_RE = re.compile(r"<<([^>\n]+)>>")


def load_key(path: pathlib.Path) -> tuple[dict[str, tuple[str, str]], dict[str, str], dict[str, tuple[str, str, str]]]:
    letters: dict[str, tuple[str, str]] = {}
    nulls: dict[str, str] = {}
    words: dict[str, tuple[str, str, str]] = {}
    with path.open(encoding="utf-8") as fh:
        rows = (line for line in fh if line.strip() and not line.lstrip().startswith("#"))
        reader = csv.DictReader(rows, delimiter="\t")
        for row in reader:
            code = row["code"].strip()
            kind = row["kind"].strip()
            val = row["value"].strip()
            grade = row["grade"].strip()
            if kind == "letter":
                letters[code] = (val, grade)
            elif kind == "null":
                nulls[code] = grade
            elif kind in ("nomenclator", "function"):
                words[code] = (val, grade, kind)
    return letters, nulls, words


def decode_group(
    raw: str,
    letters: dict[str, tuple[str, str]],
    nulls: dict[str, str],
    words: dict[str, tuple[str, str, str]],
) -> dict[str, object]:
    """Mechanically decode one cipher group using key.tsv only."""
    if RUN_RE.match(raw):
        toks = raw.split(".")
        pieces: list[str] = []
        unknown_toks: list[str] = []
        glossed_toks = 0
        inferred_toks = 0
        null_toks = 0
        for tok in toks:
            if tok in nulls:
                null_toks += 1
                if nulls[tok] == "glossed":
                    glossed_toks += 1
                else:
                    inferred_toks += 1
            elif tok in letters:
                val, grade = letters[tok]
                pieces.append(f"({val})" if "/" in val else val)
                if grade == "glossed":
                    glossed_toks += 1
                else:
                    inferred_toks += 1
            else:
                unknown_toks.append(tok)
                pieces.append(f"[?{tok}]")
        decoded = "".join(pieces)
        complete = len(unknown_toks) == 0
        return {
            "raw": raw,
            "kind": "two-digit-run",
            "rendered": "{" + decoded + "}",
            "decoded": decoded,
            "complete": complete,
            "unknown_toks": unknown_toks,
            "n_tokens": len(toks),
            "glossed_toks": glossed_toks,
            "inferred_toks": inferred_toks,
            "null_toks": null_toks,
            "grade": "mixed" if complete else "partial",
        }

    if "^" in raw:
        base, suffix = raw.split("^", 1)
    else:
        base, suffix = raw, ""

    if base in words:
        val, grade, kind = words[base]
        rendered = "{" + val + ("^" + suffix if suffix else "") + "}"
        return {
            "raw": raw,
            "base": base,
            "suffix": suffix,
            "kind": kind,
            "rendered": rendered,
            "decoded": val + ("^" + suffix if suffix else ""),
            "complete": True,
            "unknown_toks": [],
            "n_tokens": 1,
            "glossed_toks": 1 if grade == "glossed" else 0,
            "inferred_toks": 0 if grade == "glossed" else 1,
            "null_toks": 0,
            "grade": grade,
        }

    rendered = f"[?{base}]" + (f"^{suffix}" if suffix else "")
    return {
        "raw": raw,
        "base": base,
        "suffix": suffix,
        "kind": "unvalued-code",
        "rendered": rendered,
        "decoded": rendered,
        "complete": False,
        "unknown_toks": [base],
        "n_tokens": 1,
        "glossed_toks": 0,
        "inferred_toks": 0,
        "null_toks": 0,
        "grade": "unvalued",
    }


def run_decode() -> tuple[str, dict[str, object]]:
    letters, nulls, words = load_key(KEY_PATH)
    raw_tx = TX_PATH.read_text(encoding="utf-8")

    # Join line-wrapped two-digit runs onto the first line while keeping the second line label.
    def _join_wrap(m: re.Match[str]) -> str:
        first, next_prefix, second = m.group(1), m.group(2), m.group(3)
        joined = first.rstrip(".") + "." + second.lstrip(".")
        return f"<<{joined}>>\n{next_prefix}[cont.]"

    joined_tx = WRAP_RE.sub(_join_wrap, raw_tx)

    out_lines: list[str] = [
        "# Unedited mechanical decode of DECODE R4339 (27 June 1633 OS, Lubeck).",
        "# Generated strictly by scripts/decode_r4339.py applying key.tsv to transcription_r4339.txt.",
        "# Zero manual edits, zero forced nomenclator guesses. Conventions:",
        "#   {word}     = cipher group decoded mechanically from key.tsv (nulls dropped; (v/w) marks homophone value v/w).",
        "#   [?code]    = cipher code or two-digit token with no entry in key.tsv (counted as a hole).",
        "#   [cont.]    = line wrap point where a hyphen-split two-digit run was joined on the preceding line.",
        "",
    ]

    records: list[dict[str, object]] = []
    for line in joined_tx.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("=="):
            out_lines.append("")
            out_lines.append(stripped)
            continue
        parts = line.split(None, 1)
        line_id = parts[0]
        body = parts[1] if len(parts) > 1 else ""

        def _repl(m: re.Match[str]) -> str:
            info = decode_group(m.group(1), letters, nulls, words)
            info["line"] = line_id
            records.append(info)
            return str(info["rendered"])

        decoded_body = GROUP_RE.sub(_repl, body)
        out_lines.append(f"{line_id:8s}{decoded_body}")

    # Aggregate statistics across ALL cipher words/groups in R4339.
    total_groups = len(records)
    runs = [r for r in records if r["kind"] == "two-digit-run"]
    runs_complete = [r for r in runs if r["complete"]]
    runs_incomplete = [r for r in runs if not r["complete"]]
    nom_resolved = [r for r in records if r["kind"] == "nomenclator" and r["complete"]]
    func_resolved = [r for r in records if r["kind"] == "function" and r["complete"]]
    unvalued = [r for r in records if r["kind"] == "unvalued-code"]

    # Sure cipher words: every group decoded completely by key.tsv (0 unknown tokens).
    # Note: 73.62.32.26.19.20.18 has unvalued token [?18] and extra 20=m, so it is counted as a hole.
    sure_words = sum(1 for r in records if r["complete"])
    holes = total_groups - sure_words

    # Glossed-only counts (ignoring inferred letters/nulls):
    run_tokens_total = sum(int(r["n_tokens"]) for r in runs)
    run_tokens_glossed = sum(int(r["glossed_toks"]) for r in runs)
    run_tokens_inferred = sum(int(r["inferred_toks"]) for r in runs)
    run_tokens_unknown = sum(len(r["unknown_toks"]) for r in runs)

    all_tokens_total = sum(int(r["n_tokens"]) for r in records)
    all_tokens_decoded = all_tokens_total - run_tokens_unknown - len(unvalued)
    all_tokens_glossed = sum(int(r["glossed_toks"]) for r in records)

    unvalued_counter = collections.Counter(str(r["base"]) for r in unvalued)
    resolved_nom_counter = collections.Counter(str(r["base"]) for r in nom_resolved)
    resolved_func_counter = collections.Counter(str(r["base"]) for r in func_resolved)

    stats: dict[str, object] = {
        "total_cipher_words": total_groups,
        "sure_cipher_words": sure_words,
        "holes": holes,
        "read_share": round(sure_words / total_groups, 4) if total_groups else 0.0,
        "runs_total": len(runs),
        "runs_complete": len(runs_complete),
        "runs_incomplete": len(runs_incomplete),
        "nom_resolved_occ": len(nom_resolved),
        "nom_resolved_types": len(resolved_nom_counter),
        "func_resolved_occ": len(func_resolved),
        "func_resolved_types": len(resolved_func_counter),
        "unvalued_occ": len(unvalued),
        "unvalued_types": len(unvalued_counter),
        "run_tokens_total": run_tokens_total,
        "run_tokens_glossed": run_tokens_glossed,
        "run_tokens_inferred": run_tokens_inferred,
        "run_tokens_unknown": run_tokens_unknown,
        "all_tokens_total": all_tokens_total,
        "all_tokens_decoded": all_tokens_decoded,
        "all_tokens_glossed": all_tokens_glossed,
        "unvalued_counts": dict(sorted(unvalued_counter.items())),
        "resolved_nom_counts": dict(sorted(resolved_nom_counter.items())),
        "resolved_func_counts": dict(sorted(resolved_func_counter.items())),
        "runs": runs,
    }
    return "\n".join(out_lines) + "\n", stats


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="Write decode_r4339.txt")
    ap.add_argument("--check", action="store_true", help="Verify decode_r4339.txt matches generated output")
    args = ap.parse_args(argv)

    text, st = run_decode()

    if args.write:
        OUT_PATH.write_text(text, encoding="utf-8")
        print(f"Wrote {OUT_PATH.relative_to(TARGET.parent.parent)}")

    if args.check:
        if not OUT_PATH.exists():
            print(f"ERROR: {OUT_PATH} does not exist", file=sys.stderr)
            return 1
        existing = OUT_PATH.read_text(encoding="utf-8")
        if existing != text:
            print(f"ERROR: {OUT_PATH} does not match mechanical decode output", file=sys.stderr)
            return 1
        print("OK: decode_r4339.txt matches mechanical output byte-for-byte.")

    print("=== R4339 Mechanical Decode Summary (all scanned pages: P1, P2, P3 Postscriptum) ===")
    print(f"Total cipher words/groups : {st['total_cipher_words']}")
    print(f"  Two-digit letter runs   : {st['runs_total']} ({st['runs_complete']} complete, {st['runs_incomplete']} with hole)")
    print(f"  Glossed nomenclator     : {st['nom_resolved_occ']} occurrences ({st['nom_resolved_types']} distinct codes)")
    print(f"  Glossed function codes  : {st['func_resolved_occ']} occurrences ({st['func_resolved_types']} distinct codes)")
    print(f"  Unvalued codes (holes)  : {st['unvalued_occ']} occurrences ({st['unvalued_types']} distinct codes)")
    print(f"Sure cipher words         : {st['sure_cipher_words']} / {st['total_cipher_words']} ({100 * float(st['read_share']):.1f}%)")
    print(f"Total holes (groups)      : {st['holes']} ({st['unvalued_occ']} unvalued codes + {st['runs_incomplete']} partial run)")
    print(f"Two-digit run tokens      : {st['run_tokens_total']} total "
          f"({st['run_tokens_glossed']} glossed [{100 * int(st['run_tokens_glossed']) / int(st['run_tokens_total']):.1f}%], "
          f"{st['run_tokens_inferred']} block/null-inferred, {st['run_tokens_unknown']} unvalued)")
    print(f"All cipher tokens         : {st['all_tokens_total']} total "
          f"({st['all_tokens_decoded']} valued [{100 * int(st['all_tokens_decoded']) / int(st['all_tokens_total']):.1f}%], "
          f"{st['all_tokens_glossed']} directly glossed)")
    print("\n15 two-digit runs (mechanical output from key.tsv):")
    for r in st["runs"]:  # type: ignore[union-attr]
        flag = "OK" if r["complete"] else f"HOLE ({','.join(r['unknown_toks'])})"
        print(f"  {r['line']:8s} {r['raw']:48s} -> {r['decoded']:16s} [{flag}]")
    print("\nResolved glossed nomenclator codes in R4339:", st["resolved_nom_counts"])
    print("Resolved glossed function codes in R4339   :", st["resolved_func_counts"])
    print("Unvalued codes in R4339                    :", st["unvalued_counts"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
