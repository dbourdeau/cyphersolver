# Viktor Kopp to Georgy Chicherin, Berlin (Nauen) to Moscow, 10 November 1920: SALAMBO Radiogram No. 462 (indicator 79593, truncated 335/593 cells, CAW-WBH I.301.8.660/7 p. 21, catalogue 6896)

Status: decoded, not read (`335 / 593` declared cells survive across 14 of 25 columns; `0.0%` unmarked differences).

[Decoded Grid](reading.md) · [Partial Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json) · [Prior Art](PRIOR_ART.md)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.660 part 7, fol. 733 (pencil 861), PDF p. 21, bottom typewritten dispatch ([Archive PDF](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=21), Catalogue `#6896`).
- **Cipher System**: Soviet NKID **SALAMBO** single ragged 25-column transposition over Latin-transliterated Russian.
- **Frozen Sibling Key Match (`KKLLL`)**: The spoken 5-digit indicator `salambo siem dieviat piat diebiat tri` = `79593` identifies **SALAMBO Key 79** (width 25) and declared length `593` cells. Applying `targets/chicherin1920no7423/key.json` (SALAMBO Key 79, indicator `79480`, width 25) unchanged to the 335 surviving typewritten letters (67 five-letter groups) immediately populates 14 of 25 columns with coherent Russian purchasing/telegraphic fragments (`xteleg[r]a`, `poluch[e]n`, `tel[e]gr[a]m`, `stop`, `zakupi[t]q`, `tysiac[h]`, `kupitq`, `ojid[a]`).

## Verification and Statistical Control

- **Replay (`docs/_replay.py --check`)**: `0.0%` unmarked differences, `reproduces` across all 24 row spans (`593` cells: `335` visible, `258` masked).
- **Non-circular 5,000-trial column-order control (`control.py`)**: `z = +6.62` (`0 / 5,000` exceedances).

## Transcription doubts

- Typewritten intercept is clean except for minor overstrikes in group 1 (`xhotd`, overstruck `l` before `t`) and line 6 (`yepen runha`, closely spaced with an overstruck letter between them). Both are preserved conservatively as 5-letter groups matching the 335-cell prefix.

## Remaining gaps

- Intercept stops after group 67 (`lilie ar. ar.`), leaving 258 of 593 declared cells (11 of 25 columns) missing and preventing a continuous sentence-level reading.

## Escalation

- [x] Typewritten archival witness transcribed and SHA-256 recorded in `sources.tsv`
- [x] Unchanged sibling key (`targets/chicherin1920no7423/key.json`, SALAMBO Key 79) confirmed via `docs/_replay.py --check` (`0.0%` unmarked)
- [x] Non-circular 5,000-trial Russian bigram control passed (`z = +6.62`, `0 / 5,000`)
- [ ] Optional: locate a complete archival witness of dispatch 462 (593 cells) to recover the missing 11 columns
