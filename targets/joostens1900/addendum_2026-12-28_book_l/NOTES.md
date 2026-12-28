# joostens1900/addendum_2026-12-28_book_l: Belgian Legation Book L telegram of 30 May 1900 (Catalogue #12351)

Status: read in part (190/293 four-digit units decoded = 64.8%; 43 of 86 observed Book L tables mapped = 218/293 units in mapped tables, 74.4%; 19 interspersed clear words; 103 units honestly left open as `[...]`).

## Archival identity and placement

- **Catalogue ID**: `#12351` (`PAAA RZ 201/18497, images 533–537`, 30 May 1900, No. 229, Peking to Hankow).
- **Correspondents**: Maurice Joostens (Belgian Minister in Peking) to Jean Jadot (Chief Engineer, Peking–Hankow Railway, Hankow).
- **Parent directory**: Filed under `targets/joostens1900/addendum_2026-12-28_book_l/` because Book L shares the same sender, archival volume (`PAAA RZ 201/18497`), and underlying codebook (F.-J. Sittler, *Dictionnaire abréviatif chiffré*, 4th ed., 1879) as `targets/joostens1900/`. All original files in `targets/joostens1900/` remain byte-for-byte untouched.

## Prior work and newly recovered Book L tables

George Lasry (*The WWI Cipher Repository*, December 2026) established that Book L uses Sittler's 1879 dictionary with renumbered table numbers (`AA`) and unchanged line numbers (`BB`), and recovered 33 table mappings covering 167 of 293 four-digit units (57.0%).

Cross-matching the remaining 53 unknown Book L tables against 1,265 verified Sittler 1879 entries already recorded in `dbourdeau/cyphersolver` (`belgium1900_sittler_reading`, `belgium1900_book_j_nine`, `joostens1900`, `knobel1900`, and `figaro1893rmay`) recovers **10 additional Book L table mappings** (+23 units, raising decoded coverage from 57.0% to 64.8%). Five tables (`14`, `34`, `54`, `78`, `97`; 13 occurrences) are marked `verified` (four supported by 2–3 distinct lines), while the five single-line tables (`08`, `11`, `38`, `52`, `69`; 10 occurrences) are marked `probable` until a second line in each table is attested:

| Book L table | Sittler 1879 table | Status | Matched units in #12351 | Open lines (not in partial TSVs) |
| --- | --- | --- | --- | --- |
| `08` | `25` | `probable` | `0813` (*Départ*, x2) | `0849` (x2) |
| `11` | `21` | `probable` | `1130` (*Couper*) | `1151` |
| `14` | `63` | `verified` | `1472` (*organiser*), `1496` (*où*) | — |
| `34` | `90` | `verified` | `3423` (*successif*), `3484` (*sur*), `3492` (*sûreté*) | — |
| `38` | `13` | `probable` | `3874` (*Ce, cet, cette*) | `3873` |
| `52` | `41` | `probable` | `5250` (*gare*, x2) | — |
| `54` | `64` | `verified` | `5412` (*ouverture*), `5468` (*Par*, x2) | `5407`, `5421` (x2) |
| `69` | `52` | `probable` | `6983` (*les*, x4) | `6996` (x2) |
| `78` | `94` | `verified` | `7861` (*traverse*), `7879` (*très*) | — |
| `97` | `50` | `verified` | `9783` (*je*, x3) | — |

## Gaps and honest control disclosure

- **103 open units**: 19 units fall on blank Sittler lines in known tables (notably `0543` x4 at end of P, contextually *Pékin*, and `8072` x4 at end of T, contextually *Tientsin*, left open in mechanical output), 9 units fall in the 10 newly mapped tables on lines not yet transcribed in repository TSVs, and 75 units belong to 43 remaining unmapped Book L tables. None are guessed.
- **Control (`control.py`)**: Uses 5,000 random permutations of the 128 distinct decoded codegroup-to-word assignments (preserving exact unigram frequencies and clear words), scored strictly across adjacent unit boundaries on 1,901 closed-class French grammatical bigrams (generated systematically from pronouns, auxiliaries/modals, clitics, prepositions, determiners, conjunctions, and negation adverbs — zero proper nouns, zero content words, and zero pairs extracted from this telegram): real score **15** vs null **4.358 ± 2.032** (max 13), **`z = 5.24`**, **`0/5,000`** exceedances. Because the 10 new tables were fitted to this telegram, this remains a fitted-table permutation control rather than a blind held-out test.
