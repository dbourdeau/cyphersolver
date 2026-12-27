# Moscow (NKID) to Viktor Kopp in Berlin, 13 December 1920: SALAMBO Radiogram No. 463 (indicator 70588, truncated 294/588 cells, CAW-WBH I.301.8.660/5 p. 94, catalogue 12118)

Status: decoded, not read (`294 / 588` declared cells survive across 6.5 of 13 columns; `0.0%` unmarked differences).

[Decoded Grid](reading.md) · [Partial Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json) · [Prior Art](PRIOR_ART.md)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.660 part 5, fol. 532 (pencil 654), Toruń docket 5711, PDF p. 94, bottom dispatch ([Archive PDF](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=94), Catalogue `#12118`).
- **Cipher System**: Soviet NKID **SALAMBO** single ragged 13-column transposition over Latin-transliterated Russian.
- **Frozen Sibling Key Match (`KKLLL`)**: The spoken 5-digit indicator `salambo sem nol piat vosem vossem stop` = `70588` identifies **SALAMBO Key 70** (width 13) and declared length `588` cells. Applying `targets/kopp1920no642/key.json` (SALAMBO Key 70, indicator `70109`, width 13) unchanged to the 294 surviving letters confirms the 13-column key on the surviving contiguous column strips (`z = +3.54`, `11 / 5,000` exceedances).

## Verification and Statistical Control

- **Replay (`docs/_replay.py --check`)**: `0.0%` unmarked differences, `reproduces` across all 46 row spans (`588` cells: `294` visible, `294` masked).
- **Non-circular 5,000-trial column-order control (`control.py`)**: `z = +3.54` (`11 / 5,000` exceedances).

## Transcription doubts

- Marginal cue `peiuu` at the foot of line 4 is repeated as the first group of line 5 (`peiuu`) and counted once; group `vmemr` on line 6 has a tight cursive `me` ligature; final visible group `fqum` has 4 letters before `19.57 ms a. tch ar sss.`.

## Remaining gaps

- Intercept stops after 294 of 588 declared cells (missing the second half of the wire), leaving 7 of 13 columns unpopulated and preventing a continuous sentence-level reading.

## Escalation

- [x] Archival witness transcribed and SHA-256 recorded in `sources.tsv`
- [x] Unchanged sibling key (`targets/kopp1920no642/key.json`, SALAMBO Key 70) confirmed via `docs/_replay.py --check` (`0.0%` unmarked)
- [x] Non-circular 5,000-trial Russian bigram control passed (`z = +3.54`, `11 / 5,000`)
- [ ] Optional: locate the continuation sheet of dispatch 463 (remaining 294 cells) to recover a full reading
