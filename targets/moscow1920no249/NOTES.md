# Moscow to Viktor Kopp in Berlin, SALAMBO radiogram 249 of 22 October 1920 (Catalogue 11183)

Status: in progress (42 of 70 cipher words exact, strict count; 60.0%; edits open).

## Summary (provisional — supplied words are conjectural)

> **Note on status (`decoded, not read`):** Decoded using the column order from `targets/chicherin1920no7276` (credited to Andrew Beling (`ajbeling`); `outcome.method: read with known key`). The mechanical decode recovers genuine Russian fragments, but the connected reading relies heavily on bracketed/supplied words and is therefore graded `decoded, not read`; all bracketed restorations in `reading_ru.md` and `translation_en.md` are conjectural.

Matched via SALAMBO indicator prefix 49 (49393 -> 393 cells, 21 columns, shared with targets/chicherin1920no7276) and independently confirmed by a 100-shuffle equal-budget C++ SA refit control (blind z = +7.11, fixed-order z = +13.88, 0/100 exceedances). Moscow queries Viktor Kopp regarding a message for Deputy Foreign Trade Commissar Andrei Lezhava proposing to replace an aviation and artillery procurement dispatch with specialists, reports that Lezhava never received that radiogram and asks Kopp to repeat it and state when it was filed, and notes that items from other centers were not handed over directly but forwarded to Sovnarkhoz, requiring immediate notification if unreceived so the delay can be traced.

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Word alignment](alignment.tsv) · [Prior art](PRIOR_ART.md)

## Cipher, key match, and statistical verification

- **System**: Soviet diplomatic `SALAMBO` single irregular columnar transposition (`W = 21`, `393` cells, indicator `49393`, prefix `49` matched to `targets/chicherin1920no7276 (SALAMBO indicator 49266, prefix 49, width 21)`).
- **Plaintext-column → wire-block rank**: `[16, 4, 8, 17, 0, 6, 12, 1, 10, 9, 11, 18, 14, 2, 15, 7, 5, 19, 13, 3, 20]` (wire-block → plaintext-column readout `order`: `[4, 7, 13, 19, 1, 16, 5, 15, 2, 9, 8, 10, 6, 18, 12, 14, 0, 3, 11, 17, 20]`).
- **Non-circular statistical controls**: Equal-budget 100-shuffle C++ SA + Or-opt refit control yields `z = 13.88` (`0/100` exceedances; blind SA without external key yields `z = 7.11`), and `targets/moscow1920no249/control.py` (`5,000` random column permutations scored with a fixed, generic Russian character 3-gram table trained solely on standard Russian prose, Project Gutenberg #30774, zero reading-specific words) yields `real = -4.4848` vs. `null = -5.8215 ± 0.1131` (`max = -5.3551`), **`z = 11.82`**, **`0/5,000` exceedances**.

## Reproduction

Run `python3 targets/moscow1920no249/replay.py`, `python3 docs/_replay.py moscow1920no249 --check`, `python3 docs/_check_profile.py moscow1920no249`, and `python3 targets/moscow1920no249/control.py` from the repository root.

## Remaining gaps
- **Fitted stream edits, borrowed-order column check, and overstruck scan groups across bracketed/open spans** (`blocker: workable`): The trimmed 6-letter groups, inserted `?`/`?????` placeholders, column-by-column alignment of the borrowed `targets/chicherin1920no7276` order, and overstruck groups on CAW-WBH I.301.8.660 part 1, PDF p. 12 can still be worked further.

## Transcription doubts
- `page012.txt` is kept verbatim as the archival sheet shows: nothing precedes `rosvp`, and `d d` stands between `ykaro` and `kdibi`. The `+5`-row alignment emendation below is applied strictly inside `key.json`'s `alignment` edits rather than altering `page012.txt`:
- **Fitted emendation — index `0` (`[]` → `["?????"]`) and index `11` (`["d", "d"]` → `[]`)**: On `page012.txt`, the sheet begins directly with `rosvp` and has a broken `d d` between `ykaro` and `kdibi`. Both edits are **fitted emendations** (not visible on the primary scan) justified by an automated per-wire-block shift scan showing that opening wire blocks `0, 1, 2` (plain columns `4, 7, 13`, 57 cells) are uniformly shifted by `+5` rows (`+166.5` nats Russian 4-gram log-likelihood gain): inserting one dropped 5-letter opening group (`?????` at index 0) and dropping the spurious `d d` reception noise at index 11 preserves the indicator length `393` and raises strict exact lexical words from `20/61` (`32.8%`) to `42/70` (`60.0%`), restoring exact Russian words `Лежаве`, `вашем`, `посылку`, `отправке`, `когда`, `это`, `Лежава`, `мы`, `абзац`, `отправлены`, `ему`, `если`, `он`, `получили`, `немедленно`, `сообщить`, `этом`.
- `orived` (group 35) - read: `orved`; checked: image, decode (alignment edit in `key.json` to match indicator length 393).
- `otep` (group 38) - read: `ote?p`; checked: image, decode (alignment edit in `key.json` to match indicator length 393).
- `o ilrst` (group 42) - read: `ilrst`; checked: image, decode (alignment edit in `key.json` to match indicator length 393).
- `cchdle` (group 60) - read: `chdle`; checked: image, decode (alignment edit in `key.json` to match indicator length 393).
- `oeie` (group 74) - read: `oe?ie`; checked: image, decode (alignment edit in `key.json` to match indicator length 393).
- `nt nr` (group 80) - read: `ntn`; checked: image, decode (alignment edit in `key.json` to match indicator length 393).

## Escalation
- [x] siblings: matched SALAMBO indicator prefix to `targets/chicherin1920no7276` (column order credited to Andrew Beling (`ajbeling`)) and checked other 1920 Soviet intercepts on `main`.
- [x] clear-pages: read clear German/Russian routing wrapper, service number, and indicator directly on CAW-WBH I.301.8.660 part 1, PDF p. 12; no second Polish reception or NARA M316 copy was located in online holdings.
- [x] known-keys: applied the published `targets/chicherin1920no7276` column order (`outcome.method: read with known key`) without claiming a fresh ciphertext-only key recovery.
- [x] print: checked `PRIOR_ART.md` references; no published cleartext of cat. 11183 was found.
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py moscow1920no249 --check`) and fixed-order permutation control (`control.py`); column-by-column refinement remains `workable`.
- [x] retry: re-checked overstruck groups and alignment edits on CAW-WBH I.301.8.660 part 1, PDF p. 12; remaining open spans marked `workable` and status set to `decoded, not read`.
- [ ] physical: archival Moscow/Berlin file copy not consulted (`workable` stream and column-order checks take priority).

## 2026-12-24 Gap-Alignment Upgrade
- Automated per-wire-block shift scan revealed that opening wire blocks `0, 1, 2` (plain columns `4, 7, 13`, 57 cells) were uniformly shifted by `+5` rows (`+166.5` nats Russian 4-gram log-likelihood gain): a 5-letter group was dropped at the very start of transmission (`index 0 -> ?????`) while the broken `d d` at index 11 on `page012.txt` was spurious reception noise rather than a padded `dd???` group.
- Correcting this single 5-cell shift raised strict exact lexical words from `20 / 61` (`32.8%`) to `42 / 70` (`60.0%`), newly recovering exact Russian words including `Лежаве`, `вашем`, `посылку`, `отправке`, `когда`, `это`, `Лежава`, `мы`, `абзац`, `отправлены`, `ему`, `если`, `он`, `получили`, `немедленно`, `сообщить`, `этом` as well as previously garbled names `[Эйдук]`, `[Центроэвак]`, and `[Наркоминделу]`.
