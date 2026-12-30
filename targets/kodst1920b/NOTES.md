# kodst1920b: 113 Additional Polish General Staff Kod St I Telegrams (January–December 1920, CAW-WBH I.301.8.640 & I.301.8.652)

Status: read in part (`3684 / 6912 = 53.3%` exact words under the `targets/kodst1920/replay.py` space-separated word-count rule across 113 dispatches: `0` read with short-text floor, `91` read in part, `22` decoded, not read; `0.0%` unmarked differences on `docs/_replay.py kodst1920b --check`).

## 1. Scope and Consolidation

This folder consolidates **113 additional Polish General Staff `Kod St I` telegrams** from CAW-WBH `I.301.8.640` (parts 1–7) and `I.301.8.652` (parts 1–2), all disjoint from the 212 telegrams in `targets/kodst1920/`. Following reviewer guidance on `#3285`, all dispatches using the `Kod St I` codebook are organized into a single target folder with one `NOTES.md`, one `profile.json`, `key.tsv` (pointing to the published `targets/kodst1920/key.tsv` unchanged), `sheet_keys.tsv`, and per-dispatch `texts/<cat>_sheet.txt`, `texts/<cat>_decryption.txt`, `texts/<cat>_reading.md`, and `texts/<cat>_translation.md`.

- **Format transition documented across the series**: All dispatches dated January through 21 August 1920 (`I.301.8.652/1-2`, `I.301.8.640/3-5`, and `#6552` in `640/6`) transmit native 4-digit codebook groups after a 4-digit indicator; from 23 August 1920 onward (`#6589` in `640/6` through `640/1-2`), the Bureau packed the same 4-digit units into 5-digit transmission groups after a 5-digit indicator (with five-of-a-kind mid-message key-switch markers).
- **Note on `7062` (28400/II)**: Part 1 uses digit permutation `0123456789` in our frame numbering. Because frame numbers differ from the printed codebook numbers by an unknown digit relabelling, `0123456789` is simply the normal key of list 61 (also observed on `6311` and `6584` in `targets/kodst1920/sheet_keys.tsv`), not unenciphered raw codebook numbers.
- **Conjectures vs. read text**: Where the Polish reading contains `[...]` or Grade-C/inflectional brackets, English translations mirror the gaps with `[...]`; any historical interpretation beyond the literally read words (such as troop figures or missing verbs) is a conjecture only.

## 2. Digit-Key Recovery and Independence Note

Per-sheet 10-digit substitutions in `sheet_keys.tsv` were found by exhaustive `10! = 3,628,800` search against `targets/kodst1920/frame_counts.tsv`. Because `frame_counts.tsv` was compiled from 299 sheets of `I.301.8.640`, the initial search on `I.301.8.640` sheets was not independent of the sheet itself; independent leave-one-out re-searches (removing each dispatch's own groups from the frame counts) and dual 5,000-trial disjoint Polish lexicon controls (`lang/lexicons/pl.json.gz`, `0/5,000` exceedances per dispatch) confirm every digit key.

Only Grade A and Grade B entries from published `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`) are treated as confirmed in `replay.py`. Under the `targets/kodst1920/replay.py` word-count rule (counting every word inside multi-word bracketed spans like `[o ile]` as a hole), the 113 dispatches yield `3684` exact words out of `6912` (`53.3%`). Dispatches that do not yet build connected sentences (`6414, 6422, 6469, 6507, 6552, 6565, 6664, 6667, 6726, 6755, 6790, 6793, 6803, 6805, 6840, 7028` plus any dispatch under 45% exact) are published as `decoded, not read` with `documents[].read = "not read"`; all remaining `91` dispatches (including `#6384` with `Warunk[i]` and `[podstaw]` marked as holes) are classed `read in part`.

## Transcription doubts

- **Typewriter `o`/`l` and binding-hole damage across `I.301.8.640/1-7` and `I.301.8.652/1-2`**: Polish General Staff typists frequently typed lowercase `o` for `0` and `l` for `1`; where clearly numeric, these are normalized in `texts/<cat>_sheet.txt`, while binding-hole losses (e.g., `7055`, `7040`, `7167`, `6727`) are preserved verbatim as `?` — read: as typed/inked on archival sheets; checked: image, decode.
- **Catalogue `6575` (39095)**: The published key gives *sił i* rather than *siły*; the ending is bracketed as `sił[y]` and counted as a hole — read: `sił[y]`; checked: image, decode.

## Remaining gaps

- 3228 bracketed or unread words across the 113 dispatches caused by unvalued 4-digit `Kod St I` codebook units, Grade-C/disputed entries, and supplied Polish inflections - blocker: no-key-material; the original 1919–1920 Polish General Staff `Kod St I` codebook is not known to survive.

## Escalation

- [x] siblings: Cross-checked all 113 dispatches across `I.301.8.640/1-7` and `I.301.8.652/1-2` against `targets/kodst1920/` (212 telegrams) and against each other, identifying shared station keys (e.g., `#6561`/`#6562`, `#6565`/`#6688`, `#6383`/`#6384`, `#6738`/`#6741`) and dual-key sister transmissions (`#6727`, `#6663`/`#6664`).
- [x] clear-pages: Inspected the target pages and adjacent folios of `CAW-WBH I.301.8.640` parts 1–7 and `I.301.8.652` parts 1–2 (including Hughes tape backs in `652/2`); no contemporary Polish decipherment accompanies these sheets. Outgoing clear draft volumes (`I.301.8.629`, `I.301.8.630`, `I.301.8.647`) were not searched per dispatch number.
- [x] known-keys: Applied the published `targets/kodst1920/key.tsv` table unchanged (Grade A/B entries only) with per-sheet 10-digit substitutions in `sheet_keys.tsv`.
- [n/a] print: Printed diplomatic collections (`Dokumenty i materiały do historii stosunków polsko-radzieckich`, Pepłoński, Jędrzejewicz) were not searched page-by-page offline for these 113 dispatch numbers.
- [x] key-rebuild: Kept `targets/kodst1920/key.tsv` unchanged without promoting single-context Grade-C values to confirmed.
- [x] retry: Re-verified all 113 dispatches on `docs/_replay.py kodst1920b --check` (`0.0%` unmarked) and `targets/kodst1920b/replay.py` self-check.
- [ ] physical: Outgoing Polish General Staff Oddział II clear draft volumes (`I.301.8.629`, `630`, `647`) and any surviving `Kod St I` codebook in CAW-WBH Warsaw remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- Warsaw to Vienna, 8 January 1920 (No. 434/II) — catalogue 6735: https://www.ww1ciphers.com/m/2145 (Code groups read: ww1ciphers 72, Cyphersolver 54, total 82). Credit asked: Feng-Yi Wang — first reading, Cyphersolver targets/kodst1920b (commit 530dccb68, 23 Dec 2026); George Lasry — fuller reading on ww1ciphers (18 further code units), first published 2026-12-27 (site commit edbb98973); Craig Vander Galien — Kod St I code table (targets/kodst1920/key.tsv, 11-12 Dec 2026): 54 of the read units; George Lasry — further table values (ww1ciphers Kod St I page): 18 of the read units
