# research/joostens1900_book_l: Ten proposed Book L table mappings for telegram #12351 (30 May 1900)

Status: proposed (pending lookup of six missing lines in the printed 1879 Sittler dictionary)

## Scope and sources

- **Document**: Catalogue `#12351`, `PAAA RZ 201/18497, images 533–537` (30 May 1900, No. 229, Peking to Hankow), from Maurice Joostens (Belgian Minister in Peking) to Jean Jadot (Chief Engineer, Peking–Hankow Railway, Hankow).
- **Codebook**: F.-J. Sittler, *Dictionnaire abréviatif chiffré* (4th ed., Paris: Lefebvre, 1879; Google Books `lFZ9RQuvWCMC`), used in Book L with renumbered table numbers (`AA`) and unchanged line numbers (`BB`).
- **Prior work and attribution**: George Lasry (*The WWI Cipher Repository*, `https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`) published the transcription of `#12351` (free to copy under his site terms), identified Book L as renumbered Sittler 1879, and reconstructed 33 table mappings. **Zero** of his 33 tables, values, or partial decryptions are copied into this folder; readers should consult his page directly for them. Where surrounding sentence context from his reconstruction guided a table choice below, his page is named explicitly.
- **Repository Sittler inventory used**: 1,288 Sittler 1879 entries already recorded in five upstream TSVs in this repository:
  - `research/belgium1900_sittler_reading/book_places.tsv`
  - `research/belgium1900_book_j_nine/book_places.tsv`
  - `targets/joostens1900/key.tsv`
  - `targets/knobel1900/book_places.tsv`
  - `targets/figaro1893rmay/key.tsv`
- **Checked in the PR review, 29 December 2026 (#4589)**: the 15 entries stand in the five files, and the best rivals below were found again. Our count of tied tables is a little higher in some rows (69, 78, 97), because it includes a few more entries. The choice of a table rests on the sense of the sentence, partly in George Lasry's reconstruction, so these are proposals and no independent proof.
- **Review note**: Original archival scans (`PAAA RZ 201/18497, images 533–537`) were not viewed directly, and no human has checked these proposals.

## Why hit counts alone are not proof

Cross-matching the 10 proposed Book L tables against the 1,288-entry partial repository inventory yields **15 distinct line hits** (23 of 293 four-digit occurrences in `#12351`, or 7.8%), with 6 observed lines (9 occurrences) unattested in our partial inventory.

That hit count is **not** statistical proof on its own. Because each mapping was chosen from 100 Sittler tables specifically for producing plausible hits, comparing the 10 chosen tables against random unassigned tables is invalid. When instead random line numbers are drawn and the best-matching table out of all 100 Sittler tables is selected each time, random line numbers average **18.9 hits** and reach **15 or more hits in all 2,000 runs**. Our 15 hits across 10 chosen tables therefore carry no statistical weight by themselves; all 10 mappings are marked **`proposed`** until the six missing lines are checked in the printed 1879 book.

## Ten proposed Book L tables and their rivals

All 10 mappings in [`book_l_tables.tsv`](book_l_tables.tsv) and [`book_l_values.tsv`](book_l_values.tsv) are marked `proposed`. Rival counts below are taken across all 100 Sittler tables (`00`–`99`) in the 1,288-entry repository inventory:

| Book L | Proposed Sittler | Status | Attested hits in `#12351` | Tied or higher-hit rival Sittler tables (`00`–`99`) | Missing lines to check |
| --- | --- | --- | --- | --- | --- |
| `08` | `25` | `proposed` | `0813` (*Départ*, x2) — 1/2 lines | **4 with more hits (2/2)**: `23, 42, 45, 46` (plus 13 tied at 1/2) | `0849` (x2) |
| `11` | `21` | `proposed` | `1130` (*Couper*, x1) — 1/2 lines | **1 with more hits (2/2)**: `92` (plus 23 tied at 1/2) | `1151` (x1) |
| `14` | `63` | `proposed` | `1472` (*organiser*, x1), `1496` (*ou*, x1) — 2/2 lines | **2 tied (2/2)**: `63, 64` | — |
| `34` | `90` | `proposed` | `3423` (*successif*, x1), `3484` (*sur*, x1), `3492` (*surete*, x1) — 3/3 lines | **3 tied (3/3)**: `34, 90, 94` | — |
| `38` | `13` | `proposed` | `3874` (*Ce, cet, cette.*, x1) — 1/2 lines | **2 with more hits (2/2)**: `07, 29` (plus 26 tied at 1/2) | `3873` (x1) |
| `52` | `41` | `proposed` | `5250` (*gare*, x2) — 1/1 line | **13 tied (1/1)**: `23, 27, 33, 34, 41, 42, 44, 45, 46, 61, 76, 97, 98` | — |
| `54` | `64` | `proposed` | `5412` (*ouverture*, x1), `5468` (*Par*, x2) — 2/4 lines | **12 tied (2/4)**: `08, 16, 29, 34, 54, 62, 64, 65, 69, 90, 94, 99` | `5407` (x1), `5421` (x2) |
| `69` | `52` | `proposed` | `6983` (*les*, x4) — 1/2 lines | **17 tied (1/2)**: `01, 02, 04, 22, 24, 32, 38, 44, 50, 51, 52, 53, 54, 59, 63, 64, 65` | `6996` (x2) |
| `78` | `94` | `proposed` | `7861` (*traverse*, x1), `7879` (*tres*, x1) — 2/2 lines | **3 tied (2/2)**: `01, 08, 94` | — |
| `97` | `50` | `proposed` | `9783` (*je*, x3) — 1/1 line | **9 tied (1/1)**: `01, 24, 44, 50, 51, 52, 53, 54, 59` | — |

## How each proposed table was chosen

Every selection below was made from the surrounding French sentence context rather than hit count alone. Clear proper nouns and words (`boxeu`, `Chochau`, `Liouliho`, `Liang Siang Sien`, `boxeus`, `Boxeu`, `Parrot`, `Chamot`, `Dupontès`, `Wilden`, `Rotrou`, `Lippman`, `Saunier`, `Jacobs`, `Roger`, `Cokeril`) appear unencrypted in `#12351` itself; whenever surrounding decoded context words come from George Lasry's reconstruction (`https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`), that source is noted explicitly.

- **`08 -> 25`** (`0813` = *Départ*, x2; missing `0849`, x2): Chosen because both occurrences of `0813` sit in the evacuation passage around the clear railway staff names (`Parrot`, `Dupontès`, `Wilden`, `Rotrou`) and surrounding departure/escort context on George Lasry's page (`https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`). The four rivals with 2/2 inventory hits (`23`: *debarquer* / *fin decembre*; `42`: *gironde* / *graduer*; `45`: *hy* / *ignorez vous*; `46`: *immediat* / *implicite*) give poor fits for a 30 May 1900 evacuation dispatch, though `0849` in Sittler `25` must still be checked against the printed book.
- **`11 -> 21`** (`1130` = *Couper*, x1; missing `1151`, x1): Chosen because `1130` stands immediately before the clear words `boxeu Chochau` in a railway telegram about Boxers severing the Peking–Hankow line at Chochau (supported by the surrounding opening-sentence context on George Lasry's page, `https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`). The sole rival with 2/2 inventory hits (`92`: *temperature* / *tendance a la hausse*) belongs to weather/market vocabulary and does not fit before `boxeu Chochau`.
- **`14 -> 63`** (`1472` = *organiser*, x1; `1496` = *ou*, x1): Chosen over tied rival `64` (*Paraître.*, *parfait*) because `1472` sits in the staff-evacuation clause between `Parrot` and `0813` (*Départ*) where an infinitive verb (*organiser*) fits the surrounding clause on George Lasry's page (`https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`), while `1496` fills a conjunction slot (*ou*), and Sittler `64` is already proposed for Book L `54`.
- **`34 -> 90`** (`3423` = *successif*, x1; `3484` = *sur*, x1; `3492` = *surete*, x1): Chosen over tied rivals `34` (*essayez*, *Etre (subjonctif)*, *est ce bien*) and `94` (*traitre*, *triage*, *tribune*) because *sur* (preposition before the clause mentioning clear name `Roger`), *surete* (safety/security in a Boxer crisis dispatch), and *successif* fit the surrounding clauses on George Lasry's page (`https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`), whereas neither rival fits those grammatical slots (and `94` is proposed for Book L `78`).
- **`38 -> 13`** (`3874` = *Ce, cet, cette.*, x1; missing `3873`, x1): Chosen as a demonstrative pronoun/determiner from the surrounding sentence structure on George Lasry's page (`https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`) just ahead of `5468 Chamot 1033 Parrot`, rather than the two 2/2 rivals (`07`: *auguste* / *aujourd'hui*; `29`: *douze* / *douzaine*). Because `38` has only one attested line here, checking `3873` in the printed book is essential.
- **`52 -> 41`** (`5250` = *gare*, x2): Chosen from 13 tied 1/1 tables because `5250` repeats in the pair `5250 9373 5250` immediately after the clear railway place names `Liouliho` and `Liang Siang Sien` and the damage context on George Lasry's page (`https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`), where railway *gare* ("station") fits the Peking–Hankow line report.
- **`54 -> 64`** (`5412` = *ouverture*, x1; `5468` = *Par*, x2; missing `5407`, x1, and `5421`, x2): Chosen from 12 tied 2/4 tables primarily because `5468` stands directly before the clear personal name `Chamot` (`5468 Chamot`, i.e., *Par Chamot*, "by Chamot") and again in a parallel prepositional slot, while `5412` (*ouverture*) fits the clause between `Dupontès Wilden Rotrou` and `Lippman Saunier` in the surrounding context on George Lasry's page (`https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`). None of the 11 tied rivals (`08, 16, 29, 34, 54, 62, 65, 69, 90, 94, 99`) places an agentive preposition before `Chamot`.
- **`69 -> 52`** (`6983` = *les*, x4; missing `6996`, x2): Chosen from 17 tied 1/2 tables because `6983` recurs four times in plural-article/object-pronoun positions (after `Liang Siang Sien`, after `Boxeu`, before `1472`, and ahead of `0813`) matching the surrounding French syntax on George Lasry's page (`https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`).
- **`78 -> 94`** (`7861` = *traverse*, x1; `7879` = *tres*, x1): Chosen over tied rivals `01` (*etre accepte*, *accommodable*) and `08` (*avoir nous*, *Ils ont*) because `7861` (*traverse*, railway sleeper/cross-tie) sits between `Liang Siang Sien` and `5250` (*gare*), while `7879` (*tres*, "very") fills an adverbial intensifier slot in the surrounding context on George Lasry's page (`https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`).
- **`97 -> 50`** (`9783` = *je*, x3): Chosen from 9 tied 1/1 tables because `9783` recurs three times in first-person subject slots (including immediately after `Lippman Saunier ... Jacobs`) matching the surrounding verbal forms on George Lasry's page (`https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`).

## Decisive test: six missing lines in the printed 1879 Sittler book

Because hit counts against the partial repository inventory cannot confirm these mappings, the decisive out-of-sample test is to look up the **six missing lines** (`0849`, `1151`, `3873`, `5407`, `5421`, `6996`) in the printed 4th edition of Sittler (1879, `Google Books lFZ9RQuvWCMC`) for **both** the proposed Sittler table and its tied or higher-hit rivals, and check which printed entry fits the surrounding French sentence in `#12351`:

| Missing unit | Occurrences in `#12351` | Book L table | Proposed Sittler table to check | Rival Sittler tables to check in parallel |
| --- | --- | --- | --- | --- |
| `0849` | 2 | `08` | `25` (line `49`) | `23, 42, 45, 46` (higher-hit rivals) and tied 1/2 tables |
| `1151` | 1 | `11` | `21` (line `51`) | `92` (higher-hit rival) and tied 1/2 tables |
| `3873` | 1 | `38` | `13` (line `73`) | `07, 29` (higher-hit rivals) and tied 1/2 tables |
| `5407` | 1 | `54` | `64` (line `07`) | `08, 16, 29, 34, 54, 62, 65, 69, 90, 94, 99` (11 tied 2/4 rivals) |
| `5421` | 2 | `54` | `64` (line `21`) | `08, 16, 29, 34, 54, 62, 65, 69, 90, 94, 99` (11 tied 2/4 rivals) |
| `6996` | 2 | `69` | `52` (line `96`) | `01, 02, 04, 22, 24, 32, 38, 44, 50, 51, 53, 54, 59, 63, 64, 65` (16 tied 1/2 rivals) |

## Files in this directory

- [`README.md`](README.md) — Scope, honest statistical note, selection rationale for all 10 proposed tables, rival lists, and the 6-line printed-book test.
- [`book_l_tables.tsv`](book_l_tables.tsv) — Ten proposed Book L -> Sittler 1879 table mappings (all marked `proposed`).
- [`book_l_values.tsv`](book_l_values.tsv) — Fifteen attested unit values from the five upstream repository TSVs (all marked `proposed`).
