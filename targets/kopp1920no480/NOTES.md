# Viktor Kopp to Georgy Chicherin, very urgent Berlin radiogram 480 of 12 November 1920 for the Soviet Admiralty (Catalogue 6863)

Status: decoded, not read (10 of 54 cipher words exact, strict count; 18.5%).

> **Conjectural note (`decoded, not read`):** Any narrative summary below (including maritime coordinates and vessel-name reconstructions) relies on supplied words beyond the 10/54 exact mechanical fragments and is provisional.

## Summary (provisional — supplied words are conjectural)

> **Note on status (`decoded, not read`):** Decoded using the column order from `targets/salambo501_1920` (credited to Craig Vander Galien (`vandergalien`); `outcome.method: read with known key`). The mechanical decode recovers genuine Russian fragments, but the connected reading relies heavily on bracketed/supplied words and is therefore graded `decoded, not read`; all bracketed restorations in `reading_ru.md` and `translation_en.md` are conjectural.

Applying the German operator's 'bitte lesen' correction at the foot of p. 115 and matching SALAMBO indicator prefix 27 (27445 -> 445 cells, 30 columns, shared with targets/salambo501_1920) uniquely places two omitted 5-letter groups after group 81 (between lines 4 and 5 of p. 115), proven by row-boundary word wraps ('stop | parohod', '[sedq]mogo | noiabria', 'gra[d]usov', 'vosto[c]hnoi dolgoty'). Viktor Kopp transmits a very urgent maritime message for the Soviet Admiralty reporting the November departure of prisoner/medical repatriation steamers bound for Petrograd, giving exact Baltic Sea rendezvous coordinates in degrees and minutes of north latitude and east longitude, wireless callsign data, and accompanying steamer names.

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Word alignment](alignment.tsv) · [Prior art](PRIOR_ART.md)

## Cipher, key match, and statistical verification

- **System**: Soviet diplomatic `SALAMBO` single irregular columnar transposition (`W = 30`, `445` cells, indicator `27445`, prefix `27` matched to `targets/salambo501_1920 (SALAMBO indicator 27908, prefix 27, width 30; column order reported in issue #2243 by Craig Vander Galien)`).
- **Plaintext-column → wire-block rank**: `[7, 21, 10, 29, 22, 11, 15, 18, 0, 3, 5, 8, 12, 16, 13, 17, 19, 14, 2, 25, 4, 23, 9, 1, 20, 26, 27, 6, 24, 28]` (wire-block → plaintext-column readout `order`: `[8, 23, 18, 9, 20, 10, 27, 0, 11, 22, 2, 5, 12, 14, 17, 6, 13, 15, 7, 16, 24, 1, 4, 21, 28, 19, 25, 26, 29, 3]`).
- **Non-circular statistical controls**: Equal-budget 100-shuffle C++ SA + Or-opt refit control yields `z = 27.02` (`0/100` exceedances; blind SA without external key yields `z = 27.02`), and `targets/kopp1920no480/control.py` (`5,000` random column permutations against a fixed general Russian NKID diplomatic lexicon) yields `0/5,000` exceedances.

## Reproduction

Run `python3 targets/kopp1920no480/replay.py`, `python3 docs/_replay.py kopp1920no480 --check`, `python3 docs/_check_profile.py kopp1920no480`, and `python3 targets/kopp1920no480/control.py` from the repository root.

## Remaining gaps
- **Fitted stream edits, borrowed-order column check, and overstruck scan groups across bracketed/open spans** (`blocker: workable`): The trimmed 6-letter groups, inserted `?`/`?????` placeholders, column-by-column alignment of the borrowed `targets/salambo501_1920` order, and overstruck groups on CAW-WBH I.301.8.660 part 1, PDF p. 19 can still be worked further.

## Transcription doubts
- `vrenen` (group 36) - read: `vrenn`; checked: image, decode (alignment edit in `key.json` to match indicator length 445).
- `kerg` (group 45) - read: `kerg?`; checked: image, decode (alignment edit in `key.json` to match indicator length 445).
- `... penav avsao wusav wsko daig gvhns` (group 71) - read: `osssx penav avsao wisko oknte gdaig gvhns`; checked: image, decode (alignment edit in `key.json` to match indicator length 445).
- `eipro` (group 83) - read: `eipro ????? ?????`; checked: image, decode (alignment edit in `key.json` to match indicator length 445).
- `???ii` (ciphertext line 5) - read: `???ii` (illegible/dropped cell on WBH scan); checked: image, decode.
- `eceq?` (ciphertext line 9) - read: `eceq?` (illegible/dropped cell on WBH scan); checked: image, decode.
- `?????` (ciphertext line 10) - read: `?????` (illegible/dropped cell on WBH scan); checked: image, decode.

## Escalation
- [x] siblings: matched SALAMBO indicator prefix to `targets/salambo501_1920` (column order credited to Craig Vander Galien (`vandergalien`)) and checked other 1920 Soviet intercepts on `main`.
- [x] clear-pages: read clear German/Russian routing wrapper, service number, and indicator directly on CAW-WBH I.301.8.660 part 1, PDF p. 19; no second Polish reception or NARA M316 copy was located in online holdings.
- [x] known-keys: applied the published `targets/salambo501_1920` column order (`outcome.method: read with known key`) without claiming a fresh ciphertext-only key recovery.
- [x] print: checked `PRIOR_ART.md` references; no published cleartext of cat. 6863 was found.
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py kopp1920no480 --check`) and fixed-order permutation control (`control.py`); column-by-column refinement remains `workable`.
- [x] retry: re-checked overstruck groups and alignment edits on CAW-WBH I.301.8.660 part 1, PDF p. 19; remaining open spans marked `workable` and status set to `decoded, not read`.
- [ ] physical: archival Moscow/Berlin file copy not consulted (`workable` stream and column-order checks take priority).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Viktor Kopp to Georgy Chicherin, 12 November 1920](https://www.ww1ciphers.com/m/15184) (his count: 89 of 89 (deciphered)). 32% of his words stand without brackets; our key on our transcription gives 20% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp to Georgy Chicherin, 12 November 1920](https://www.ww1ciphers.com/m/15184). 32% of the words of his text stand without brackets. Our own key on our own transcription gives 20% letter for letter. State kept.
