# Viktor Kopp and Skipek to Moscow (for Gia-bei and Leviman), Berlin to Moscow, 20 November 1920: SALAMBO Radiogram (indicator 50437) on destitute Azerbaijani students, chronic lack of funds, and Miliuo's arrival (CAW-WBH I.301.8.660/7 p. 27, catalogue 12137)

Status: read in part (`43 / 85` exact words = `50.6%`, `367 / 437` exact letter cells = `84.0%`, `0.0%` unmarked differences).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json) · [Prior Art](PRIOR_ART.md)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.660 part 7, fol. 739 (pencil 867), Toruń docket 2794, PDF p. 27 ([Archive PDF](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=27), Catalogue `#12137`).
- **Cipher System**: Soviet NKID **SALAMBO** single ragged columnar transposition over Latin-transliterated Russian (`x` proper-name delimiter, `q` = `ь/ъ`, `j` = `ж`, `c` = `ц`, `ch` = `ч`, `sh` = `ш`, `w`/`iu` = `ю`, `ia` = `я`).
- **Two-Digit SALAMBO Key-Number System (`KKLLL`)**: The 5-digit indicator `50437` (spoken in the header as `salambo piat nul tchetyre tri sem stop` and confirmed at the foot as `50437 Kopp`) identifies shared Moscow–Berlin keybook entry **`50`** and exact ragged grid length **`437`** cells (87 five-letter groups plus final 2-letter group `id`). Applying `targets/kopp1920no627/key.json` (SALAMBO Key 50, indicator `50999`, width `26`) unchanged decrypts all `437` cells directly with zero free parameters.

## Historical Summary

Intercepted at Toruń on 20 November 1920 at 11:18 (operator Faustmann, Poznan/Berlin -> Moscow): a three-part SALAMBO dispatch signed by Viktor Kopp containing (1) an appeal for Gia-bei reporting that Azerbaijani students are without funds in extreme need and requesting urgent assistance, (2) a postscript from Kopp stating that supporting the students is impossible due to the lack of an allocation and that in view of the chronic lack of funds he can execute such orders only upon transfer of the necessary sums, and (3) a postscript from Skipek to Leviman reporting that Miliuo arrived that day, that he has no funds for him at all, and asking whether and when Moscow will send funds.

## Verification and Statistical Controls

- **Replay (`docs/_replay.py --check`)**: `43 / 85` exact words (`50.6%`), `367 / 437` exact letter cells (`84.0%`), `0` unmarked differences (`0.0%`), `0` unread words, `reproduces (every difference marked)`.
- **5,000-trial non-circular controls (`control.py`)**:
  - Random 26-column order permutation control: `z = +8.65` (`0 / 5,000` exceedances).
  - Random ciphertext stream shuffle control: `z = +9.02` (`0 / 5,000` exceedances).

## Transcription doubts

- Single-witness cursive intercept by operator Faustmann (`I.301.8.660/7` p. 27) shows minor Morse reception slips and cursive `u`/`n`, `e`/`l`, `o`/`a`, `t`/`f` confusions across 70 of 437 letter cells (16.0%), all explicitly bracketed in `reading.md`.
- Group 58 (`idbkk`) carries an ink blot/correction over the third letter; proper names `gia` `beie`, `levimana`, `miliuo`, and `skipek` are read directly from the `x`-delimited spans.

## Remaining gaps

- 42 words in `reading.md` carry single-letter wireless or cursive reception brackets (all 42 are fully legible in context; `0` words remain unread). No second archival witness (e.g. NKID incoming file in Moscow) is available to resolve the remaining 70 individual letter slips.

## Escalation

- [x] Archival witness transcribed and SHA-256 recorded in `sources.tsv`
- [x] Unchanged sibling key (`targets/kopp1920no627/key.json`, SALAMBO Key 50) verified via `docs/_replay.py --check` (`0.0%` unmarked)
- [x] Non-circular 5,000-trial statistical controls passed (`z = +8.65`, `0 / 5,000`)
- [ ] Optional: locate a second archival witness in Moscow NKID files to eliminate single-letter Morse reception slips
