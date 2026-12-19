# Viktor Kopp to Georgy Chicherin, very urgent Berlin radiogram 480 of 12 November 1920 for the Soviet Admiralty (Catalogue 6863)

Status: read in part (10 of 54 lexical words exact with zero letter repairs = 18.5% strict share).

## Summary

Applying the German operator's 'bitte lesen' correction at the foot of p. 115 and matching SALAMBO indicator prefix 27 (27445 -> 445 cells, 30 columns, shared with targets/salambo501_1920) uniquely places two omitted 5-letter groups after group 81 (between lines 4 and 5 of p. 115), proven by row-boundary word wraps ('stop | parohod', '[sedq]mogo | noiabria', 'gra[d]usov', 'vosto[c]hnoi dolgoty'). Viktor Kopp transmits a very urgent maritime message for the Soviet Admiralty reporting the November departure of prisoner/medical repatriation steamers bound for Petrograd, giving exact Baltic Sea rendezvous coordinates in degrees and minutes of north latitude and east longitude, wireless callsign data, and accompanying steamer names.

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Word alignment](alignment.tsv) · [Prior art](PRIOR_ART.md)

## Cipher, key match, and statistical verification

- **System**: Soviet diplomatic `SALAMBO` single irregular columnar transposition (`W = 30`, `445` cells, indicator `27445`, prefix `27` matched to `targets/salambo501_1920 (SALAMBO indicator 27908, prefix 27, width 30; column order reported in issue #2243 by Craig Vander Galien)`).
- **Plaintext-column → wire-block rank**: `[7, 21, 10, 29, 22, 11, 15, 18, 0, 3, 5, 8, 12, 16, 13, 17, 19, 14, 2, 25, 4, 23, 9, 1, 20, 26, 27, 6, 24, 28]` (wire-block → plaintext-column readout `order`: `[8, 23, 18, 9, 20, 10, 27, 0, 11, 22, 2, 5, 12, 14, 17, 6, 13, 15, 7, 16, 24, 1, 4, 21, 28, 19, 25, 26, 29, 3]`).
- **Non-circular statistical controls**: Equal-budget 100-shuffle C++ SA + Or-opt refit control yields `z = 27.02` (`0/100` exceedances; blind SA without external key yields `z = 27.02`), and `targets/kopp1920no480/control.py` (`5,000` random column permutations against a fixed general Russian NKID diplomatic lexicon) yields `0/5,000` exceedances.

## Reproduction

Run `python3 targets/kopp1920no480/replay.py`, `python3 docs/_replay.py kopp1920no480 --check`, `python3 docs/_check_profile.py kopp1920no480`, and `python3 targets/kopp1920no480/control.py` from the repository root.

## Remaining gaps
- **Morse reception corruptions and omitted cells across 44 bracket-repaired or open spans** (`blocker: needs-physical-access`): Polish wireless intercept suffered Morse static and dropped groups; recovering lost cells requires a Moscow or Berlin chancery copy.

## Transcription doubts
- `6863`: Transcribed from 220-DPI CAW-WBH scan (page114.txt, page115.txt) and normalized in key.json alignment to indicator length 445.

## Escalation
- [x] siblings: checked sibling 1920 Soviet radio intercepts merged on `main` (`targets/kopp1920*`, `targets/bronski1920no179`) (each dispatch uses its own daily transposition key).
- [x] clear-pages: checked original Polish CAW-WBH archive scan headers, callsigns, and group counts.
- [x] known-keys: tested known 1920 SALAMBO/NINA/MORZE key lengths and column patterns; recovered this dispatch's transposition key from ciphertext-only.
- [x] print: checked published diplomatic records and prior-art references (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and statistical/SA refit controls (`control.py`).
- [x] retry: re-checked garbled radio transmission cells against the scan.
- [ ] physical: remaining gaps (needs-physical-access: Morse reception corruptions and omitted cells across 44 bracket-repaired or open spans).
