# Reproducibility rerun: held-out test of key v6.4 on No 309

Run on 4 Dec 2026 from this folder's own files, to check that the shipped scorer, key and frozen inputs give the stamped result.

    python3 -I -B scripts/scorer/scorer_A.py --key key/v6_4/key_v6_4.tsv --cipher tests/test_v6_4/in/cipher_No309.txt \
        --clear tests/test_v6_4/in/clear_No309.txt --name No309 --out <outdir>

(run from the target folder; Python 3.13.18, numpy 2.5.3; 2 min 46 s.) Inputs, md5 as in `tests/test_v6_4/FREEZE_INPUTS_309.txt`:
key_v6_4.tsv 2083dd4c017856537be5a9e5fa3a2d1c, cipher_No309.txt 409afbe7c25b61b7db308043335d2add, clear_No309.txt
8d4270baaadb4c8378976a07e29d9e0d, scorer_A.py f6159b86220f9c0ecd87148df6452108.

Result against the stamped result of 3 Dec 2026 12:43:50Z (`tests/test_v6_4/out/`):
- No309_controls.json: byte-identical.
- No309_ledger.tsv: identical except line 2, which names the input paths.
- No309_figures.json: identical except the three path fields (key, cipher, clear).
- No309_report.txt: identical except line 1, which names the input paths.
- R 547 / 699 = 78.2%, K 0.9049, rank 1 of 5,001 on all four controls: the same figures.
