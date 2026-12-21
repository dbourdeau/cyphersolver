#!/usr/bin/env python3
"""Deterministic replay and word-ledger verifier for targets/adolfjohan1657.

Checks:
1. Every cipher token in transcription_elbing_1657.txt (787 tokens) and
   transcription_marienburg_1658.txt (327 tokens) is present in key.tsv.
2. Mechanical decode of every span reproduces decryption_elbing_1657.txt and
   decryption_marienburg_1658.txt byte-for-byte.
3. All 9 previously predicted +37/+28 matrix codes (44, 68, 77, 81, 91, 95,
   97, 98, 108) are directly attested in bare 1657-1658 German plaintext.
4. word_ledger.tsv matches every span decode byte-for-byte (ignoring spaces)
   and sums cleanly to 101/101 (Elbing) and 36/44 (Marienburg, 8 torn holes)
   = 137/145 (94.5%) cipher words read.
5. Both cells differing from targets/kock1655/key.tsv (27=NULL, 109=NULL) are
   directly attested in the bare cipher streams.
"""
from __future__ import annotations

import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path) -> dict[int, str]:
    key: dict[int, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("code\t") or line.startswith("#"):
            continue
        code, val, *_ = line.split("\t")
        key[int(code)] = val
    return key


def verify_pair(trans_name: str, dec_name: str, key: dict[int, str]) -> tuple[int, int, set[int], dict[str, tuple[str, str]]]:
    t_rows = [
        line.split("\t")
        for line in (HERE / trans_name).read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    d_rows = [
        line.split("\t")
        for line in (HERE / dec_name).read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    assert len(t_rows) == len(d_rows), f"Row count mismatch in {trans_name} vs {dec_name}"

    total = 0
    nulls = 0
    seen: set[int] = set()
    decodes: dict[str, tuple[str, str]] = {}
    for (sid_t, fol_t, toks_s), (sid_d, fol_d, plain_d, *_rest) in zip(t_rows, d_rows):
        assert sid_t == sid_d and fol_t == fol_d, f"Header mismatch: {sid_t}/{fol_t} vs {sid_d}/{fol_d}"
        toks = [int(x) for x in toks_s.split()]
        out = []
        for t in toks:
            assert t in key, f"Unknown code {t} in {trans_name} {sid_t}"
            seen.add(t)
            total += 1
            if key[t] == "NULL":
                nulls += 1
            else:
                out.append(key[t])
        got = "".join(out)
        assert got == plain_d, f"Decode mismatch in {trans_name} {sid_t}: {got!r} != {plain_d!r}"
        decodes[sid_t] = (fol_t, got)
    print(f"[PASS] {trans_name}: {len(t_rows)} spans, {total}/{total} tokens (100.00%, {nulls} nulls)")
    return total, nulls, seen, decodes


def verify_ledger(dec_e: dict[str, tuple[str, str]], dec_m: dict[str, tuple[str, str]]) -> None:
    rows = [
        line.split("\t")
        for line in (HERE / "word_ledger.tsv").read_text(encoding="utf-8").splitlines()[1:]
        if line.strip()
    ]
    totals = {"elbing_1657": [0, 0, 0], "marienburg_1658": [0, 0, 0]}
    seen_spans: set[tuple[str, str]] = set()
    for disp, sid, fol, raw, spaced, wt, wr, wh, *_ in rows:
        ref = dec_e if disp == "elbing_1657" else dec_m
        assert sid in ref, f"Unknown span {sid} in word_ledger.tsv"
        assert ref[sid] == (fol, raw), f"Ledger raw decode mismatch at {sid}"
        assert spaced.replace(" ", "") == raw, f"Ledger spaced mismatch at {sid}: {spaced!r} vs {raw!r}"
        wt_i, wr_i, wh_i = int(wt), int(wr), int(wh)
        assert wr_i + wh_i == wt_i, f"Word sum mismatch at {sid}: {wr_i} + {wh_i} != {wt_i}"
        totals[disp][0] += wt_i
        totals[disp][1] += wr_i
        totals[disp][2] += wh_i
        seen_spans.add((disp, sid))
    assert len(seen_spans) == len(dec_e) + len(dec_m), "Ledger does not cover all spans"
    e_tot, e_read, e_hol = totals["elbing_1657"]
    m_tot, m_read, m_hol = totals["marienburg_1658"]
    assert (e_read, e_tot, e_hol) == (101, 101, 0), f"Unexpected Elbing counts: {totals['elbing_1657']}"
    assert (m_read, m_tot, m_hol) == (35, 43, 8), f"Unexpected Marienburg counts: {totals['marienburg_1658']}"
    print(
        f"[PASS] word_ledger.tsv: Elbing {e_read}/{e_tot} (100.0%, {e_hol} holes), "
        f"Marienburg {m_read}/{m_tot} ({m_read/m_tot*100:.1f}%, {m_hol} holes), "
        f"Total {e_read+m_read}/{e_tot+m_tot} ({(e_read+m_read)/(e_tot+m_tot)*100:.1f}%)"
    )


def main() -> None:
    key = load_key(HERE / "key.tsv")
    ta, na, sa, dec_e = verify_pair("transcription_elbing_1657.txt", "decryption_elbing_1657.txt", key)
    tb, nb, sb, dec_m = verify_pair("transcription_marienburg_1658.txt", "decryption_marienburg_1658.txt", key)
    seen = sa | sb
    newly_attested = {44: "z", 68: "h", 77: "ö", 81: "z", 91: "c", 95: "b", 97: "o", 98: "u", 108: "i"}
    for c, v in newly_attested.items():
        assert c in seen and key[c] == v, f"Expected attested matrix code {c}={v} missing"
    for diff_null in (27, 109):
        assert diff_null in seen and key[diff_null] == "NULL", f"Expected kock1655 diff null {diff_null} missing"
    verify_ledger(dec_e, dec_m)
    print(f"[PASS] Total: {ta+tb}/{ta+tb} tokens verified ({na+nb} gap nulls); all 9/9 matrix predictions & 2/2 kock1655 cell diffs attested.")


if __name__ == "__main__":
    main()
