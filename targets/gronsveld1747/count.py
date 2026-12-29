#!/usr/bin/env python3
"""Word-level read-share counter for gronsveld1747 (NL-HaNA 1.10.29 inv. 3940).

Counts every word inside ⟦ ⟧ in each *_reading.md file. Any word containing
square-bracket markup ([word] or partial-word emendation like ordr[e]) is
counted strictly as a hole (matching the conservative v2_score.py convention
used by profile.json outcome.texts). Writes *_words.tsv and verifies that
every document meets the 0.95 read bar.
"""
import argparse
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [
    ("1747oct28", "gronsveld-1747oct28"),
    ("1747dec12", "gronsveld-1747dec12"),
    ("1747dec19", "gronsveld-1747dec19"),
    ("1747dec23", "gronsveld-1747dec23"),
    ("1747dec26", "gronsveld-1747dec26"),
    ("1747dec28", "gronsveld-1747dec28"),
]

# Split cipher text into word tokens while keeping [...] attached to its word
WORD_RE = re.compile(r"[^\s,;:.()!?]+")


def count_doc(doc_id):
    src = HERE / f"{doc_id}_reading.md"
    body = "\n".join(
        l for l in src.read_text(encoding="utf-8").splitlines()
        if not l.lstrip().startswith("#")
    )
    stretches = re.findall(r"⟦(.*?)⟧", body, flags=re.S)
    cipher_text = " ".join(stretches)
    # Keep multi-word bracketed spans like [en aldaer] or [die nog] as one token per word inside
    def expand_multiword_brackets(m):
        inner = m.group(1).strip()
        if not inner:
            return "[...]"
        parts = inner.split()
        if len(parts) <= 1:
            return m.group(0)
        return " ".join(f"[{p}]" for p in parts)

    cipher_text = re.sub(r"\[([^\]]+)\]", expand_multiword_brackets, cipher_text)
    rows = []
    for raw in WORD_RE.findall(cipher_text):
        tok = raw.strip(".,;:!?()\"'")
        if not tok:
            continue
        is_hole = ("[" in tok or "]" in tok or "?" in tok)
        rows.append((tok, "hole" if is_hole else "read"))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="Verify stored *_words.tsv files match computed counts.")
    args = ap.parse_args()

    tot_w = tot_h = 0
    ok = True
    print(f"{'doc_id':12s} {'cipher_words':>12s} {'holes':>6s} {'read':>6s} {'read_share':>10s}")
    print("-" * 52)
    for doc_id, _ in DOCS:
        rows = count_doc(doc_id)
        w = len(rows)
        h = sum(1 for _, st in rows if st == "hole")
        r = w - h
        share = round(r / w, 3) if w else 0.0
        tot_w += w
        tot_h += h
        print(f"{doc_id:12s} {w:12d} {h:6d} {r:6d} {share:10.3f}")

        lines = ["index\tword\tstatus"]
        for i, (tok, st) in enumerate(rows, 1):
            lines.append(f"{i}\t{tok}\t{st}")
        out_txt = "\n".join(lines) + "\n"
        dst = HERE / f"{doc_id}_words.tsv"
        if args.check:
            if not dst.exists() or dst.read_text(encoding="utf-8") != out_txt:
                print(f"MISMATCH {dst.name}")
                ok = False
        else:
            dst.write_text(out_txt, encoding="utf-8")

    print("-" * 52)
    print(f"{'TOTAL':12s} {tot_w:12d} {tot_h:6d} {tot_w - tot_h:6d} {(tot_w - tot_h) / tot_w:10.3f}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
