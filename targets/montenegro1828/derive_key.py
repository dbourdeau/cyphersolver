#!/usr/bin/env python3
"""Derive key.tsv strictly from the contemporary interlinear glosses of CCXVIII.3.198.

Reads key_source_3198.tsv (51 glossed cipher-plaintext word pairs transcribed from
CEHM-Carso CCXVIII.3.198 pp. 1, 2, 6, 7, 10, 11, 12), checks 100% consistency across
every attested token, and writes (or with --check, verifies) key.tsv without consulting
the bare target letter CCXVIII.3.208.
"""
import collections
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def derive():
    seen = collections.defaultdict(set)
    examples = collections.defaultdict(list)
    counts = collections.Counter()

    lines = (HERE / "key_source_3198.tsv").read_text(encoding="utf-8").splitlines()[1:]
    for ln in lines:
        if not ln.strip():
            continue
        page, ctoks, vals, gloss = ln.split("\t")
        cs = [x.strip() for x in ctoks.split(",")]
        vs = [x.strip() for x in vals.split(",")]
        assert len(cs) == len(vs), f"Alignment mismatch on {page} {gloss}: {len(cs)} vs {len(vs)}"
        for c, v in zip(cs, vs):
            seen[c].add(v)
            counts[c] += 1
            tag = f"{gloss} ({page})"
            if tag not in examples[c] and len(examples[c]) < 3:
                examples[c].append(tag)

    rows = ["cipher\tplain\tkind\tcount_in_3198\tnotes"]
    for c in sorted(seen.keys(), key=lambda x: (int(x), x)):
        vals = seen[c]
        assert len(vals) == 1, f"Conflicting values for token {c}: {vals}"
        v = next(iter(vals))
        kind = "null" if v == "-" else "letter"
        plain = "" if v == "-" else v
        ex = "; ".join(examples[c])
        rows.append(f"{c}\t{plain}\t{kind}\t{counts[c]}\t{ex}")
    return "\n".join(rows) + "\n", len(seen), sum(counts.values())


def main():
    check = "--check" in sys.argv
    tsv, n_types, n_toks = derive()
    key_path = HERE / "key.tsv"
    if check:
        assert key_path.read_text(encoding="utf-8") == tsv, "key.tsv does not match derivation from CCXVIII.3.198"
        print(f"OK: key.tsv verified from CCXVIII.3.198 ({n_types} distinct tokens across {n_toks} glossed occurrences, 0 conflicts).")
    else:
        key_path.write_text(tsv, encoding="utf-8")
        print(f"Wrote key.tsv from CCXVIII.3.198 ({n_types} distinct tokens across {n_toks} glossed occurrences, 0 conflicts).")


if __name__ == "__main__":
    main()
