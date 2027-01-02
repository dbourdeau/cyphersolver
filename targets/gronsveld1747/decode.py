#!/usr/bin/env python3
"""Mechanical decoder for gronsveld1747 (NL-HaNA 1.10.29 inv. 3940, Oct-Dec 1747, and inv. 3994, 1748).

Applies key.tsv mechanically to each *_transcription.txt file in this folder
and writes *_decryption.txt. With --check, verifies exact byte-for-byte
agreement between mechanical output and the stored *_decryption.txt files.
"""
import argparse
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [
    "1747oct28",
    "1747dec12",
    "1747dec19",
    "1747dec23",
    "1747dec26",
    "1747dec28",
    "1748jan02",
    "1748jan09",
    "1748jan13",
    "1748jan19",
    "1748jan29",
    "1748feb10",
    "1748mar02",
    "1748apr16",
    "1748apr23",
    "1748jun25",
    "1748jun29",
    "1748undated",
    "1748jul07",
]

TOKEN_RE = re.compile(r"\{[^}]+\}|[_^¯]?\d+|/:|:/|[,.;:!?]+|\S+")


def load_key(path=None):
    key = {}
    series = {}
    p = pathlib.Path(path) if path else HERE / "key.tsv"
    with open(p, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key[row["code"]] = row["value"]
            series[row["code"]] = row["series"]
    return key, series


def decode_line(body, key, series):
    out = []
    tokens = TOKEN_RE.findall(body)
    for tok in tokens:
        if tok.startswith("{") and tok.endswith("}"):
            out.append(" " + tok + " ")
            continue
        if re.fullmatch(r"[_^¯]?\d+", tok):
            if tok in key:
                s = series[tok]
                v = key[tok]
                if s == "letter":
                    out.append(v)
                else:
                    out.append(f" [{v}] ")
            else:
                out.append(f" [?{tok}] ")
            continue
        if tok in ("/:", ":/"):
            out.append(f" {tok} ")
            continue
        if tok == ".":
            continue
        if re.fullmatch(r"[,;:!?]+", tok):
            out.append(tok + " ")
            continue
        # Handle punctuation attached to a token (e.g. ".,")
        if re.fullmatch(r"\.+[,;:!?]+", tok):
            out.append(tok.lstrip(".") + " ")
            continue
        out.append(" " + tok + " ")
    text = "".join(out)
    text = re.sub(r"\s+([,;:!?])", r"\1", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def decode_document(doc_id, key, series):
    src = HERE / f"{doc_id}_transcription.txt"
    lines = []
    for raw in src.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("#"):
            lines.append(s)
            continue
        m = re.match(r"^([0-9]+[RL]\.[0-9]+:)\s*(.*)$", s)
        if not m:
            lines.append(s)
            continue
        lbl, body = m.groups()
        lines.append(f"{lbl} {decode_line(body, key, series)}")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="Verify stored *_decryption.txt files match mechanical output.")
    args = ap.parse_args()

    key, series = load_key()
    ok = True
    for doc_id in DOCS:
        dec = decode_document(doc_id, key, series)
        dst = HERE / f"{doc_id}_decryption.txt"
        if args.check:
            if not dst.exists():
                print(f"MISSING {dst.name}")
                ok = False
                continue
            cur = dst.read_text(encoding="utf-8")
            if cur != dec:
                print(f"MISMATCH {dst.name}")
                ok = False
            else:
                print(f"OK {dst.name}")
        else:
            dst.write_text(dec, encoding="utf-8")
            print(f"WROTE {dst.name}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
