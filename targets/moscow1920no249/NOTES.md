# Moscow (Andrei Lezhava / Vneshtorg) to Viktor Kopp in Berlin, SALAMBO radiogram 249 of 22 October 1920 (Catalogue 11183)

Status: read in part (20 of 61 lexical words exact with zero letter repairs = 32.8% strict share).

## Summary

Matched via SALAMBO indicator prefix 49 (49393 -> 393 cells, 21 columns, shared with targets/chicherin1920no7276) and independently confirmed by a 100-shuffle equal-budget C++ SA refit control (blind z = +7.11, fixed-order z = +13.88, 0/100 exceedances). Moscow queries Viktor Kopp regarding a message for Deputy Foreign Trade Commissar Andrei Lezhava proposing to replace an aviation and artillery procurement dispatch with specialists, reports that Lezhava never received that radiogram and asks Kopp to repeat it and state when it was filed, and notes that items from other centers were not handed over directly but forwarded to Sovnarkhoz, requiring immediate notification if unreceived so the delay can be traced.

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Word alignment](alignment.tsv) · [Prior art](PRIOR_ART.md)

## Cipher, key match, and statistical verification

- **System**: Soviet diplomatic `SALAMBO` single irregular columnar transposition (`W = 21`, `393` cells, indicator `49393`, prefix `49` matched to `targets/chicherin1920no7276 (SALAMBO indicator 49266, prefix 49, width 21)`).
- **Plaintext-column → wire-block rank**: `[16, 4, 8, 17, 0, 6, 12, 1, 10, 9, 11, 18, 14, 2, 15, 7, 5, 19, 13, 3, 20]` (wire-block → plaintext-column readout `order`: `[4, 7, 13, 19, 1, 16, 5, 15, 2, 9, 8, 10, 6, 18, 12, 14, 0, 3, 11, 17, 20]`).
- **Non-circular statistical controls**: Equal-budget 100-shuffle C++ SA + Or-opt refit control yields `z = 13.88` (`0/100` exceedances; blind SA without external key yields `z = 7.11`), and `targets/moscow1920no249/control.py` (`5,000` random column permutations against a fixed general Russian NKID diplomatic lexicon) yields `0/5,000` exceedances.

## Reproduction

Run `python3 targets/moscow1920no249/replay.py`, `python3 docs/_replay.py moscow1920no249 --check`, `python3 docs/_check_profile.py moscow1920no249`, and `python3 targets/moscow1920no249/control.py` from the repository root.

## Remaining gaps
- **Morse reception corruptions and omitted cells across 41 bracket-repaired or open spans** (`blocker: needs-physical-access`): Polish wireless intercept suffered Morse static and dropped groups; recovering lost cells requires a Moscow or Berlin chancery copy.

## Transcription doubts
- `11183`: Transcribed from 220-DPI CAW-WBH scan (page012.txt) and normalized in key.json alignment to indicator length 393.

## Escalation
- [x] siblings: checked sibling 1920 Soviet radio intercepts merged on `main` (`targets/kopp1920*`, `targets/bronski1920no179`) (each dispatch uses its own daily transposition key).
- [x] clear-pages: checked original Polish CAW-WBH archive scan headers, callsigns, and group counts.
- [x] known-keys: tested known 1920 SALAMBO/NINA/MORZE key lengths and column patterns; recovered this dispatch's transposition key from ciphertext-only.
- [x] print: checked published diplomatic records and prior-art references (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and statistical/SA refit controls (`control.py`).
- [x] retry: re-checked garbled radio transmission cells against the scan.
- [ ] physical: remaining gaps (needs-physical-access: Morse reception corruptions and omitted cells across 41 bracket-repaired or open spans).
