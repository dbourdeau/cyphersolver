# SWET Addendum · NARA RG 59 M316 Roll 41 Frame 0873 (`#12674`)

Status: decoded, not read

**Decoded, not read (49/107 literal words, 45.8%, below the 60% floor for `read in part` — matching No. 241 on the same sheet in `targets/swet1921/profile.json`) under the existing parent SWET Russian table (`../key.tsv`) and Order `034` (`../pool.tsv`).**

## Source and Relationship to Parent `swet1921`
- **Archive**: NARA RG 59, Central Decimal File 861.00, Microfilm M316, Roll 41, Frame 0873 (`M316-041-0873.jpg`).
- **Catalogue**: `#12674` (`https://www.ww1ciphers.com/message/nara-rg59-m316-r41-0873-1-unidentified`).
- **Scan**: `https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-041/M316-041-0873.jpg`.
- **Header**: `APRIL 19th 1921 7 30 P.M. FROM BERLIN TO MOSCOW. TSCHITSCHERIN MOSKAU. FUNKSPRUCH NUMMER 23? VOM 16 APRIL 1921. S W E T ... KOPP.`
- **Context**: This is the first of two SWET dispatches on sheet `M316-041-0873` (the second is Dispatch `241`, Order `067`, already in `targets/swet1921/wires.json`). The text ends with `продслед.` (*continued*) and precedes Dispatch `240?`, whose damaged opening seems to say "continuation of number 239 from Michalski"; so this dispatch is probably No. 239 (the last figure on the sheet is blotted) (16 April 1921, already in `swet1921`, "a damaged continuation about trade and French diplomacy").
- **Prior Art**: George Lasry's page on ww1ciphers.com (link above) has a proposed partial reading of 27 December 2026, with the decoded Russian text, a reconstruction and an English version. It came first (corrected in the review of PR #4591, which found the text on the page on 28 December 2026). The decoded text there is the same as here except in the three places that group 5 restores. This addendum applies Craig Vander Galien's frozen `../key.tsv` (SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) and `../pool.tsv` Order `034` without duplicating or modifying any parent files.

## Cipher Structure and Scan Verification
- **Opener**: `42886` (even opening digit `4` -> Russian table).
- **Body**: 196 five-digit groups (after excluding opener `42886` and seven service counters `00025` through `00175`).
- **Indicators**:
  - Early indicator (3rd digit of first 10 body groups): `9261081566` -> Order `034`, length `906` (vs. actual `956`, off by 50 due to one digit error).
  - Late indicator (penultimate two body groups `71566 80484`): Order `034`, payload length `956` digits (`fill = 4`, yielding 478 dinomes).
- **Primary Scan Correction**: On `ww1ciphers.com`, body group 5 is transcribed as `4.4..`. Direct inspection of the high-resolution NARA scan `M316-041-0873.jpg` clearly reads `42459`, which restores three exact dinomes in context: `92` (`ч` in `что`), `53` (`ма` in `малои`), and `79` (`пи` in `Пи[лсудский]`). All remaining telegraph/carbon-copy digit errors are preserved verbatim in `transcription_12674.txt` and bracketed `[...]` in `reading_12674.txt`.

## Verification Summary
- **Literal word count**: **49/107** estimated Russian words (45.79%), with **58** bracketed/emended holes and **0** unmarked differences under `docs/_replay.py --check`.
- **Control test**: `control.py` compares Order `034` against 5,000 random width-27 column permutations using the existing parent `../key.tsv` table and a fixed Russian character-bigram model (`z = 6.09`, `0/5,000` exceedances; known-table permutation control, not a blind key recovery).
