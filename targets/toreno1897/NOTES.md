# AHNOB Toreno 1897 Cuba War of Independence 3-Digit Clave A-Z Cipher Telegrams (`toreno1897`)

Status: read in part (16 of 45 documents read >=95%, 29 read in part; 818/951 cipher words = 86.0% exact, 5,367/5,563 = 96.5% mechanical unit match; 4 unrelated Madrid/Washington diplomatic wires #5409, #5411, #5423, #5425 excluded after negative 26-shift screening).

## Provenance & Image Conditions
- **Archive:** Archivo Historico de la Nobleza (AHNOB, Toledo), Archivo de los Condes de Toreno, `TORENO,C.7,D.1` (PARES `4036120`) and `TORENO,C.7,D.2` (PARES `4036122`).
- **Image conditions:** The scans are linked. Republication rights were not verified. Zero image or PDF binaries are committed in this folder; all 94 full-resolution archival scans are indexed by PARES gallery URL and SHA-256 digest in `frames.tsv`.

## Cipher System & Master Key (`key.tsv`, `keys/master_base.tsv`)
- Every labeled `Clave <Letter>` / `Letra <Letter>` telegram (45 documents in this target) uses **one single shared 90-entry 2-digit homophonic substitution table** (`10`-`99` -> `base_idx in 0..25`), concatenated into a digit stream and re-blocked into 3-digit telegraph groups with trailing `0` or `00` padding (`00` occurs 89/89 times strictly at run end on the 31 Training docs and 106/106 times across all 45 decoded docs, 0 mid-run).
- The `Clave <Letter>` designation selects a Caesar shift over the **26-letter Spanish alphabet** `ALPHA = "ABCDEFGHIJKLMNÑOPQRSTUVXYZ"` (including `K` and `Ñ`, omitting `W`):
  `plaintext(code, L) = ALPHA[(base_idx[code] + ALPHA.index(L)) % 26]`.
- **Catalogue label corrections:**
  - `#5401` (catalogued as `Clave D`): form 125 scan (`img066_top`) and overlapping relay forms 154-155 read `Clave P`; decodes cleanly under `Clave P` (shift 16).
  - `#5427` (catalogued as `Clave E`): form 271 scan (`img270`) shows cursive `Clave T.` (and recipient `Comandante Lago`); decodes cleanly under `Clave T` (shift 20) to `MIL CIEN INFANTES`.
  - `#5420` (`U?`) confirmed `Clave U` (shift 21); `#5342` (`Z?`) confirmed `Clave Z` (shift 25).
- **Excluded unrelated diplomatic wires (`#5409, #5411, #5423, #5425`):** Four unlabeled 3-digit telegrams between Havana and Madrid/Washington tested negative across all 26 shifts (`171` valid 2-digit pairs, `IC_2dig = 0.01417`, pooled 26-shift `max_lex = 0.0468`; per-wire `5409: 0.0`, `5411: 0.0533`, `5423: 0.1739`, `5425: 0.0645` in `reproduce_controls.py --full`), confirming a separate diplomatic 3-digit codebook; they are excluded from `toreno1897` so they remain open in `catalogue.json`.

## Pre-Registered Holdout, Memoir Verification & Prior-Art Corroboration (`#5396`)
- **One-shot Holdout (`verification/RESULT_v1.json`):** 12 untouched `v1` Holdout documents (3 unseen Claves `P, S, T` = 8 docs + 4 unseen intra-Clave docs from `R, D, B`), frozen with DigiCert RFC 3161 (`MANIFEST_v1.sha256.tsr`) before measurement (`9,999` shuffled controls):
  - `lex = 0.6955` vs. controls `mean = 0.0567`, `best = 0.1372`, `z = 40.45`, `0/9999` controls at or above, verdict **`VALIDATED`**.
- **External Memoir Verification (`reproduce_controls.py --full`):** Applied the frozen blind `keys/master_base.tsv` (zero edits) to all 14 runs across the 5 closed Weyler *Mi mando en Cuba* vol. III memoir cribs (`#5418` Clave E, `#5406` Clave R, `#5407` Clave R, `#5410` Clave X, and post-Holdout `#5327` Clave S); all 5 matched Weyler's published 1910 text (with 1-digit scan slips `FSERZA` for `FUERZA` and `DRS` for `DOS` in `#5418`, and `MAXIMOSIXUE` in `#5407`).
- **Historical Identification & Prior-Art Corroboration on `#5396` (found after reading):** Telegram `#5396` (1897-01-02, General Bazán at Ciego de Ávila to General Ahumada at Havana, Clave X) concerns the Spanish writer **Manuel Ciges Aparicio** (1873-1936, then a sergeant in the 8th Company of Cazadores de Barcelona, written *Miguel Ciges Aparicio* by the 1897 clerk), Italian soldier **Mario Vittorio Divizia** (alias *Juan Vives*), and Ciego de Ávila parish priest **Miguel Franzón**. Post-solve historical verification located a partial published quotation of an undated contemporary military court-martial decipherment of `#5396` from the Archivo General Militar de Segovia in Sylvia Truxa, "En el laberinto carcelario de Ciges Aparicio", *Anales de Literatura Española*, núm. 5 (1986-1987), pp. 519-532 (p. 524). AHNOB `#5396` supplies the exact transmission date (`1897-01-02`) that Truxa could only bracket as 1-6 January 1897, and the invalid 2-digit pair `03` in run 5 (`MARIOVICTOR?ODIVIZIA`) explains why the 1897 AGMS decipherer rendered the surname as `Mario Víctor Hodivizia`. This partial prior solution was found after reading and was never used in blind key recovery.

## Transcription doubts
- `224 224` (#5399, forms 113-114 page turn) - read: 224 224 (clerk page-turn dittography); checked: image, decode; both 224 groups are clearly written in ink (237 groups vs clerk tally 236), kept unedited in `transcriptions/5399.txt` and `replay.py`, with downstream recovery `abandonando [línea férrea y plaza a]` bracketed as a marked repair in `readings/5399.md`.
- `413` (#5330, form 45 line 3, `111 413 418`) - read: 413 (spurious clerk group); checked: image, decode; 413 is clearly written in ink (93 groups vs clerk tally 92), kept unedited in `transcriptions/5330.txt` and `replay.py`, with downstream recovery `acabo [de recorrer]` bracketed as a marked repair in `readings/5330.md`.
- `878` (#5322, form 21 line 1, `678 878 847`) - read: 878 (clerk dittography); checked: image, decode; 878 is clearly written in ink, kept unedited in `transcriptions/5322.txt` and `replay.py`, with downstream recovery `jove[n Miguel Gó]mez` bracketed as a marked repair in `readings/5322.md`.
- `6?9` (#5322, form 20 line 5) - read: 6?9 (unresolved ink blot); checked: image, decode; heavy ink blot obscures the middle digit on the PARES scan.
- `106 283` (#5401, form 128 line 2) - read: 106 283 (clerk omitted 0 after 6); checked: image, decode; 106 283 is clearly written in ink, kept unedited in `transcriptions/5401.txt` and `replay.py`, with downstream recovery `Remed[ios avance rápido a Arroyo]` bracketed as a marked repair in `readings/5401.md`.
- `Clave P` (#5401, form 125 line 3) - read: Clave P; checked: image, decode; form 125 and overlap relay forms 154-155 clearly show P (catalogued as D), confirmed by Clave P decode.
- `233 330` (#5393, form 121 line 2) - read: 233 330 (clerk extra 3); checked: image, decode; 233 330 is clearly written in ink, kept unedited in `transcriptions/5393.txt` and `replay.py`, with downstream recovery `m[a]ndo part[ida de provincia Habana]` bracketed as a marked repair in `readings/5393.md`.
- `086 146 642 362` (#5396, form 136 line 4) - read: 086 146 642 362 (1-digit clerk phase slip after BARC); checked: image, decode; written digits confirmed on scan, kept unedited in `transcriptions/5396.txt` and `replay.py`, with downstream recovery `Barcel[ona Miguel Ciges Aparicio comprometido]` bracketed as a marked repair in `readings/5396.md`.
- `Clave T.` and `Comandante Lago` (#5427, form 271) - read: Clave T. / Lago; checked: image, decode; cursive capital T (catalogued as E) decodes to MIL CIEN INFANTES under Clave T.
- `observas` / `me precisas` (#5331, form 47 clear text) - read: observas / me precisas (normalized to observase / me precisan in reading); checked: image, decode; clerk wrote -as endings clearly in ink.
- `Repeticion` variants (#5337, forms 86-89) - read: clean Repeticion on forms 88-89 (103 gps); checked: image, decode, transcription; forms 88-89 resolve transmission overlines on forms 86-87.
- `?` smudged digits (#5321 L12, #5324 L10, #5330 L15/L18, #5395 L12, #5402 L8, #5416 L12) - read: preserved as ? or Pass A/B consensus; checked: image, decode, transcription; dual independent Pass A/B audit achieved 4,224/4,249 (99.41%) agreement with 0 length mismatches.

## Remaining gaps
- Scattered 1897 clerk/telegrapher single-digit and 6 phase-shift slips across the read-in-part dispatches - blocker: needs-physical-access; only the unique received telegraph copy in AHNOB TORENO,C.7,D.1-2 is online on PARES, so confirming originating digits requires physical archive access to dispatch books.
- 19 blotted or smudged digits marked `?` across 5,563 cipher characters (including #5322 form 20 `6?9` and #5396 form 136 `03` / `Beñ[...a]`) - blocker: illegible; ink blots and faint strokes on the PARES scans cannot be resolved without another copy.

## Escalation
- [x] siblings: checked all 49 open Toreno 3-digit entries, 5 closed Weyler memoir cribs (#5327, #5406, #5407, #5410, #5418), and adjacent PARES 4036120/4036122 forms (including #5337 Repeticion and #5401 overlap relay forms 154-155).
- [x] clear-pages: checked all adjacent forms in both PARES galleries for contemporary decipherments; none exist for the 45 open documents.
- [x] known-keys: checked AHN Ultramar PARES 6051253 (1869-1881 telegraph keys) and tested all 26 shifts of the recovered 90-entry master table across all 49 entries.
- [x] print: checked Weyler Mi mando en Cuba vol. III (University of Miami Digital Collections), Sylvia Truxa in Anales de Literatura Española 5 (1986-1987, p. 524, which partially quotes an undated AGMS court-martial decipherment of #5396, found after reading), DECODE, HCPortal, Crackciphers, Cryptiana, HistoCrypt, and Cryptologia; 5 closed leads match Weyler vol. III and none of the other 44 open entries has a published reading.
- [x] key-rebuild: recovered all 90/90 base entries (10-99) ciphertext-only from 31 Training docs and validated on the 12-doc unseen-Clave RFC 3161 Holdout (z=40.45, 0/9999 controls).
- [x] retry: re-audited all 6 phase-shifted runs against PARES scans, removed PHASE_SLIPS from replay.py for pure unedited mechanical replay (5,563 units), re-ran docs/_replay.py --check (0 unmarked, 0 dropped), and regraded all 45 documents.

## Reading check note
`docs/_check_reading.py toreno1897` reports a clean share of 0.836 on the 16 `read` documents (`translated 16/16`); telegraph headers/abbreviations (`Gral.`, `V. E.`) and standalone signatures (`Linares.`, `Gandullo.`, `Luque.`, `Ahumada.`) are split as short sentences by the automated checker.
