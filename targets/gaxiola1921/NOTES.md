# gaxiola1921: Vargas and Gaxiola telegrams in the CENTAURO transposition, March–April 1921

Status: read in part (222 of 251 cipher words, 88.4%; every gap needs another copy of the telegram)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Count set in review, 29 Dec 2026: no clear text of the time is known for these three messages, so a word with a letter mended by us is a hole (README Conventions). Vargas is *read* (38 of 40); no. 382 (166 of 190) and no. 1 (18 of 21, three holes) are *read in part*. The figures 40, 184, 21 and 245 below count the words understood once the slips are mended.

Three bare five-letter cipher telegrams from the Álvaro Obregón papers in the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT), digitized by the University of New Mexico Libraries (`econtent.unm.edu`), all enciphered in the eight-column **CENTAURO** block transposition:

1. **Manuel Vargas (New York) to Álvaro Obregón, 14 March 1921** — silver-price dispatch, FAPECFT Fondo Álvaro Obregón, inv. 49 (1), f. 9, [UNM item 5824, PDF p. 9](https://econtent.unm.edu/digital/api/collection/fapecft/id/5824/download#page=9) (lead 5513). 48 groups (240 letters): **40 of 40 cipher words understood** (38 of 40 = 95.0% exact without repairing two single-letter transmission slips; 37 of 40 = 92.5% strictly image-only excluding the `N/E` overstrike in `NTAAS`).
2. **Ignacio P. Gaxiola (Washington, D.C.) to Álvaro Obregón, no. 382, 21 March 1921** — report on John H. Rosseter's meeting with Senator Fall and Attorney General Daugherty, FAPECFT Fondo Álvaro Obregón, inv. 49 (1), ff. 44–45, [UNM item 5824, PDF pp. 47–48](https://econtent.unm.edu/digital/api/collection/fapecft/id/5824/download#page=47). 224 groups (1,120 letters): **184 of 190 cipher words understood** (96.8%; 166 of 190 letter-exact; 18 words carry 1–2 letter telegraph slips and 6 words in block 8 are damaged by a three-group line repeat `CROUE IAJAN TPUNA` from block 7).
3. **Ignacio P. Gaxiola (New York) to Fernando Torreblanca, no. 1 (relay 470), 2 April 1921** — key-change notice, FAPECFT Fondo Álvaro Obregón, inv. 49 (2), f. 75, [UNM item 5825, PDF p. 1](https://econtent.unm.edu/digital/api/collection/fapecft/id/5825/download#page=1) (lead 5515). 24 groups (120 letters): **21 of 21 cipher words understood** (18 of 21 = 85.7% letter-exact reading the heavy `L` overstrike in `NCEIL`; 17 of 21 strictly excluding the overstrike; 3 single-letter telegraph/typing slips). It announces the ten-column replacement key **`SON OF PROSTITUTE`** (`HIJODEPUTA`), packaged separately in [gaxiola1921b](../gaxiola1921b/NOTES.md).

Across all three telegrams: **245 of 251 cipher words understood (97.6%)**, with **222 of 251 (88.4%)** letter-for-letter exact from the single surviving copies (**220 of 251 = 87.6%** strictly image-only excluding the two overstruck letters `NTAAS` and `NCEIL`) and every emended word bracketed in the readings (`docs/_replay.py gaxiola1921 --check`: 0% silent differences).

| Telegram | Groups | Cipher words | Read (exact, no slip repair) | Understood (slips mended) | Damaged words | Reading / Translation |
|---|---:|---:|---:|---:|---:|---|
| Vargas, 14 Mar 1921 (`5824` p. 9) | 48 | 40 | 38 (95.0%; 37 strict) | 40 (100.0%) | 0 | [Spanish](reading/vargas_1921-03-14.md) · [English](translation/vargas_1921-03-14.md) |
| Gaxiola no. 382, 21 Mar 1921 (`5824` pp. 47–48) | 224 | 190 | 166 (87.4%) | 184 (96.8%) | 6 (block 8 line repeat) | [Spanish](reading/gaxiola_no382_1921-03-21.md) · [English](translation/gaxiola_no382_1921-03-21.md) |
| Gaxiola no. 1, 2 Apr 1921 (`5825` p. 1) | 24 | 21 | 18 (85.7%; 17 strict) | 21 (100.0%) | 0 | [Spanish](reading/gaxiola_no1_1921-04-02.md) · [English](translation/gaxiola_no1_1921-04-02.md) |
| **Total** | **296** | **251** | **222 (88.4%; 220 strict)** | **245 (97.6%)** | **6** | `decode.py --check` |

## How the cipher works

CENTAURO is an eight-column fixed-block columnar transposition with five rows per block (40 letters per block, padded at the end with `X`).

1. Write the plaintext without spaces into rows of 8 letters under the keyword `C E N T A U R O`.
2. Rank the eight letters of `CENTAURO` alphabetically: `A=1, C=2, E=3, N=4, O=5, R=6, T=7, U=8`, giving the column order **`2 3 4 7 1 8 6 5`**.
3. Read each five-letter column top to bottom in numerical order (column 1 = `A`, column 2 = `C`, …, column 8 = `U`) and transmit the eight five-letter groups.
4. To decipher a block of 8 groups (`G1 … G8`), place them in order `G2, G3, G4, G7, G1, G8, G6, G5` and read across the five rows.

Worked block — first 8 groups of Gaxiola no. 1 (`5825` p. 1, dropping the extra trailing `E` typed on `RAIATE`):

| Group | G2 (`C`) | G3 (`E`) | G4 (`N`) | G7 (`T`) | G1 (`A`) | G8 (`U`) | G6 (`R`) | G5 (`O`) | Row plaintext |
|---|---|---|---|---|---|---|---|---|---|
| Cipher column | `NOONC` | `UPNTI` | `MAOOP` | `ERCPL` | `RAIAT` | `OTMRE` | `UUITC` | `NCEIL` | |
| Row 1 | `N` | `U` | `M` | `E` | `R` | `O` | `U` | `N` | `NUMEROUN` |
| Row 2 | `O` | `P` | `A` | `R` | `A` | `T` | `U` | `C` | `OPARATUC` |
| Row 3 | `O` | `N` | `O` | `C` | `I` | `M` | `I` | `E` | `ONOCIMIE` |
| Row 4 | `N` | `T` | `O` | `P` | `A` | `R` | `T` | `I` | `NTOPARTI` |
| Row 5 | `C` | `I` | `P` | `L` | `T` | `E` | `C` | `L` | `CIPLTECL` |

Joining the five rows yields `NUMERO UNO PARA TU CONOCIMIENTO PARTICIPLTE CL[AVE...]` ("Number one. For your information I inform you the key...").

## What was happening

In March and April 1921, newly inaugurated Mexican President Álvaro Obregón (who took office on 1 December 1920) was conducting confidential back-channel negotiations in Washington to secure diplomatic recognition from incoming U.S. President Warren G. Harding (inaugurated 4 March 1921), without signing the prior treaty demanded by the U.S. State Department to guarantee American oil and property rights [1].

- **Manuel Vargas** served as Mexico's Financial Agent (*Agente Financiero*) in New York (120 Broadway), reporting silver market quotations and policy risks directly to Obregón (`5824` p. 9, 14 March 1921). Under the U.S. Pittman Act of 1918, the U.S. Treasury was buying domestic silver at a fixed floor price; Vargas warned that an end to that guarantee would depress silver production and argued that Mexican export restrictions could trigger a market rebound.
- **Ignacio P. Gaxiola** acted as Obregón's personal envoy to Washington and New York, carrying Obregón's 16 March 1921 letter of introduction to President Harding (`5824` pp. 19–20). On 21 March (no. 382, `5824` pp. 47–48) he reported from the Hotel Washington that **"nuestro amigo de San Francisco"** — **John H. Rosseter** ("Mr. Ross" / "Rosseter", named in the same telegram and in `5825` p. 9) — had dined at midday with **"el Senador"** (Senator Albert B. Fall of New Mexico, Harding's newly confirmed Secretary of the Interior and chief congressional figure on Mexican policy, inferred from date and role) and Attorney General **Harry M. Daugherty** (explicitly distinguishing him from an oil-company lawyer of the same surname). Gaxiola suspected State Department obstruction because Rosseter returned guarded after four hours, and noted Rosseter's preference that U.S. recognition precede negotiations on pending claims, while consulting **Elmer Dover** (then in Tacoma, Washington) on a legal adviser for the Mexican embassy.
- On 2 April 1921 from New York, Gaxiola sent **no. 1** (`5825` p. 1) to Obregón's private secretary **Fernando Torreblanca** announcing a switch to the ten-column keyword **`SON OF PROSTITUTE`** (`HIJODEPUTA`), used in his numbered dispatches nos. 2–4 sent the same day ([gaxiola1921b](../gaxiola1921b/NOTES.md)). Torreblanca acknowledged receipt of no. 1 on the same day (`5825` p. 2: *"Enterado tu mensaje cifrado número uno de hoy"*).

[1] Context drawn directly from FAPECFT, Fondo Álvaro Obregón, inv. 49 (1)–(2), UNM items 5824 and 5825, including `5824` p. 1 (folder title), pp. 19–20 (Obregón's letter to Harding), p. 53 (Gaxiola's 28 March retrospective summary mentioning his 21 March cipher), and `5825` p. 2 (Torreblanca's 2 April acknowledgment). The identification of "el Senador" with Albert B. Fall is inferred from historical context.

## Who read it before, and what this folder adds

- **Daniel Bourdeau (with AI agents), 8 December 2026:** Published the CENTAURO column order `[2, 3, 4, 7, 1, 8, 6, 5]` (verified against the paired cipher/clear Harding telegram on `5824` pp. 10 and 13) and replayed `5824` p. 9 and `5825` p. 1 in `research/sweep_2026-12-08_clave_enrique_replay/replay.mjs` (closing leads 5513 and 5515 at intake, with no target folder).
- **What this folder adds:**
  1. **Direct image-verified corrections to `5824` p. 9 (lead 5513):** Reading `TGCUI` (not `TGGUI`), `NTAAS` (`N` struck heavily over `E`, not `ETAAS`), and `UIDEY` (not `UIDEX`) resolves three apparent slips in `replay.mjs` (`REDUZGASE` → `REDUZCASE`, `RESTRICCIOEES` → `RESTRICCIONES`, `MUX PRONTO` → `MUY PRONTO`), raising the letter-exact word count to 38 of 40 (95.0%).
  2. **Direct image-verified corrections to `5825` p. 1 (lead 5515):** Reading `NOONC` (not `NGONC`), four-letter `EGME` (missing trailing `R`, not `EGMIE`), and `TAOMC` (not `IAOMC`) turns `replay.mjs`'s garbled `"NUMEROUNG...ISSONOFPEOSIITUTE"` into **`"NUMERO UNO ... ES SON OF P[R]OSTITUTE"`**, identifying the replacement keyword `HIJODEPUTA` used in [gaxiola1921b](../gaxiola1921b/NOTES.md).
  3. **First known transcription and reading of Gaxiola no. 382 (`5824` pp. 47–48, 21 March 1921):** No full clear copy exists in the file (only Gaxiola's brief retrospective mention on `5824` p. 53, 28 March). We diagnose the three-group line-repeat error in block 8 (`CROUE IAJAN TPUNA` duplicated from block 7) and verify the remaining 5 columns of block 8 against the reconstructed Spanish clause.
  4. **No prior printed edition or DECODE entry** was located in checks of the repository (`targets/`, `research/`, `catalogue.json`) and web searches. No person has checked our transcriptions or readings against the scans.

## Transcription doubts and transmission errors

Every transcription was verified against 4,400-pixel renderings of the downloaded UNM PDFs (`sources.tsv`).

On `5824` p. 9 (Vargas, 14 March 1921):

- `NTAAS` (line 4, group 10): `N` overtyped directly on `E` by the typist to correct `ETAAS` → `NTAAS`, yielding exact `RESTRICCIONES`. Checked on 4,400-px enlargement - read: NTAAS; checked: image, decode
- `ABRSC` (`B` for `H` → `BARA` = `[hará]`) and `CXODE` (`D` for `E` → `MDXICANA` = `[mexicana]`): typed clearly on the form; sender or typist slips - read: ABRSC and CXODE, as typed; checked: image, decode

On `5824` pp. 47–48 (Gaxiola no. 382, 21 March 1921):

- `LSOAH` (group 1): a pencil mark in the margin before `L`. Pencil figures 2 to 8 stand over the next seven groups and pencil rules under the groups of the first lines, so the receiving office worked on this telegram in blocks of eight; the mark before `L` may be the figure 1. No decipherment of it is known (note added in review, 29 Dec 2026); final `H` overtyped over another letter - read: LSOAH; checked: image, decode
- `MTUSOCMTNM` (line 7, groups 69–70): typed without a space; split into `MTUSO CMTNM` - read: MTUSO CMTNM; checked: image, decode
- `ACESOU` (line 13, group 134): six letters typed; using the first five (`ACESO`) yields `NOESTRO`, whereas dropping the extra `O` (`ACESU`) yields exact `NUESTRO` - read: ACESO, the first five letters; checked: image, decode
- `PPEONE` (p. 48, line 6, group 212): six letters typed; the first five (`PPEON`) fit rows 1–4 of block 27 cleanly (`PERSONA`, `APROPIADA`, `ESE`, `PUESTO`) and give `N` for `D` in `DE ACUERDO` - read: PPEON, the first five letters; checked: image, decode
- **Block 8 line-repeat error (groups 58–60):** `CROUE IAJAN TPUNA` on line 6 duplicates groups 50–52 of line 5 (block 7). The five undamaged columns of block 8 (`DONRN`, `TEPAM`, `AUETO`, `NPETU`, `RSTAT`) preserve positions 4–8 of all five rows (`...NDRAT / ...POSUE / ...IENTEP / ...TRATA / ...UNTOM`), confirming the six damaged words `[tendrá] [tiempo] [suficiente] [para] [tratar] [asunto]` - read: CROUE IAJAN TPUNA, as typed; checked: image, decode
- Remaining 18 single- or two-letter slips (`AKER`, `LREGO`, `CMMIO`, `EH`, `DICI`, `AERCA`, `CCATRO`, `HORRS`, `INDDSCUTIBLL`, `MINISTRSS`, `NOESTRO`, `UUEVES`, `CONSULTAHELE`, `CAHO`, `APROPSADA`, `EHE`, `HIEMPRE`, `NE`): all clearly typed on the Zitácuaro relay copy (`Forma M. 3`, relayed via Palacio Nacional) and marked in brackets in the reading - read: as typed; checked: image, decode

On `5825` p. 1 (Gaxiola no. 1, 2 April 1921):

- `RAIATE` (group 1): six letters typed; the first five (`RAIAT`) fit row 1–5 of column 1 (`A`), leaving trailing `E` extra - read: RAIAT; checked: image, decode
- `NCEIL` (group 5): heavy black `L` struck directly over `E`/`P`, yielding exact `CLAVE` (checked on zoomed crop; counted under the strict image-only exclusion alongside `NTAAS`) - read: NCEIL; checked: image, decode
- `EGME` (group 13): four letters typed; inserting missing trailing `R` (`EGMER`) yields `PROSTITUTE` - read: EGME, as typed; checked: image, decode
- Two single-letter relay slips (`PARTICIPLTE`, `OISMO`) plus missing `R` in `EGME` are clearly typed on the form and marked in brackets - read: as typed; checked: image, decode

## Remaining gaps

- **Six damaged words in block 8 of Gaxiola no. 382 (`[tendrá] [tiempo] [suficiente] [para] [tratar] [asunto]`)** - blocker: needs-physical-access; the Zitácuaro relay copy on `5824` p. 47 duplicates three groups (`CROUE IAJAN TPUNA`) from line 5 into line 6. Settling the exact three lost cipher groups would require the original Washington sending form or the Mexico City Palacio Nacional receiving tape.
- **Single-letter relay slips across the three single-copy telegrams** (2 in Vargas p. 9, 18 in Gaxiola no. 382, 3 in Gaxiola no. 1) - blocker: needs-physical-access; each letter is plainly typed on the sole surviving archival sheet; only a duplicate transmission or sending form could settle them mechanically.

No person has checked the transcriptions or readings against the scans.

## Escalation

- [x] siblings — checked the companion key change announced in `5825` p. 1; the three telegrams in the replacement ten-column key (`HIJODEPUTA`) are packaged separately in [gaxiola1921b](../gaxiola1921b/NOTES.md)
- [x] clear-pages — checked neighbouring pages of `5824` and `5825` for clear copies of these three telegrams: none exists (`5824` p. 53 holds only a brief 28 March retrospective summary of no. 382; `5825` p. 2 holds only Torreblanca's acknowledgment of no. 1)
- [x] known-keys — CENTAURO (`[2, 3, 4, 7, 1, 8, 6, 5]`, published in `research/sweep_2026-12-08_clave_enrique_replay/replay.mjs`) applied and reproduced by `decode.py --check`
- [x] print — repository (`targets/`, `research/`, `catalogue.json`) and web searches checked; no printed edition or prior reading of no. 382 located
- [n/a] key-rebuild — CENTAURO was already published by Daniel Bourdeau on 8 December 2026
- [x] retry — high-resolution 4,400-pixel crops checked for every overstruck or anomalous group across all three telegrams

Source files: UNM FAPECFT item 5824 PDF (79 pages, SHA-256 `92f637f678650aa6a92eb26a892df42b637e69424567d7627b8d7dd1d7412810`) and item 5825 PDF (63 pages, SHA-256 `86e5518175306ef2ec43585ac043d1e846cd58687f0f72ec02a8d71a6c92dc84`), downloaded from the public UNM Digital Repository download links at slow single-thread pace. No images are committed.

## Credit order (31 December 2026)

George Lasry read no. 382 first: his reading is on ww1ciphers.com since 28 December 2026 (https://www.ww1ciphers.com/m/4558), a day before Andrew Beling's here. (request R002 in `research/ww1ciphers_lasry_2026-12-31/`)

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Manuel Vargas, New York, to Álvaro Obregón, Mexico City, 14 March 1921](https://www.ww1ciphers.com/m/4569). 95% of the words of his text stand without brackets. Our own key on our own transcription gives 95% letter for letter. State kept: no higher state by our count.
- [Ignacio P. Gaxiola, New York, to Fernando Torreblanca, Mexico City, 2 April 1921](https://www.ww1ciphers.com/m/4570). 86% of the words of his text stand without brackets. Our own key on our own transcription gives 86% letter for letter. State kept: no higher state by our count.
