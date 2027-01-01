# lutovinov1921no191: Soviet NKID Moscow to Polpred Yuri Lutovinov in Berlin (Maassenstrasse 9), 10 May 1921: SWET Radiogram Nr 191 (Moscow Nr 2226/s) counter-intelligence directive ordering the immediate removal of untrustworthy collaborator 'Viking' (CAW-WBH I.301.8.660/4 p. 127, catalogue 6486)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `13 / 14 = 92.86%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 21-column SWET Order `076`; `62 / 64 = 96.9%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF p. 127` (`I_301_8_660_4.pdf`, PDF pp. `127`):

- **Clear heading:** `nr 127 w 42 - lutowinof berlin maassenstr. 9 / nr 191 swet`
- **Clear closing:** `10 mai 1921 nr 2226/s`

Urgent counter-intelligence directive from Moscow (Nr 2226/s) to acting Soviet representative Yuri Lutovinov at Maassenstrasse 9 in Berlin warning that reliable intelligence shows his collaborator codenamed 'Viking' is untrustworthy and ordering his immediate removal from duties; blind out-of-sample cross-check of independently recovered (matching David Oranchak's 21 Dec 2026 order for #9079) 21-column SWET Order 076.

### Deciphered Russian Text (`reading.md`)

> Получены достоверные сведения "Викинг" ваш со[трудник] не заслуживает доверия. Немедленно устраните его от дел.

### English Translation (`translation.md`)

> Reliable intelligence has been received: "Viking," your collaborator, is not trustworthy. Immediately remove him from affairs.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `32` five-digit groups (`160` inked digits, `32` distinct groups), starting with opener `24608` and periodic 25-group counters at zero-based indices `[25]`.
- **SWET Order `076` (width `21`):** Column readout permutation `wire_block_to_grid_col_zero_based = [0, 13, 15, 6, 17, 8, 11, 12, 2, 10, 5, 16, 4, 19, 20, 3, 9, 14, 1, 7, 18]` with terminal zero fill `2`, yielding `128` payload digits (`64` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding all Batch 56/57 SWET targets and `swet1921`):
  1. 96-cell substitution-table permutation control: `z = 4.12`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control: `z = 4.59`, `0 / 5000` exceedances.
  3. `128`-digit stream permutation control: `z = 4.67`, `0 / 5000` exceedances.

## Transcription doubts

- `L01–L05` (32 handwritten groups, PDF p. 127): Clean Polish Toruń wireless reception copied by Corporal Zymanski on 12 May 1921 at 22:30. Pairs `26–31` (`74-03-11-81-08-89` = `шрущенихо`) reflect wireless digit slips in `сотрудник` (`со[трудник]`), preserved unedited in `transcription.txt` and bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 1 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 127 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–57 dispatches across `CAW-WBH I.301.8.660` parts 4–5 (`#6486` and `#9079` independently cross-verify the independently recovered (matching David Oranchak's 21 Dec 2026 order for #9079) 21-column Order `076` with zero free parameters on `#6486`).
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `127`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); covert NKID/Comintern/Cheka wires in this series were omitted from published Soviet diplomatic volumes.
- [x] key-rebuild: Exact `21`-column permutation `[0, 13, 15, 6, 17, 8, 11, 12, 2, 10, 5, 16, 4, 19, 20, 3, 9, 14, 1, 7, 18]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult RGASPI (Comintern Executive Committee / Small Bureau Fonds `f. 495` and West European Secretariat `f. 499`) and AVP RF Moscow for the signed outgoing Russian originals.
