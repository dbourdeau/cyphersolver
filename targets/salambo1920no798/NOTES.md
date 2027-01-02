# SALAMBO Radiogram 798 (Kopp to Chicherin, 20 December 1920) — Notes

Status: attempted, open. Decoded, not read (12 / 70 exact whole words = `17.1%` / `0.171429`, 58 holes; non-circular 5,000-trial Russian bigram control `obs=0.47609` vs `null=0.35568 +/- 0.01982`, `z = +6.08`, `0/5000` ties).

## Summary

The key and the layout are right, and phrases stand out (the continuation of no. 797 from Lapinsky, an extract from a bulletin of the Polish foreign ministry of 18 December, a conflict with Dashinsky). But the twelve words that the key gives whole are mostly small ones (*i*, *kak*, *o*, *s*, *esli*), and two columns are lost, so the text does not build sentences.

Viktor Kopp's Berlin-to-Moscow radiogram no. 798 of 20 December 1920 (`SALAMBO 93809`, Catalogue #6721, CAW-WBH I.301.8.660 part 6, PDF pp. 27–28, Toruń reception `5367`), decoded under the unchanged frozen 24-column SALAMBO Key `93` (`targets/kopp1920no667/key.json`, indicator `93671`).

- **Scan-verified transcription corrections**:
  1. `arjx` (p. 27, L04 group 7) reads **`arjsx`** (5 letters) on the scan.
  2. `qdt` before `gnden` (p. 28, L03) is a crossed-out false start on the scan and is omitted.
  3. `iohi?` before `ikoie` (p. 28, L08) reads **`iohir`** (5 letters) on the scan (restoring `maseria` = `ma[t]eria[l]` on row 32).
  4. Near the top of p. 28 (groups 69–74, column 0), all 6 groups on line 1 (`tasgt ooeii sotoa sesoo otatk nmpad`) are written as 5-letter groups on the scan; 1 letter was dropped in transmission/reception inside column 0, and inserting a single `?` at wire offset `365` (after group 73 `otatk`) aligns all subsequent columns (`12, 9, 6, 13, 3, 7, 15, 5, 14, 20, 21`).
- **Word count (`alignment.tsv`)**: Every letter not given by the key is enclosed in `[brackets]` in `reading.md` and `alignment.tsv`. Counting only words given whole by the key yields **12 / 70 exact whole words (`0.171429`)** and **58 holes** (`34` corrected words + `24` doubtful spans; `5` `x` separators excluded).
- **Non-circular control (`control.py`)**: Applying the unchanged frozen Key `93` readout order over 5,000 random 24-column permutations with general Russian Latin-transliteration bigrams yields observed `0.47609` vs. null `0.35568 +/- 0.01982`, **`z = +6.08`**, **`0/5000` ties**.

## Transcription doubts

- Standard handwritten cursive `u`/`n`, `o`/`a`, `e`/`c`, and radio-operator reception noise occur across Sheets I–II; all literal scan letters are preserved in `ciphertext.txt` and every non-key letter is bracketed in `reading.md` and `alignment.tsv`.
- One letter is missing near the top of p. 28 (groups 69–74, column 0) with no visible 4-letter group on line 1 (`tasgt ooeii sotoa sesoo otatk nmpad`); the 1-character gap is placed at the group 73/74 boundary (`offset 365`).

## Remaining gaps

- **Missing Sheet III (83 cells)**: Sheet III of Toruń reception `5367` is absent from CAW-WBH I.301.8.660 part 6 between pp. 28 and 29, leaving **columns `2`, `10`, and rows 19–33 of column `21` (1-based column `22`)** completely lost (`83` `?` cells).
- **1-character reception drop**: 1 `?` cell at wire offset `365` (row 31 of column `0`), bringing total missing/gap cells to `84 / 809`.
- **Garbled words of Sheets I-II** (`workable`): George Lasry's fuller reading (m/15310) was checked on 30 Dec 2026. It restores the same words as ours and some others, such as Грабским, польско-французских and безнадежно, but none of them is given by the key, so they stay holes. Re-reading those groups on the scan could turn some into exact words.

## Escalation

- [ ] Search other CAW-WBH I.301.8.660 parts or British HW 12 intercepts for Sheet III (or a complete copy) of Berlin radiogram 798 (`93809`, 20 Dec 1920) to restore lost columns 2, 10, and lower 21 (1-based 22).

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- ww1ciphers m/15310: https://www.ww1ciphers.com/m/15310 (Groups read: site 0 of 145 (first reading in site commit c8e38eb19 2026-12-30 12:56:47 ); Cyphersolver: CS 17.1% of words). Credit asked: Feng-Yi Wang (first partial reading, 25 Dec 2026); George Lasry (extended reading, 30 Dec 2026)

## Verification of George Lasry's readings (30 December 2026)

His reading of 6721 (m/15310) was checked word by word against the Key 93 output of our transcription. His groups are ours, but his read-out order is ours shifted by one and gives broken rows, so our grid was used.

- **Verified.** None of his units. The words he reads exactly were already exact in our count.
- **Plausible, not counted.** 34 words: our own restorations and his alternatives (Грабским, иностранных дел,
  польско-французских, продолжает, Франция, безнадежно, оказывать материальную помощь, американского ...). Each needs
  letters the key does not give or crosses lost cells.
- **Counts.** Unchanged at 12/70 (0.171429). The state stays "decoded, not read" and the class "not read".
- **Files.** [lasry_verification.tsv](lasry_verification.tsv) and [lasry_verification.md](lasry_verification.md).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp to Georgy Chicherin, 20 December 1920](https://www.ww1ciphers.com/m/15310). 65% of the words of his text stand without brackets. Our own key on our own transcription gives 7% letter for letter. State kept.
