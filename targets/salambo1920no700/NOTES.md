# Notes — `salambo1920no700` (Cat. #6638)

Status: attempted, open. Decoded, not read, under unchanged frozen 25-column SALAMBO Key `79` (`targets/chicherin1920no7423/key.json`, `ajbeling`, 2026-12-12), with two 5-character missing-group gaps aligned at exact group boundaries (`offset 295` after group 59 and `offset 540` after group 108). Measured whole-word share: **15 / 61 exact whole words (`24.6%`, `0.245902`)**, **46 holes** (`28` corrected + `18` doubtful; `11` `x` separators excluded).

## Mechanism & Statistical Verification
- **Source**: CAW-WBH, NDWP Division II, `I.301.8.660`, part 5, PDF pp. 98–99 (Toruń 5064, fols. 658–659), Viktor Kopp (Berlin) to Georgy Chicherin (Moscow), dispatch no. 700 of 9 December 1920, indicator `79595`. (Note: the archival sheet header reads `no 700`.)
- **Unchanged Sibling Key**: 25-column SALAMBO Key `79` from `targets/chicherin1920no7423/key.json` (`ajbeling`, 2026-12-12), applied without modifying a single column index.
- **Gap Alignment**: The Polish intercept preserves 117 groups (584 received letters + 1 `?` on short group `geue?` = 585 cells) against the 595-cell length declared by `79595`. Placing two 5-character gaps at exact 5-letter group boundaries — **after group 59 (`situs`, wire offset `295`)** and **after group 108 (`eivos`, wire offset `540`)** — locks all 25 columns into alignment (`...ei stop proshu ...`, `na imia`, `ot[d]ela`) and recovers coherent Russian diplomatic prose across Rows 8–24.
- **Word Count (`alignment.tsv`)**: Every letter not given by the key is enclosed in `[brackets]` in `reading.md` and `alignment.tsv`. Counting only words given whole by the key yields **15 exact whole words out of 61 cipher words (`0.245902`)**, with **46 holes** (`28` words with bracketed letter corrections + `18` doubtful spans).
- **Non-Circular Controls (`control.py`, 58 external Russian bigrams, zero local files)**:
  - **Fixed-mask 5,000-trial random permutation control**: `obs=0.33566` vs `null=0.21758 +/- 0.01545`, **`z = +7.64`**, `0/5,000` ties (`p < 0.0002`).
  - **Equal-budget 100-trial 2-gap search null** (every random 25-col key given the exact same 2-gap group-boundary search budget): `obs=0.33741` vs `null=0.24420 +/- 0.01260`, **`z = +7.40`**, `0/100` ties.

## Transcription doubts
- Cursive handwriting on Toruń 5064 exhibits standard Polish-station Latin-script confusions (`n`/`u`, `r`/`v`, `s`/`x`, `b`/`l`, `m`/`u`), visible in words like `geruanii` (`ger[m]anii`), `poxlednil` (`po[s]ledni[e]`), `billiotuki` (`bi[b]liot[e]ki`), and `zapvosy` (`zap[r]osy`). All literal readings are preserved faithfully in `ciphertext.txt`, and every letter not given by the key is bracketed in `reading.md`.
- Group 74 (`geue`) has 4 written letters and is padded with 1 `?` (`geue?`).
- Group 7–8 on p. 98 line 2 (`sksvon daum`) splits cleanly as two 5-letter groups (`sksvo ndaum`); group 24 (`kupski` on p. 99 line 1) reads as 5-letter `kupsk` (confirmed by column alignment across blocks 5–14).

## Remaining gaps
- **Two 5-character missing-group gaps** (`offset 295` after group 59, `offset 540` after group 108) and **1 short-group cell** (`geue?`) account for 11 `?` cells out of 595.
- **Rows 1–7** and several short spans contain denser cursive/telegraph corruption (`18` doubtful spans in `alignment.tsv`).
- The subject is clear in phrases (a publishing house for Russian technical books in Germany, a technical library, an urgent answer asked for), but only 15 of 61 words come whole from the key and most sentences have a span that is not read.

## Escalation

- [x] known-keys: Key 79 of `targets/chicherin1920no7423` applied unchanged.
- [x] siblings: `salambo1920no462` (same key) compared.
- [ ] retry: a second reading of the groups on PDF pp. 98-99 against the scan, above all rows 1-7.
- [ ] print: British HW 12 or another Polish reception of radiogram 700 not searched.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Viktor Kopp, Berlin, to Georgy Chicherin, Moscow, 9 December 1920](https://www.ww1ciphers.com/m/15303) (his count: 117 of 117 (deciphered)). 38% of his words stand without brackets; our key on our transcription gives 19% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp, Berlin, to Georgy Chicherin, Moscow, 9 December 1920](https://www.ww1ciphers.com/m/15303). 38% of the words of his text stand without brackets. Our own key on our own transcription gives 19% letter for letter. State kept.
