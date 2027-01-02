# SALAMBO Radiogram 483 (Cat. #6905) — Notes

Status: in progress. Read in part (decoded under the known 25-column SALAMBO Key 44 sending order from `targets/moscow1920no521`, issue #3691, `houtrouw`, 2026-12-24; `25x20 = 500` cells; measured whole-word share **18 / 63 = `28.6%` (`0.285714`)**; non-circular 5,000-trial Russian bigram control `obs=0.53287` vs `null=0.35338 +/- 0.02203`, `z=+8.15`, `0/5000`).

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Cipher & Key

- **Indicator:** Spoken preamble `tschetyre piat nul` (omitting one `tschetyre`) and closing numeric indicator `44500` -> Key 44, declared length **500 letters**.
- **Duplicate-group cleaning:** The handwritten Toruń intercept on PDF p. 40 contains 103 groups, including three radio-operator stutter repeats: `kxkin` (line 15, repeating line 14's closing `kxkin`) and `vaurk catca` (end of line 19 / start of line 20, repeating `vaurk catca` immediately before it). Removing those three 5-letter stutters leaves **exactly 500 letters** (`25 x 20`).
- **Known Key 44:** Adopts the exact 25-column sending order recovered by `houtrouw` in issue #3691 (`2026-12-24`, `targets/moscow1920no521`): `[4, 10, 17, 19, 22, 24, 18, 6, 5, 1, 9, 3, 16, 23, 7, 2, 14, 21, 8, 12, 13, 20, 0, 11, 15]`. An independent ciphertext-only search on Cat. 6905 separately recovered width `W=25` and most of the column chains, but had three wire blocks (12, 13, and 5) misplaced and an offset row cut; switching to the `moscow1920no521` order resolves all seams and produces continuous Russian prose across all 20 rows.
- **Validation:** `control.py` evaluates 5,000 random 25-column permutations with a general, non-target-specific Russian Latin-transliteration bigram table: `obs=0.53287`, `null=0.35338 +/- 0.02203`, `z=+8.15`, `0/5000` ties.
- **Word count:** `alignment.tsv` segments all 500 cells into 63 cipher words plus 19 `x` separators: **18 exact whole words** (all letters given unchanged by the key), **35 corrected words** (one or more corrupted letters marked in `[brackets]`), and **10 doubtful spans** (`45` holes total; exact whole-word share `18/63 = 0.285714`).

## Transcription doubts

- Line 12 ends with a 6-letter group `viiati` and line 13 ends with a 4-letter group `mooi` (`6 + 4 = 10` letters, preserving the exact 500-letter length and aligning all blocks before and after lines 12-13).
- Cursive handwriting and radio-operator reception noise (`c`/`e`, `u`/`n`, `k`/`h`, `o`/`a`, `p`/`f`, `g` for soft sign `q`) affect 35 words and 10 short/corrupted spans; all literal scan letters are preserved in `ciphertext.txt` and `decryption.txt`, and every letter not given by the key is explicitly bracketed in `reading.md` and `alignment.tsv`.

## Remaining gaps

- Ten spans remain doubtful (`snemxan`, `otovetcnino`, `t`, `dc`, `potgc`, `uxaonciobikustaviiaistapeejidetoaineklenrkekkolovocvoe`, `posuekvl`, `tbextino`, `out`, `ri`) due to dense Morse/handwriting corruption on the single surviving Toruń witness.
- Checking a second archival reception (e.g., British HW 12 or another Polish station) would clean up the corrupted letters and recover the 10 doubtful spans.

## Escalation

- [x] known-keys: Key 44 of `targets/moscow1920no521` applied unchanged.
- [x] siblings: `moscow1920no521` is the only other text in this key held here.
- [ ] retry: a second reading of the groups on PDF p. 40 against the scan, by a reader who does not see the decryption.
- [ ] print: British HW 12 or another Polish reception of radiogram 483 not searched.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Kopp, Berlin, to Chicherin, Moscow, 13 November 1920](https://www.ww1ciphers.com/m/2765) (his count: deciphered). 39% of his words stand without brackets; our key on our transcription gives 30% letter for letter. State kept (read in part).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Kopp, Berlin, to Chicherin, Moscow, 13 November 1920](https://www.ww1ciphers.com/m/2765). 39% of the words of his text stand without brackets. Our own key on our own transcription gives 30% letter for letter. State kept.
