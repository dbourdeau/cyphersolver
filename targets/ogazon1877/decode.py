#!/usr/bin/env python3
"""Deterministic decoder and verifier for targets/ogazon1877/.

Applies only strictly verified entries in key.tsv (1877 pencil glosses on PDF
p. 109, the K=303 reverse-syllable alignment with trevino1878b, and shared
verb/plural markers). Every unverified word code stays marked [NNNN].

Usage:
    python targets/ogazon1877/decode.py --write
    python targets/ogazon1877/decode.py --check
"""
import argparse
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DOCS = ["p107", "p108", "p109"]


def load_key(path: pathlib.Path):
    key = {}
    with path.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            key[row["code"]] = row
    return key


def normalize_num(tok: str) -> str:
    return tok.replace(",", "")


def decode_lines(src: pathlib.Path, key: dict) -> tuple[str, dict]:
    out_lines = []
    stats = {
        "word_tokens": 0, "word_hit": 0,
        "syl_tokens": 0, "syl_hit": 0,
        "end_tokens": 0, "end_hit": 0,
        "qq_tokens": 0,
    }
    raw_lines = [l for l in src.read_text(encoding="utf-8").splitlines() if not l.lstrip().startswith("#")]
    text = "\n".join(raw_lines)
    # Collapse plural markers for clean tokenisation while preserving original text flow
    # Collapse "q^s q^s" or "q q" (with optional trailing dot)
    tok_re = re.compile(r"q\^[sq]\s+q\^[sq]|q\s+q|q\^s\.?|q\^q|\d[\d,]*\^c|\d[\d,]*|[.,;:=]+|\S+")
    for line in raw_lines:
        if not line.strip():
            continue
        rendered = []
        tokens = tok_re.findall(line)
        i = 0
        while i < len(tokens):
            t = tokens[i]
            # Plural marker: "q q", "q^q", "q^s q^s", or "q^s" split across line wrap
            if re.fullmatch(r"q\^[sq]\s+q\^[sq]|q\s+q", t):
                stats["qq_tokens"] += 1
                rendered.append("{-s}")
            elif t == "q^q":
                stats["qq_tokens"] += 1
                rendered.append("{-s}")
            elif re.fullmatch(r"q\^s\.?", t):
                stats["qq_tokens"] += 0.5
                rendered.append("{-s}" + ("." if t.endswith(".") else ""))
            elif re.fullmatch(r"\d[\d,]*\^c", t):
                stats["end_tokens"] += 1
                if t in key:
                    stats["end_hit"] += 1
                    rendered.append(f"{{{key[t]['value']}}}")
                else:
                    rendered.append(f"[{t}]")
            elif re.fullmatch(r"\d[\d,]*", t):
                n = normalize_num(t)
                val_int = int(n)
                if val_int < 325:
                    stats["syl_tokens"] += 1
                    if n in key:
                        stats["syl_hit"] += 1
                        prefix = "?" if key[n]["confidence"] == "probable" else ""
                        rendered.append(f"{{{prefix}{key[n]['value']}}}")
                    else:
                        rendered.append(f"[{n}]")
                else:
                    stats["word_tokens"] += 1
                    if n in key:
                        stats["word_hit"] += 1
                        prefix = "?" if key[n]["confidence"] == "probable" else ""
                        rendered.append(f"{{{prefix}{key[n]['value']}}}")
                    else:
                        rendered.append(f"[{n}]")
            else:
                rendered.append(t)
            i += 1
        # Tighten punctuation spacing
        line_out = " ".join(rendered)
        line_out = re.sub(r"\s+([.,;:])", r"\1", line_out)
        out_lines.append(line_out)
    stats["qq_tokens"] = int(round(stats["qq_tokens"]))
    return "\n".join(out_lines) + "\n", stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Write decryption_p*.txt files")
    ap.add_argument("--check", action="store_true", help="Verify committed decryption_p*.txt files match decoder output")
    args = ap.parse_args()

    key = load_key(HERE / "key.tsv")
    exact_syl = sum(1 for r in key.values() if r["kind"] == "syllable" and r["confidence"] == "confirmed")
    prob_syl = sum(1 for r in key.values() if r["kind"] == "syllable" and r["confidence"] == "probable")
    print(f"Loaded key.tsv: {len(key)} entries ({exact_syl} confirmed K=303 syllables, {prob_syl} probable K=303 syllables)")

    ok = True
    for doc in DOCS:
        src = HERE / f"transcription_{doc}.txt"
        dst = HERE / f"decryption_{doc}.txt"
        decoded, st = decode_lines(src, key)
        num_tot = st["word_tokens"] + st["syl_tokens"] + st["end_tokens"]
        num_hit = st["word_hit"] + st["syl_hit"] + st["end_hit"]
        print(
            f"  {doc}: numeric={num_hit}/{num_tot} ({num_hit/num_tot:.1%}) "
            f"[words={st['word_hit']}/{st['word_tokens']}, "
            f"syllables={st['syl_hit']}/{st['syl_tokens']}, "
            f"endings={st['end_hit']}/{st['end_tokens']}], "
            f"qq={st['qq_tokens']}"
        )
        if args.write:
            dst.write_text(decoded, encoding="utf-8")
        if args.check:
            if not dst.exists():
                print(f"  MISSING: {dst.name}")
                ok = False
            elif dst.read_text(encoding="utf-8") != decoded:
                print(f"  MISMATCH: {dst.name} differs from decoder output")
                ok = False
            else:
                print(f"  OK: {dst.name} matches byte-for-byte")
    if args.check and not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
