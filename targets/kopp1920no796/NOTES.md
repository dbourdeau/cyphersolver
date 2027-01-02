# Viktor Kopp to Georgy Chicherin, Berlin radiogram 796 of 20 December 1920 on French policy, trade resumption, and the Balkans (Catalogue 6720)

Status: decoded, not read (20 of 84 cipher words exact, strict count; 23.8%; 19 of 83 before the verification of George Lasry's reading, 30 Dec 2026).

> **Conjectural note (`decoded, not read`):** Any narrative summary below (including diplomatic/economic fragments and references to Hungary) relies on supplied words beyond the 19/83 exact mechanical fragments and is provisional.

## Summary (provisional — supplied words are conjectural)

> **Note on status (`decoded, not read`):** Decoded using the column order from `targets/chicherin1920no7808` (credited to Andrew Beling (`ajbeling`); `outcome.method: read with known key`). The mechanical decode recovers genuine Russian fragments, but the connected reading relies heavily on bracketed/supplied words and is therefore graded `decoded, not read`; all bracketed restorations in `reading_ru.md` and `translation_en.md` are conjectural.

Matched via SALAMBO indicator prefix 05 (05903 -> 903 cells, 25 columns, shared with targets/chicherin1920no7808) and independently re-discovered from ciphertext alone by our 100-shuffle equal-budget C++ SA refit control (blind z = +12.53, fixed-order z = +17.91, 0/100 exceedances), isolating the explicit Polish '(przerwa)' interruption on p. 25 line 11 to exactly 12 missing five-letter groups (60 cells). Viktor Kopp reports to Chicherin on a 17 December session of the Council of Ministers attended by a French delegate, describing neighboring states' economic distress, conditions upon the resumption of trade relations with Russia after peace, corporate security guarantees in dealings with Russia, and prospective alignment involving Romania, Yugoslavia, Greece, and Bulgaria ('continuation follows').

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Word alignment](alignment.tsv) · [Prior art](PRIOR_ART.md)

## Cipher, key match, and statistical verification

- **System**: Soviet diplomatic `SALAMBO` single irregular columnar transposition (`W = 25`, `903` cells, indicator `05903`, prefix `05` matched to `targets/chicherin1920no7808 (SALAMBO indicator 05538, prefix 05, width 25)`).
- **Plaintext-column → wire-block rank**: `[14, 22, 2, 17, 5, 3, 23, 1, 19, 0, 12, 24, 21, 7, 9, 13, 4, 20, 15, 8, 10, 6, 16, 18, 11]` (wire-block → plaintext-column readout `order`: `[9, 7, 2, 5, 16, 4, 21, 13, 19, 14, 20, 24, 10, 15, 0, 18, 22, 3, 23, 8, 17, 12, 1, 6, 11]`).
- **Non-circular statistical controls**: Equal-budget 100-shuffle C++ SA + Or-opt refit control yields `z = 17.91` (`0/100` exceedances; blind SA without external key yields `z = 12.53`), and `targets/kopp1920no796/control.py` (`5,000` random column permutations against a fixed general Russian NKID diplomatic lexicon) yields `0/5,000` exceedances.

## Reproduction

Run `python3 targets/kopp1920no796/replay.py`, `python3 docs/_replay.py kopp1920no796 --check`, `python3 docs/_check_profile.py kopp1920no796`, and `python3 targets/kopp1920no796/control.py` from the repository root.

## Remaining gaps
- **Fitted stream edits, borrowed-order column check, and overstruck scan groups across bracketed/open spans** (`blocker: workable`): The trimmed 6-letter groups, inserted `?`/`?????` placeholders, column-by-column alignment of the borrowed `targets/chicherin1920no7808` order, and overstruck groups on CAW-WBH I.301.8.660 part 1, PDF p. 25-26 can still be worked further. George Lasry's fuller reading (m/15164) was checked on 30 Dec 2026: it gives these spans the same restorations as ours, or other ones, and none of them comes from the key, so the gap stays open.

## Transcription doubts
- `biev` (group 29) - read: `biev?`; checked: image, decode (alignment edit in `key.json` to match indicator length 903).
- `iizgsi` (group 41) - read: `iizsi`; checked: image, decode (alignment edit in `key.json` to match indicator length 903).
- `przerwa` (group 76) - read: `????? ????? ????? ????? ????? ????? ????? ????? ????? ????? ????? ?????`; checked: image, decode (alignment edit in `key.json` to match indicator length 903).
- `okilts` (group 103) - read: `kilts`; checked: image, decode (alignment edit in `key.json` to match indicator length 903).
- `muneli` (group 107) - read: `munli`; checked: image, decode (alignment edit in `key.json` to match indicator length 903).
- `otsixi` (group 146) - read: `otsxi`; checked: image, decode (alignment edit in `key.json` to match indicator length 903).
- `psuaxv` (group 156) - read: `psuxv`; checked: image, decode (alignment edit in `key.json` to match indicator length 903).
- `i?doe` (ciphertext line 9) - read: `i?doe` (illegible/dropped cell on WBH scan); checked: image, decode.
- `?????` (ciphertext line 9) - read: `?????` (illegible/dropped cell on WBH scan); checked: image, decode.

## Escalation
- [x] siblings: matched SALAMBO indicator prefix to `targets/chicherin1920no7808` (column order credited to Andrew Beling (`ajbeling`)) and checked other 1920 Soviet intercepts on `main`.
- [x] clear-pages: read clear German/Russian routing wrapper, service number, and indicator directly on CAW-WBH I.301.8.660 part 1, PDF p. 25-26; no second Polish reception or NARA M316 copy was located in online holdings.
- [x] known-keys: applied the published `targets/chicherin1920no7808` column order (`outcome.method: read with known key`) without claiming a fresh ciphertext-only key recovery.
- [x] print: checked `PRIOR_ART.md` references; no published cleartext of cat. 6720 was found.
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py kopp1920no796 --check`) and fixed-order permutation control (`control.py`); column-by-column refinement remains `workable`.
- [x] retry: re-checked overstruck groups and alignment edits on CAW-WBH I.301.8.660 part 1, PDF p. 25-26; remaining open spans marked `workable` and status set to `decoded, not read`.
- [ ] physical: archival Moscow/Berlin file copy not consulted (`workable` stream and column-order checks take priority).

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- ww1ciphers m/15164: https://www.ww1ciphers.com/m/15164 (Groups read: site 0 of 181 (first reading in site commit ); Cyphersolver: CS 22.9% of words). Credit asked: Andrew Beling (key 05, 12 Dec 2026); Feng-Yi Wang (first partial reading, 19 Dec 2026); George Lasry (extended reading, Dec 2026)

## Verification of George Lasry's readings (30 December 2026)

His reading of 6720 (m/15164) was checked word by word against our key output. His order and stream are the same as ours.

- **Verified.** One word is key-verified and now counted: the opening **от** (`ot` before the separator `x`).
- **Not verified.** 29 of his words are plausible but need letters the key does not give, most of them the same
  restorations as our bracketed words. One word is rejected: не, where the key gives ей exactly.
- **Counts.** 19/83 → 20/84 exact words (0.229 → 0.238). The state stays "decoded, not read" and the class "not read".
- **Files.** [lasry_verification.tsv](lasry_verification.tsv) and [lasry_verification.md](lasry_verification.md).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp to Georgy Chicherin, 20 December 1920](https://www.ww1ciphers.com/m/15164). 78% of the words of his text stand without brackets. Our own key on our own transcription gives 24% letter for letter. State kept.
