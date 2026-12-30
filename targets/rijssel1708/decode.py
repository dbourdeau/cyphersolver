#!/usr/bin/env python3
"""Mechanical decoder for rijssel1708 (NL-HaNA 1.01.02 inv. 9190, Oct-Nov 1708).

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
    "1708oct16",
    "1708nov10",
]

TOKEN_RE = re.compile(r"[_^]?\d+|\?\d+|[,.;:!?]+|\S+")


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
    for tok in TOKEN_RE.findall(body):
        if re.fullmatch(r"\?\d+", tok):
            out.append(f" [{tok}] ")
            continue
        if re.fullmatch(r"[_^]?\d+", tok):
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
        if tok == ".":
            continue
        if re.fullmatch(r"\.+[,;:!?]+", tok):
            out.append(tok.lstrip(".") + " ")
            continue
        if re.fullmatch(r"[,;:!?]+", tok):
            out.append(tok + " ")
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
            if dst.read_text(encoding="utf-8") != dec:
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
