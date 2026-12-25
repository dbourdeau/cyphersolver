# Notes — `salambo1920no700` (Cat. #6638)

Status: Decoded and read in part under unchanged frozen 25-column SALAMBO Key `79` (`targets/chicherin1920no7423/key.json`), with two 5-character missing-group gaps aligned at exact group boundaries (`offset 280` after group 56 and `offset 540` after group 108).

## Mechanism & Statistical Verification
- **Source**: CAW-WBH, NDWP Division II, `I.301.8.660`, part 5, PDF pp. 98–99 (Toruń 5064, fols. 658–659), Viktor Kopp (Berlin) to Georgy Chicherin (Moscow), dispatch no. 700 of 9 December 1920, indicator `79595`.
- **Unchanged Sibling Key**: 25-column SALAMBO Key `79` from `targets/chicherin1920no7423/key.json`, applied without modifying a single column index.
- **Gap Alignment**: The Polish intercept preserves 117 groups (584 received letters + 1 `?` on short group `geue?` = 585 cells) against the 595-cell length declared by `79595`. Placing two 5-character gaps at exact 5-letter group boundaries (`offset 280` and `offset 540`) locks all 25 columns into alignment and recovers coherent Russian diplomatic prose (`moskovskih i petrogradskih`, `proshu srochnogo otveta`, `organizovano izdatelstvo russkih tehnicheskih knig v germanii`, `nauki i tehniki za poslednie gody i tehnicheskoi biblioteki`, `zaprosy prosbu napravliat na imia koppa predsedateliu ...`).
- **Non-Circular Controls (`control.py`, 58 external Russian bigrams, zero local files)**:
  - **Fixed-mask 5,000-trial random permutation control**: `z = +7.00`, `0/5,000` ties (`p < 0.0002`).
  - **Equal-budget 100-trial 2-gap search null** (every random 25-col key given the exact same 2-gap group-boundary search budget): `z = +7.40`, `0/100` ties.

## Transcription doubts
- Cursive handwriting on Toruń 5064 exhibits standard Polish-station Latin-script confusions (`n`/`u`, `r`/`v`, `s`/`x`, `b`/`l`, `m`/`u`), visible in words like `geruaniix` (`germanii`), `zapoxlednil` (`za poslednie`), `billiotuki` (`biblioteki`), and `zapvosy` (`zaprosy`). All literal readings are preserved faithfully in `ciphertext.txt`.
- Group 74 (`geue`) has 4 written letters and is padded with 1 `?` (`geue?`).
- Group 7–8 on p. 98 line 2 (`sksvon daum`) splits cleanly as two 5-letter groups (`sksvo ndaum`); group 24 (`kupski` on p. 99 line 1) reads as 5-letter `kupsk` (confirmed by column alignment across blocks 5–14).

## Remaining gaps
- **Two 5-character missing-group gaps** (`offset 280`, `offset 540`) and **1 short-group cell** (`geue?`) account for 11 `?` cells out of 595.
- **Rows 1–7** contain denser cursive/telegraph corruption than Rows 8–24 and are only partially read (`vvidu`, `dlia raboty`, `komitete`, `v berlin`).

## Escalation
- [x] Verified zero collisions against `origin/main` `targets/` and all open/closed GitHub PRs for Cat. `#6638` / `79595`.
- [x] Verified both fixed-mask (5,000 trials) and equal-budget 2-gap (100 trials) non-circular controls.
- [ ] Optional second-station witness check in CAW-WBH to recover the two dropped 5-letter groups and clean up Rows 1–7.
