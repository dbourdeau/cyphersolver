#!/usr/bin/env python3
"""Test B: blind statistical test on Prabal Gupta's scan-checked rows (rows_R849*.tsv).

Uses ONLY committed repository files:
  - lang/lm.py (DenseLM order-5 absolute-discounting model, spaces=False, early-modern 24-letter alphabet)
  - lang/lexicons/en.json.gz (committed English period lexicon, 29,657 types, 3,274,704 tokens)
  - targets/cobham1588/prabal_addendum/key.tsv (strictly as written: Y=r/y, M=m, T=e, L=l/p, K=open)
  - targets/cobham1588/prabal_addendum/rows_R849*.tsv (unspaced stream, so word dividers cannot affect scores)

Provenance of the originally frozen key in prabal-rje/branicki-1757:
  - Commit    : b647718bcd3a8b373ccdddecad6a2e6afee02811
  - Timestamp : 2026-11-23T22:19:06-05:00
  - File      : cobham-1588/key.tsv
  - SHA-256   : 01de18106b3c8b1e1897bbebd0f54b3c68b65637c29f68c87f15d57cf0c75d6a

Usage:
    python3 targets/cobham1588/prabal_addendum/scripts/test_b_scan_checked.py
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ADDENDUM = HERE.parent
ROOT = ADDENDUM.parent.parent.parent
sys.path.insert(0, str(HERE))

from test_a_dudout_frozen import (  # noqa: E402
    BRANICKI_COMMIT,
    BRANICKI_DATE,
    BRANICKI_KEY_SHA256,
    RECORDS,
    build_repo_lm,
    load_key_early,
    parse_tokens,
    run_nulls,
    sha256_file,
    summarize,
    viterbi_order5,
)


def main():
    key_path = ADDENDUM / 'key.tsv'
    diff_path = ADDENDUM / 'transcription_diffs.tsv'
    print('=== TEST B2: THE SAME TEST ON THE ADJUDICATED ROWS (prabal_addendum/adjudicated/rows_R849*.tsv) ===')
    print(f'Original branicki-1757 frozen key : commit {BRANICKI_COMMIT} ({BRANICKI_DATE})')
    print(f'Original branicki-1757 key SHA-256: {BRANICKI_KEY_SHA256}')
    print(f'Addendum key.tsv SHA-256          : {sha256_file(key_path)}')
    print(f'transcription_diffs.tsv SHA-256   : {sha256_file(diff_path)}')
    print(f'Repo lexicon SHA-256              : {sha256_file(ROOT / "lang" / "lexicons" / "en.json.gz")}')

    model, alpha = build_repo_lm(order=5, sample_words=400000, seed=1588)
    key_strict = load_key_early(key_path)

    all_toks = []
    print('\nPer-letter order-5 log-prob/char (unspaced early-modern English LM; Y=r/y kept, M=m):')
    print(f'{"Record":8s} {"5-grams":>7s} {"LM5/char":>10s}')
    for rec in RECORDS:
        ts = parse_tokens(ADDENDUM / "adjudicated" / f"rows_{rec}.tsv", rec)
        all_toks.extend(ts)
        sc, n5 = viterbi_order5(ts, key_strict, model, beam=48)
        print(f'{rec:8s} {n5:7d} {sc:10.4f}')

    pooled, n_all = viterbi_order5(all_toks, key_strict, model, beam=48)
    print(f'{"POOLED":8s} {n_all:7d} {pooled:10.4f}')

    perm_s, shuf_s = run_nulls(all_toks, key_strict, model, alpha, n_perm=1000, n_shuf=200, seed=1588)
    pmu, psd, pmax, pz, pbeats, pn = summarize(pooled, perm_s)
    smu, ssd, smax, sz, sbeats, sn = summarize(pooled, shuf_s)
    print('\nMonte Carlo controls (strict key.tsv, Y=r/y kept, M=m):')
    print(f'  1,000 alphabet permutations: mean {pmu:.4f} +/- {psd:.4f}, max {pmax:.4f}, Z = {pz:+.2f}, beats {pbeats}/{pn}')
    print(f'    200 ciphertext shuffles  : mean {smu:.4f} +/- {ssd:.4f}, max {smax:.4f}, Z = {sz:+.2f}, beats {sbeats}/{sn}')


if __name__ == '__main__':
    main()
