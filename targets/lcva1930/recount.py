#!/usr/bin/env python3
"""Count the cipher word slots of lcva1930 twice: by the dated archive keys alone
(evidence/word-spans.tsv, unchanged: 32 of 43) and with the contemporary legation reading
sheets and clerk corrections on scans 2-3 (evidence/period.md, clear_words_2026-12-30.tsv).
Verify every mended word against evidence/period.md and compare with profile.json.

Run from the repository root or this folder:
    python3 targets/lcva1930/recount.py
    python3 targets/lcva1930/recount.py --check
"""
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_spans():
    lines = [l for l in (HERE / "evidence/word-spans.tsv").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def load_clear_words():
    lines = [l for l in (HERE / "clear_words_2026-12-30.tsv").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def main():
    spans = load_spans()
    period_raw = (HERE / "evidence/period.md").read_text(encoding="utf-8")
    period_norm = " ".join(period_raw.replace(">", " ").split())

    totals = {}
    key_reads = {}
    hole_map = {}
    for r in spans:
        t = r["telegram"]
        w = int(r["words"])
        totals[t] = totals.get(t, 0) + w
        if r["edition"].startswith("["):
            hole_map[(t, r["literal"])] = r
        else:
            key_reads[t] = key_reads.get(t, 0) + w

    assert sum(totals.values()) == 43, totals
    assert sum(key_reads.values()) == 32, key_reads

    cw_rows = load_clear_words()
    mended_by_tel = {}
    seen = set()
    for row in cw_rows:
        key = (row["telegram"], row["literal"])
        assert key in hole_map, f"{key} is not a key-alone hole"
        assert key not in seen, f"duplicate {key}"
        seen.add(key)
        span = hole_map[key]
        assert int(span["words"]) == 1, span
        assert row["edition"] == span["edition"], (row["edition"], span["edition"])
        assert row["source file"] == "evidence/period.md"
        ctx = " ".join(row["context in clear copy"].split())
        assert ctx in period_norm, f"context not in evidence/period.md: {ctx!r}"
        assert row["clear word"] in ctx.split(), (row["clear word"], ctx)
        mended_by_tel[row["telegram"]] = mended_by_tel.get(row["telegram"], 0) + 1

    # Confirm clerk's interlinear notes for Nos. 8, 14, 98 are present in evidence/period.md
    assert "A k is written above the gap before urjeriu." in period_raw
    assert "An a is written above the j in kitj." in period_raw
    assert "The clerk wrote i above the last letter of kalBėjav." in period_raw

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    by_doc = {t["doc"]: t for t in prof["outcome"]["texts"]}

    tot_new_read = 0
    tot_words = 0
    for doc_id in ("6", "8", "14", "98", "99"):
        cw = totals[doc_id]
        kr = key_reads[doc_id]
        nr = kr + mended_by_tel.get(doc_id, 0)
        hl = cw - nr
        tot_new_read += nr
        tot_words += cw
        print(f"lcva1930 No. {doc_id:>2s}: key alone {kr}/{cw} ({kr/cw:.3f}), "
              f"with period sheet {nr}/{cw} ({nr/cw:.3f}), holes left {hl}")
        t = by_doc[doc_id]
        assert (t["cipher_words"], t["holes"]) == (cw, hl), (doc_id, t)
        assert round(t["read_share"], 3) == round(nr / cw, 3), (doc_id, t["read_share"], nr / cw)

    assert (tot_new_read, tot_words) == (37, 43), (tot_new_read, tot_words)
    assert round(prof["outcome"]["fraction_read"], 3) == round(tot_new_read / tot_words, 3), prof["outcome"]["fraction_read"]
    print(f"lcva1930 pooled: key alone 32/43 ({32/43:.3f}), with period sheets {tot_new_read}/{tot_words} ({tot_new_read/tot_words:.3f}), holes left {tot_words - tot_new_read}")
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with evidence/period.md")


if __name__ == "__main__":
    main()
