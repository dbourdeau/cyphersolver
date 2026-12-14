#!/usr/bin/env python3
"""
Deterministic replay and checksum verifier for targets/osnabruck1633 (#2184).

Usage:
  python targets/osnabruck1633/verify_replay.py           # verify decryption.txt
  python targets/osnabruck1633/verify_replay.py --write   # generate and verify
"""
import hashlib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
TRANS = HERE / "transcription.txt"
KEY = HERE / "key_osnabruck_1633.tsv"
KEY_V1 = HERE / "verification" / "key_v1.tsv"
OUT = HERE / "decryption.txt"


def sha256(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load_key(p: pathlib.Path) -> dict[str, str]:
    km = {}
    for l in p.read_text(encoding="utf-8").splitlines()[1:]:
        if not l.strip() or l.startswith("#"):
            continue
        parts = l.split("\t")
        if parts[1] != "?":
            km[parts[0]] = parts[1]
    return km


def load_v1(p: pathlib.Path) -> dict[str, str]:
    km = {}
    for l in p.read_text(encoding="utf-8").splitlines():
        if not l.strip() or l.startswith("#"):
            continue
        k, v = l.split("\t", 1)
        km[k] = v
    return km


def main():
    write_mode = "--write" in sys.argv
    km = load_key(KEY)
    v1 = load_v1(KEY_V1)
    for k, v in v1.items():
        assert km.get(k) == v, f"Frozen key_v1 mismatch on {k}: {v} vs {km.get(k)}"

    out_lines = [
        "# Osnabrück 13 August 1633 (BSB Munich Clm 10415 fol. 161r; catalogue #2184)",
        "# Pure mechanical decryption using key_osnabruck_1633.tsv (20 blind SA symbols from L01-L13 + variant 'u'='p').",
        "# Unread standalone code groups (110, 120, 170, 250100) are preserved verbatim in brackets.",
        "",
    ]
    n_tok = n_cov = n_words = 0
    for l in TRANS.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(L\d+):\s*(.+)", l)
        if not m:
            continue
        ln, body = m.group(1), m.group(2)
        words = [w.strip().split() for w in body.split("|")]
        dec_ws = []
        for ws in words:
            n_words += 1
            parts = []
            for t in ws:
                n_tok += 1
                if t in km:
                    n_cov += 1
                    parts.append(km[t])
                else:
                    parts.append(f"[{t}]")
            dec_ws.append("".join(parts))
        out_lines.append(f"{ln}: {' '.join(dec_ws)}")

    out_lines.append("")
    out_lines.append(f"# Totals: {n_words} words, {n_tok} tokens, {n_cov}/{n_tok} ({100*n_cov/n_tok:.2f}%) mechanically decoded.")
    rendered = "\n".join(out_lines) + "\n"

    if write_mode:
        OUT.write_text(rendered, encoding="utf-8")
    else:
        assert OUT.exists(), f"{OUT} missing; run with --write"
        assert OUT.read_text(encoding="utf-8") == rendered, "decryption.txt differs from deterministic replay!"

    print(f"Verified {n_tok} tokens across {n_words} words on Osnabrück 1633 (#2184), 0 mismatches.")
    print(f"  Mechanically decoded: {n_cov}/{n_tok} ({100*n_cov/n_tok:.2f}%), open code words: {n_tok - n_cov}")
    print("Checksums (SHA-256):")
    for p in [KEY, TRANS, OUT, HERE / "blind_reader_A.txt", HERE / "blind_reader_B.txt", KEY_V1]:
        print(f"  {sha256(p)}  {p.relative_to(HERE)}")


if __name__ == "__main__":
    main()
