# Cobham 1588 addendum (Prabal Gupta, 24 Nov 2026)

Addendum to Daniel Bourdeau's target `targets/cobham1588` (BL Harley MS 287, DECODE `R8490`, `R8492`, `R8495`, `R8496`), placed beside Brice Dudout's untouched `dudout/frozen/` files in response to the review on issue #921. No DECODE image or crop is included.

## Credits and relationship to prior work

- **Daniel Bourdeau** (`targets/cobham1588`): target setup, sign inventory (`signs.tsv`), solver, and running clear-text transcriptions (`texts/R849*_reading.md`).
- **Brice Dudout** (`targets/cobham1588/dudout/`): held-out f. 78v alphabet test (`0.917` vs `0.284`), codes `22` (Sir James Croft), `26` (Dr Rogers), `27` (Dr Dale), and `square` (the States), two-pass hashed sign transcriptions (`dudout/frozen/R849*_chiffre.tsv`, kept completely unchanged), and prior `L = p` and `T/Gamma = e` derived values (`cle_R8490_derivee.tsv`, `cle_R8492_derivee.tsv`, `R8495_cle_derivee.tsv`, `R8496_cle_derivee.tsv`).
- **cypher-7e (`targets/harley287/key.tsv`)**: prior separation of `propto = m`, `gamma = y`, short-stem `phi = l`, and long-stem `phi = p`.

Brice Dudout answered the five sign-label questions and adjudicated the 36 differences on 2 Dec 2026; read `REVIEW-2026-12-05.md` first, it lists what changes in this addendum. This addendum does not modify any file in `dudout/`.

## Summary of findings (addressing all 6 items on issue #921)

1. **Explicit sign-row diff table (`transcription_diffs.tsv` and `rows_R849*.tsv`)**: lists all 36 places where our scan-checked rows differ from `dudout/frozen/R849*_chiffre.tsv` (classified into `label_remap`, `hesitation_resolved`, `dudout_addendum`, and `glyph_diff`), verified mechanically by `scripts/decode.py`. Explains both discrepancies caught on #921:
   - `R8492 E18b-c` (`promisismebd`): on the scan, `L V d M I A I A` spells `promisis`, while the final four signs are genuinely `M 7 + O` (`mebd`), not `made`; those three signs are kept unchanged and marked as a hole.
   - `R8495 R02a` (`acbward` vs `Edward`): Brice Dudout's frozen row has 7 signs `v 8 B W v V O` (`acbward`); the scan-checked reading takes `7 D W v V O` (6 signs, reading curved hook as `7`, vertical double loop as `D`, and `B W` as single `W`), explicitly logged as a 3-sign `glyph_diff` and kept marked as a hole (`[?Edward]`).
   - Also withdraws earlier scan-unsupported readings (`R8492 E09a` "be two" and `R8496 C05` "treason").
2. **Word-by-word glossed witnesses (`glossed_witnesses.tsv`)**: lists every glossed word on `f. 75r` (`DECODE R8488`) and `f. 89r` (`DECODE R8493`) attesting `T/Gamma = e` (5 attestations on `f. 89r`: `entend`, `proceed`, `Pretend`, `be`, `heer`), `M/propto = m` contrasted directly with `Y/gamma = r,y` (including co-occurrences inside the same words: `from`, `performe`, `may`, `my`, and adjacent `them`/`they`), and `L/phi = {l,p}` (including `play` and `place` on `f. 89r`, alongside `P/vartheta = p` on `f. 75r`). Also records the verbatim clear English postscript at the foot of `R8496` `f. 96v` (`"w^t hym comyth one roper"`), corroborating `C03` `V c L 7 V = Roper`.
3. **Corrected key (`key.tsv`)**: keeps `Y (gamma) = r,y` (35/35 on `f. 78r-v`), keeps `m` under its own label `M` (`propto` / upright hooked-stem `rho`), credits `L = p` to `cle_R8490_derivee.tsv` / `R8495_cle_derivee.tsv` / `harley287/key.tsv`, credits Brice Dudout's prior `T/Gamma = e` in `R8492`/`R8495`/`R8496` while noting `R8490` `C06`/`C07` (`tretes`, `trete`) as the new extension, and keeps `K` and `.V.` open.
4. **Unedited mechanical decode (`scripts/decode.py`, `decode_dudout_frozen.txt`, `decode_scan_checked.txt`)**: pure script output of `key.tsv` on both `dudout/frozen/` untouched and `rows_R849*.tsv`, strictly apart from `reading.md`.
5. **Strict reading and verified sure-word counts (`reading.md`, `word_audit.tsv`, `scripts/count_sure_words.py`)**: every departure, polyphonic `L` choice (`[l]`/`[p]`), hesitation, query, or dual reading is marked as a hole. Mechanically verified sure cipher words across all 166 slots:
   - Untouched `dudout/frozen/` + `key.tsv` (`Y = r/y` kept): **57/166 (34.3%)** without `L`, **64/166 (38.6%)** with `L = l/p` firm (up from 42/166 = 25.3%).
   - Scan-checked rows (`rows_R849*.tsv`): **69/166 (41.6%)** ultra-strict (`L = [l]/[p]` counted as hole), **88/166 (53.0%)** with `L = l/p` firm.
   - Target class stays **decoded, not read**.
6. **Reproducible statistical tests (`scripts/test_a_dudout_frozen.py`, `scripts/test_b_scan_checked.py`, `check.md`)**: self-contained order-5 character LM checks built from committed `lang/lexicons/en.json.gz`, recording exact commit timestamp and SHA-256 of the frozen `branicki-1757` key (`2026-11-23T22:19:06-05:00`, `01de18106b3c8b1e1897bbebd0f54b3c68b65637c29f68c87f15d57cf0c75d6a`).

## Reproduce every check

```bash
python3 targets/cobham1588/prabal_addendum/scripts/decode.py --check
python3 targets/cobham1588/prabal_addendum/scripts/count_sure_words.py
python3 targets/cobham1588/prabal_addendum/scripts/test_a_dudout_frozen.py
python3 targets/cobham1588/prabal_addendum/scripts/test_b_scan_checked.py
```
