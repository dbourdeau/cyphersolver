# Held-out tests

Every test of a frozen key on despatches kept out of its build. Results of all of them: `RESULTS_SCORER_A.tsv` (scorer A)
and `early_v1_to_v4/` (keys v1 to v4, earlier scorer rules). First pass = figure of record; blind and adjudicated reruns
are reported beside it. Order of freeze and measurement: RFC 3161 and OpenTimestamps tokens in `../timestamps/`
(`INDEX.tsv`), times and hashes in `../NOTES.md`. These tests predate the freeze registry (#1023) and are not in the
`tools/holdout` format.

| folder | key | despatches | draw | inputs frozen | outputs |
|---|---|---|---|---|---|
| `test_v6_1/` | `key/earlier/key_v6_1.tsv` | 119, 176, 205 | `draws/HELDOUT_v6.md` (seed 20261112) | `FREEZE_INPUTS.txt`, `FREEZE_INPUTS_v2.txt` | `out/` |
| `test_v6_2/` | `key/v6_2/key_v6_2.tsv` | 108, 162, 185 | `draws/HELDOUT_v6_2.md` (seed 7) | `FREEZE_INPUTS.txt` | `out/`, `RESULT_MANIFEST.txt` |
| `test_v6_2_blind/` | v6.2 | 108, 162, 185 (blind second transcription) | as above | `FREEZE_INPUTS.txt` | `out/` |
| `test_v6_2_adj/` | v6.2 | 108, 162, 185 (adjudicated transcription) | as above | `FREEZE_INPUTS.txt` | `out/` |
| `test_1793/` | v6.2 | 302, 303 | `draws/HELDOUT_1793.md` (seed 20261203) | `FREEZE_INPUTS.txt` | `out/` |
| `test_1793_blind/` | v6.2 | 302, 303 (blind) | as above | `FREEZE_INPUTS.txt` | `out/` |
| `test_301/` | `key/v6_3/key_v6_3.tsv` | 301 | `draws/HELDOUT_301.md` (chosen, not drawn) | `FREEZE_INPUTS.txt` | `out/` |
| `test_301_blind2/` | v6.3 | 301 (blind) | as above | `FREEZE_INPUTS_blind2.txt` | `out/` |
| `test_v6_4/` | `key/v6_4/key_v6_4.tsv` | 309, 70 | `draws/HELDOUT_v6_4.md` (seed 20261204) | `FREEZE_INPUTS_309.txt`, `FREEZE_INPUTS_70.txt` | `out/`, `RESULT_MANIFEST_*.txt` |
| `test_v6_4_blind2_309/`, `test_v6_4_blind2_70/` | v6.4 | 309, 70 (blind) | as above | `FREEZE_INPUTS_blind2.txt` | `out/` |
| `repro_No309_4Dec2026/` | v6.4 | 309, rerun from this folder | n/a | n/a | identical figures |

In each folder: `in/` = the scorer's inputs (cipher and clear copy, converted mechanically by `convert*.py`, notes in
`CONVERSION_NOTES*.txt`); `out/` = ledger (one row per group), figures, controls, report, stdout. The raw frozen
transcriptions behind `in/` are in `../transcriptions/heldout/`. Paths inside the frozen files keep the working
machine's prefix, shown as `<workdir>/`.

Rerun one test from the target folder (2 to 4 minutes with controls):

    python3 -I -B scripts/scorer/scorer_A.py --key key/v6_4/key_v6_4.tsv --cipher tests/test_v6_4/in/cipher_No309.txt \
        --clear tests/test_v6_4/in/clear_No309.txt --name No309 --out /tmp/No309

Add `--glimpse '[s334]:2'` for No 70, as the frozen run did (RUN_LOG 12:29Z).
