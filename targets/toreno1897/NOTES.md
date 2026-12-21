# AHNOB Toreno 1897 Cuba War of Independence Clave A-Z Cipher Telegrams (`toreno1897`)

Status: read in part (41 of 51 documents read >=95%, 10 read in part; mutually exclusive cipher-word partition: 898 unmarked exact + 103 verified 1-digit/phase-shift repairs in `{+...}` = 1,001 read + 38 holes in `[...]` = 1,039 total cipher words, 96.3% read, minimum read share 0.667 on #5325; 5,855/6,059 = 96.6% mechanical units exact, 0 unmarked and 0 dropped in `replay.py`; 21 unrelated January 1897 Toreno entries excluded after 26-shift negative screening).

## Provenance & Image Conditions
- **Archive:** Archivo Historico de la Nobleza (AHNOB, Toledo), Archivo de los Condes de Toreno, `TORENO,C.7,D.1` (PARES `4036120`) and `TORENO,C.7,D.2` (PARES `4036122`).
- **Image conditions:** The scans are linked. Republication rights were not verified. Zero image or PDF binaries are committed in this folder; all 96 full-resolution archival scans are indexed by PARES gallery URL and SHA-256 digest in `frames.tsv`.

## Cipher System & Master Key (`key.tsv`, `keys/master_base.tsv`, `keys/clave_<L>.tsv`)
- Every labeled `Clave <Letter>` / `Letra <Letter>` telegram (51 documents in this target across 16 attested Claves `A, B, D, E, F, G, K, L, M, P, R, S, T, U, X, Z`) uses **one single shared 90-entry 2-digit homophonic substitution table** (`10`-`99` -> `base_idx in 0..25`), concatenated into a digit stream and re-blocked into 3-digit (or, in `#5413` and one group `5769` of `#5410`, 4-digit) telegraph groups with trailing `0` or `00` padding (`00` occurs 89/89 times strictly at run end on the 31 Training docs and 115/115 times across all 51 decoded docs, 0 mid-run).
- The `Clave <Letter>` designation selects a Caesar shift over the **26-letter Spanish alphabet** `ALPHA = "ABCDEFGHIJKLMNÑOPQRSTUVXYZ"` (including `K` and `Ñ`, omitting `W`):
  `plaintext(code, L) = ALPHA[(base_idx[code] + ALPHA.index(L)) % 26]`.
- **4-digit blocking confirmed (`#5413` and `#5410`):**
  - `#5413` (1897-01-26, General Luis Prats, Cienfuegos -> Havana, `PARES 4036122` img 67, form 131, `26 gps 4`, `Clave S`) blocks the exact same 2-digit stream into 4-digit groups (`2013 1824 3222 ...`) and decodes 50/50 letters 100% exact (`se le facilite armamento Mauser` / `tiene ciento dicho sistema`).
  - `#5410` (1897-01-16, General Luque, `Clave X`, header `1 gp 4 / 196 gps 3`) contains one 4-digit group `5769` on form 109 line 2; parsing `[0-9?]{3,4}` intact decodes `REMPLAZAR RUS LKROSA` (`remplazar Rus; L[a] Rosa`) with zero phase shift.
- **Catalogue label corrections:**
  - `#5401` (catalogued as `Clave D`): form 125 scan (`img066_top`) and overlapping relay forms 154-155 read `Clave P`; decodes cleanly under `Clave P` (shift 16).
  - `#5427` (catalogued as `Clave E`): form 271 scan (`img270`) shows cursive `Clave T.` (and recipient `Comandante Lago`); decodes cleanly under `Clave T` (shift 20) to `MIL CIEN INFANTES`.
  - `#5420` (`U?`) confirmed `Clave U` (shift 21); `#5342` (`Z?`) confirmed `Clave Z` (shift 25).

## Pre-Registered Holdout, Weyler Memoir Telegrams & `#5396` Prior-Art Corroboration
- **One-shot Holdout (`verification/RESULT_v1.json`):** 12 untouched `v1` Holdout documents (3 unseen Claves `P, S, T` = 8 docs + 4 unseen intra-Clave docs from `R, D, B`), frozen with DigiCert RFC 3161 (`MANIFEST_v1.sha256.tsr`) before measurement (`9,999` shuffled controls):
  - `lex = 0.6955` vs. controls `mean = 0.0567`, `best = 0.1372`, `z = 40.45`, `0/9999` controls at or above, verdict **`VALIDATED`**.
- **5 Weyler *Mi mando en Cuba* vol. III Telegrams (`#5327, #5406, #5407, #5410, #5418`):** All 5 were quarantined during blind ciphertext-only key recovery on the 31 open Training telegrams, then included here as full documents: read from Weyler's printed summary where Weyler prints the sense (Madrid, 1910, pp. 492, 494, 511, 513), and read/verified verbatim with the recovered key across all 14 cipher runs (`#5327` Clave S and `#5406` Clave R 100% exact, with `#5406` preserving full casualty figures omitted from Weyler; `#5407` Clave R 1 verified HD=1 slip `si{+g}ue`; `#5410` Clave X 2 verified HD=1 slips + 2 holes `Placet[a]s` and `L[a]`; `#5418` Clave E 2 verified HD=1 slips `f{+u}erza`, `d{+o}s`).
- **Historical Identification & Prior-Art Corroboration on `#5396` (found after reading):** Telegram `#5396` (1897-01-02, General Bazán at Ciego de Ávila to General Ahumada at Havana, Clave X) concerns the Spanish writer **Manuel Ciges Aparicio** (1873-1936, then a sergeant in the 8th Company of Cazadores de Barcelona, written *Miguel Ciges Aparicio* by the 1897 clerk), Italian soldier **Mario Vittorio Divizia** (alias *Juan Vives*), and Ciego de Ávila parish priest **Miguel Franzón**. Post-solve historical verification located a partial published quotation of an undated contemporary military court-martial decipherment of `#5396` from the Archivo General Militar de Segovia in Sylvia Truxa, "En el laberinto carcelario de Ciges Aparicio", *Anales de Literatura Española*, núm. 5 (1986-1987), pp. 519-532 (p. 524). AHNOB `#5396` supplies the exact transmission date (`1897-01-02`) that Truxa could only bracket as 1-6 January 1897, and the unallocated pair `03` in run 5 (`MARIOVICTOR?ODIVIZIA`) explains why the 1897 AGMS decipherer rendered the surname as `Mario Víctor Hodivizia`.

## Negative Screen of 21 Excluded January 1897 Toreno Entries (`reproduce_controls.py --full`)
All 18 additional January 1897 Toreno catalogue entries plus the 4 unlabeled Madrid/Washington diplomatic wires were tested across all 26 shifts of `keys/master_base.tsv` at both digit offset `0` and offset `1` (preserving mid-run `00..09` pairs as `?` in the denominator so letters cannot glue across invalid pairs). One entry (`#5413`, 4-digit `Clave S`) tested positive and was promoted to a solved document above; the remaining 21 entries test negative and remain open in `catalogue.json`:

| ID | Date & Route | Group Format | Digits Tested | Mid-Run `00-09` (`off0` / `off1`) | Best 26-Shift Lex | Why Another System |
| --- | --- | --- | ---: | --- | ---: | --- |
| 5320 | 1897-01-03 Manzanillo -> Havana | 1-2 digits | 6 | 0/3 / 0/2 | 0.0000 | Private Campos-Gamundi `Cifra especial` (1-2 digit symbols 1..33) |
| 5326 | 1897-01-05 Santiago -> Havana | 4-digit | 24 | 0/12 / 0/11 | 0.3636 | 4-digit codebook (Denis -> Sec. General Govt; gibberish `cvbxuelolrb`) |
| 5328 | 1897-01-17 Manzanillo -> Havana | 1-2 digits | 13 | 0/6 / 0/6 | 0.0000 | Private Campos-Gamundi `Cifra especial` |
| 5332 | 1897-01-22 Manzanillo -> Havana | 1-2 digits | 6 | 0/3 / 0/2 | 0.0000 | Private Campos-Gamundi `Cifra especial` |
| 5333 | 1897-01-25 Manzanillo -> Havana | 1-2 digits | 8 | 0/4 / 0/3 | 0.0000 | Private Campos-Gamundi `Cifra especial` |
| 5335 | 1897-01-26 Manzanillo -> Havana | 1-2 digits | 10 | 0/5 / 0/4 | 0.0000 | Private Campos-Gamundi `Cifra especial` |
| 5338 | 1897-01-14 Trinidad -> Havana | 4-digit | 8 | 0/4 / 2/3 | 0.0000 | 4-digit `Clave comandantes militares` (Antonio Cano -> Subinspection) |
| 5339 | 1897-01-16 Trinidad -> Havana | 4-digit (17 gps) | 68 | 0/34 / 4/30 | 0.1562 | Full form 91 (`img048`): 4-digit `Clave comandantes militares` |
| 5340 | 1897-01-18 Trinidad -> Havana | 4-digit (37 gps) | 148 | 0/74 / 6/67 | 0.0597 | Full form 92 (`img048`): 4-digit `Clave comandantes militares` |
| 5345 | 1897-01-25 Santiago -> Havana | 4-digit | 24 | 0/12 / 2/11 | 0.3636 | 4-digit codebook (gibberish `l?pbcy?ruiz`) |
| 5409 | 1897-01-01 Havana -> Washington | 3-digit (8 gps) | 24 | 1/12 / 1/10 | 0.0000 | Unlabeled diplomatic 3-digit codebook (mid-run `09`) |
| 5411 | 1897-01-04 Havana -> Madrid | 3-digit (54 gps) | 162 | 2/80 / 7/77 | 0.0519 | Unlabeled diplomatic 3-digit codebook (mid-run `00..09`, gibberish) |
| 5412 | 1897-01-06 Havana -> Madrid | 3-4 digits | 15 | 2/7 / 0/7 | 0.0000 | Variable-width 3/4-digit Ministry of Overseas Affairs cipher |
| 5414 | 1897-01-28 Havana -> Manzanillo | 1-2 digits | 14 | 0/7 / 0/6 | 0.5714 | Private Gamundi-Campos `Cifra especial` (single digits 6, 8) |
| 5415 | 1897-01-08 Havana -> Santiago | 4-digit | 24 | 0/12 / 1/11 | 0.3636 | `Clave primero enero numero dos` (4-digit consular/governor cipher) |
| 5417 | 1897-01-03 Havana -> Trinidad | 4-digit | 28 | 0/14 / 1/13 | 0.3077 | 4-digit `Clave comandantes militares` (Subinspection -> Col. Lara) |
| 5423 | 1897-01-07 Havana -> Washington | 3-digit (17 gps) | 51 | 1/24 / 2/22 | 0.3636 | Unlabeled diplomatic 3-digit codebook (mid-run `01`, `06`) |
| 5424 | 1897-01-08 Havana -> Madrid | 4-digit | 24 | 0/12 / 1/11 | 0.6667 | 4-digit treasury codebook (all 6 groups clustered in `3647..3668`) |
| 5425 | 1897-01-08 Havana -> Madrid | 3-digit (44 gps) | 132 | 1/65 / 4/61 | 0.1311 | Unlabeled diplomatic 3-digit codebook (mid-run `01`, `02`) |
| 5426 | 1897-01-12 Havana -> Washington | 2-3 digits | 14 | 2/7 / 2/6 | 0.0000 | Diplomatic `Cifra 74` (`341 400 001 400`, mid-run `00`) |
| 5431 | 1897-01-16 Havana -> Manzanillo | 1-2 digits | 17 | 0/8 / 0/8 | 0.5000 | Private Gamundi-Campos `Cifra especial` |

## Read Accounting (`{+...}` vs `[...]`)
- Per `CONTRIBUTING.md`, verified **Hamming-distance-1** in-word clerk slips in multi-letter words (verified programmatically with `0` violations across all 51 readings) and the 6 deterministic phase-shift recoveries (`#5322, #5330, #5393, #5396, #5399, #5401`) are marked with `{+...}` and counted as **read**.
- **Mutually exclusive cipher-word partition across all 51 documents:** `898` unmarked exact + `103` repaired via `{+...}` = `1,001` read + `38` holes in `[...]` (including mixed word `des{+a}mparad[a]` in `#5318` counted once under holes) = `1,039` total cipher words (`96.34%` read; `41 read`, `10 read in part`). Every HD=2 substitution (`#5334 racion[a]da`, `#5342 ob[j]etivo`, `#5396 o[b]ispo`, `#5397 i[nm]inente`, `#5400 c[o]n`, `#5410 Placet[a]s`), omitted letter (`#5325 Qui[n]tín`, `#5336 di[n]amitario`), noise group (`#5342 [ees]`), multi-pair corruption (`#5322 Sanct[i]`), blotted `?`, unallocated `01..09`, truncated ending, and two-letter slip (`n[o]`, `L[a]`) stays in `[...]` as a hole.

## Transcription doubts
- `40` vs `41 gps` (#5325, `img001_33183272.jpg`, forms 1-2) - read: 40 groups (`13+6+6+15`); checked: image, decode; 16x scan inspection confirms 40 groups are physically written on forms 1-2 (the 41st group was omitted by the 1897 clerk at the form 1 -> form 2 page turn, leaving `051` = `Bande[ras]` on form 2).
- `5769` (#5410, `img057_33183002.jpg`, form 109 line 2) - read: 5769 (4-digit group matching header `1 gp 4 / 196 gps 3`); checked: image, decode; parsing 5769 intact recovers `remplazar Rus; L[a] Rosa` with zero phase shift.
- `224 224` (#5399, forms 113-114 page turn) - read: 224 224 (clerk page-turn dittography); checked: image, decode; both 224 groups are clearly written in ink (237 groups vs clerk tally 236), kept unedited in `transcriptions/5399.txt` and `replay.py`, with downstream recovery `abandonando {+línea} {+férrea} {+y} {+plaza} {+a}` marked `{+...}` in `readings/5399.md`.
- `413` (#5330, form 45 line 3, `111 413 418`) - read: 413 (spurious clerk group); checked: image, decode; 413 is clearly written in ink (93 groups vs clerk tally 92), kept unedited in `transcriptions/5330.txt` and `replay.py`, with downstream recovery `acabo {+de} {+recorrer}` marked `{+...}` in `readings/5330.md`.
- `878` (#5322, form 21 line 1, `678 878 847`) - read: 878 (clerk dittography); checked: image, decode; 878 is clearly written in ink, kept unedited in `transcriptions/5322.txt` and `replay.py`, with downstream recovery `Jo{+s}é {+Miguel} {+Gó}mez` (`R:40`=`V` is HD=1 from `R:41`=`S`) marked `{+...}` in `readings/5322.md`.
- `6?9` (#5322, form 20 line 5) - read: 6?9 (unresolved ink blot); checked: image, decode; heavy ink blot obscures the middle digit on the PARES scan.
- `106 283` (#5401, form 128 line 2) - read: 106 283 (clerk omitted 0 after 6); checked: image, decode; 106 283 is clearly written in ink, kept unedited in `transcriptions/5401.txt` and `replay.py`, with downstream recovery `Remed{+ios} {+avance} {+rápido} {+a} {+Arroyo}` marked `{+...}` in `readings/5401.md`.
- `Clave P` (#5401, form 125 line 3) - read: Clave P; checked: image, decode; form 125 and overlap relay forms 154-155 clearly show P (catalogued as D), confirmed by Clave P decode.
- `233 330` (#5393, form 121 line 2) - read: 233 330 (clerk extra 3); checked: image, decode; 233 330 is clearly written in ink, kept unedited in `transcriptions/5393.txt` and `replay.py`, with downstream recovery `m{+a}ndo part{+ida} {+de} {+provincia} {+Habana}` marked `{+...}` in `readings/5393.md`.
- `086 146 642 362` (#5396, form 136 line 4) - read: 086 146 642 362 (1-digit clerk phase slip after BARC); checked: image, decode; written digits confirmed on scan, kept unedited in `transcriptions/5396.txt` and `replay.py`, with downstream recovery `Barcel{+ona} {+Miguel} {+Ciges} {+Aparicio} {+comprometido}` marked `{+...}` in `readings/5396.md`.
- `Clave T.` and `Comandante Lago` (#5427, form 271) - read: Clave T. / Lago; checked: image, decode; cursive capital T (catalogued as E) decodes to MIL CIEN INFANTES under Clave T.
- `observas` / `me precisas` (#5331, form 47 clear text) - read: observas / me precisas (normalized to observase / me precisan in reading); checked: image, decode; clerk wrote -as endings clearly in ink.
- `Repeticion` variants (#5337, forms 86-89) - read: clean Repeticion on forms 88-89 (103 gps); checked: image, decode, transcription; forms 88-89 resolve transmission overlines on forms 86-87.
- `?` smudged digits (#5321 L12, #5324 L10, #5330 L15/L18, #5395 L12, #5402 L8, #5416 L12) - read: preserved as ? or Pass A/B consensus; checked: image, decode, transcription; dual independent Pass A/B audit achieved 4,224/4,249 (99.41%) agreement with 0 length mismatches.

## Remaining gaps
- Four physically blotted or smudged `?` digits on the PARES scans (`#5322` form 20 `6?9` in `Carril[lo]`, `#5395` `3?` in `Ca[m]pana`, `#5402` `8?` in `ava[n]ce`, `#5416` `?7` in `H[o]nda`) - blocker: illegible; ink blots and faint strokes on the PARES scans cannot be resolved without another copy.
- Unallocated `01..09` pairs (`02/03/04/05/06/09` in `#5325` `Bande[ras]`, `#5337` `Sa[nt]a`, `#5396` `Beñ[...a]` and `Victor[i]o`, `#5428` `Júc[a]ro`), 2-digit/multi-digit wire corruptions (`#5318` `[infantería a]`, `#5322` `[Gómez]` and `Sanct[i]`, `#5334` `racion[a]da`, `#5342` `[ees]` and `ob[j]etivo`, `#5393` `[alg]una`, `#5396` `co[rr]espondencia`, `[ad]min[i]stración`, `o[b]ispo`, `#5397` `i[nm]inente`, `#5400` `c[o]n`, `#5410` `Placet[a]s`), omitted-letter/truncated endings (`#5318, #5322, #5325, #5336, #5395, #5400, #5402, #5404`), and two-letter whole-word slips (`#5322` `n[o]`, `#5410` `L[a]`) - blocker: needs-physical-access; the unique surviving AHNOB TORENO,C.7,D.1-2 received forms are clean ink copies of already-corrupted 1897 wire transmissions, so confirming originating digits requires physical archive access to originating telegraph station books or the AGMS court-martial dossier in Segovia.

## Escalation
- [x] siblings: checked all 72 January 1897 Toreno entries (45 original + 5 Weyler + 18 additional entries + 4 diplomatic wires), promoting `#5413` (`Clave S`, 4-digit) to solved and documenting all 21 negative entries, plus adjacent PARES 4036120/4036122 forms (`#5337` Repeticion, `#5401` overlap relay forms 154-155).
- [x] clear-pages: checked all adjacent forms in both PARES galleries for contemporary decipherments; none exist for the 51 documents.
- [x] known-keys: checked AHN Ultramar PARES 6051253 (1869-1881 telegraph keys) and tested all 26 shifts x 2 offsets of the recovered 90-entry master table across all 72 entries.
- [x] print: checked Weyler Mi mando en Cuba vol. III (University of Miami Digital Collections, pp. 492, 494, 511, 513 for `#5327, #5406, #5407, #5410, #5418`), Sylvia Truxa in Anales de Literatura Española 5 (1986-1987, p. 524, partially quoting an undated AGMS court-martial decipherment of `#5396`, found after reading), DECODE, HCPortal, Crackciphers, Cryptiana, HistoCrypt, and Cryptologia; none of the other 45 decoded entries has a published reading.
- [x] key-rebuild: recovered all 90/90 base entries (10-99) ciphertext-only from 31 Training docs and validated on the 12-doc unseen-Clave RFC 3161 Holdout (z=40.45, 0/9999 controls).
- [x] retry: re-audited `#5325` (`40` vs `41` gps), `#5406` cleartext parity, `#5410` (`5769` 4-digit group), `#5413` (`26 gps 4`), `#5322` (`José Miguel Gómez`), and programmatic Hamming-1 `{+...}` verification across all 51 documents, re-ran docs/_replay.py --check (0 unmarked, 0 dropped across 6,059 units), and regraded all 51 documents.

## Reading check note
`docs/_check_reading.py toreno1897` reports a clean share on the 41 `read` documents (`translated 41/41`); telegraph headers/abbreviations (`Gral.`, `V. E.`) and standalone signatures (`Linares.`, `Gandullo.`, `Luque.`, `Ahumada.`, `Pin.`, `Luis Prats.`) are split as short sentences by the automated checker.
