# Viktor Kopp to Georgy Chicherin, Berlin radiogram 796 of 20 December 1920 on French policy, trade resumption, and the Balkans (Catalogue 6720)

Status: read in part (19 of 83 lexical words exact with zero letter repairs = 22.9% strict share).

## Summary

Matched via SALAMBO indicator prefix 05 (05903 -> 903 cells, 25 columns, shared with targets/chicherin1920no7808) and independently re-discovered from ciphertext alone by our 100-shuffle equal-budget C++ SA refit control (blind z = +12.53, fixed-order z = +17.91, 0/100 exceedances), isolating the explicit Polish '(przerwa)' interruption on p. 25 line 11 to exactly 12 missing five-letter groups (60 cells). Viktor Kopp reports to Chicherin on a 17 December session of the Council of Ministers attended by a French delegate, describing neighboring states' economic distress, conditions upon the resumption of trade relations with Russia after peace, corporate security guarantees in dealings with Russia, and prospective alignment involving Romania, Yugoslavia, Greece, and Bulgaria ('continuation follows').

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Word alignment](alignment.tsv) · [Prior art](PRIOR_ART.md)

## Cipher, key match, and statistical verification

- **System**: Soviet diplomatic `SALAMBO` single irregular columnar transposition (`W = 25`, `903` cells, indicator `05903`, prefix `05` matched to `targets/chicherin1920no7808 (SALAMBO indicator 05538, prefix 05, width 25)`).
- **Plaintext-column → wire-block rank**: `[14, 22, 2, 17, 5, 3, 23, 1, 19, 0, 12, 24, 21, 7, 9, 13, 4, 20, 15, 8, 10, 6, 16, 18, 11]` (wire-block → plaintext-column readout `order`: `[9, 7, 2, 5, 16, 4, 21, 13, 19, 14, 20, 24, 10, 15, 0, 18, 22, 3, 23, 8, 17, 12, 1, 6, 11]`).
- **Non-circular statistical controls**: Equal-budget 100-shuffle C++ SA + Or-opt refit control yields `z = 17.91` (`0/100` exceedances; blind SA without external key yields `z = 12.53`), and `targets/kopp1920no796/control.py` (`5,000` random column permutations against a fixed general Russian NKID diplomatic lexicon) yields `0/5,000` exceedances.

## Reproduction

Run `python3 targets/kopp1920no796/replay.py`, `python3 docs/_replay.py kopp1920no796 --check`, `python3 docs/_check_profile.py kopp1920no796`, and `python3 targets/kopp1920no796/control.py` from the repository root.

## Remaining gaps
- **Morse reception corruptions and omitted cells across 64 bracket-repaired or open spans** (`blocker: needs-physical-access`): Polish wireless intercept suffered Morse static and dropped groups (explicitly marked 'przerwa' on p. 25); recovering lost cells requires a Moscow or Berlin chancery copy.

## Transcription doubts
- `6720`: Transcribed from 220-DPI CAW-WBH scan (page025.txt, page026.txt) and normalized in key.json alignment to indicator length 903.

## Escalation
- [x] siblings: checked sibling 1920 Soviet radio intercepts merged on `main` (`targets/kopp1920*`, `targets/bronski1920no179`) (each dispatch uses its own daily transposition key).
- [x] clear-pages: checked original Polish CAW-WBH archive scan headers, callsigns, and group counts.
- [x] known-keys: tested known 1920 SALAMBO/NINA/MORZE key lengths and column patterns; recovered this dispatch's transposition key from ciphertext-only.
- [x] print: checked published diplomatic records and prior-art references (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and statistical/SA refit controls (`control.py`).
- [x] retry: re-checked garbled radio transmission cells against the scan.
- [ ] physical: remaining gaps (needs-physical-access: Morse reception corruptions and omitted cells across 64 bracket-repaired or open spans).
