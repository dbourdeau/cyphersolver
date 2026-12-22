# General Ramón Corona to Minister of War, Guadalajara, December 1871 – January 1872 (catalogue 11475)

Status: read in part (all 204 letter-cipher tokens across T1, T2, and T3 mapped and read; 12 tokens are 7 open nomenclator codewords `62, 80, 142, 143, 173, 184, 193` lacking a codebook witness; strictly blind holdout on T3 **VALIDATED** at `z = 6.8`, `0/200` controls).

## 1. Source documents

Three part-cipher telegrams sent by General Ramón Corona (commander of the 4th Division in Guadalajara during the Plan de La Noria rebellion) to the Minister of War:

- **T1 (`AHSEDENA exp. XI/481.4/10846`, ff. 21–22, PDF pp. 31–32):** Two-page pencil draft/copy, No. 2, Dec 1871 / Jan 1872. 12 cipher runs (91 tokens: 83 letter tokens + 8 nomenclator codeword occurrences).
- **T2 (`AHSEDENA exp. XI/481.4/10846`, f. 26, PDF p. 36):** Official telegraph copy, remitted from Guadalajara 28 December 1871, received in Mexico at 5:35 PM. 8 cipher runs (49 tokens: all 49 are letter tokens, zero nomenclator codewords).
- **T3 (`AHSEDENA exp. XI/481.4/9288`, f. 18, PDF p. 22):** Official telegraph copy, remitted 31 January 1872, received in Mexico at 5:00 PM. 2 cipher runs (76 tokens: 72 letter tokens + 4 nomenclator codeword occurrences). **Held out completely blind until `verification/RESULT_v1.json` was recorded.**

Measured on `ciphertext.txt`: 216 numeric groups across 22 runs (T1: 91, T2: 49, T3: 76), 41 distinct codes (34 letter codes in `1..41` + 7 nomenclator codes `62, 80, 142, 143, 173, 184, 193`).

## 2. Key structure (mod-5 vowels + alphabetical consonants + nomenclator)

Corona's 1871–1872 cipher combines a clean alphabetical numeric letter table (`1..41`) with higher-numbered nomenclator codewords (`62..193`):

- **Vowels (`1..15`, exact `mod 5` arithmetic progression):**
  - `a = 1, 6, 11` (+5)
  - `e = 2, 7, 12` (+5)
  - `i = 3, 8, 13` (+5)
  - `o = 4, 9, 14` (+5)
  - `u = 5, 10, 15` (+5)
- **Consonants (`16..41`, strictly alphabetical Spanish order including digraph `18=ch`):**
  - `16=b, 17=c, 18=ch, 19=d, 20=f, 21=g, 22=h, [23=j, 24=l?], 25=l, [26=ll?], 27/28=m, 29/30=n, [31=ñ], 32=p, 33=q, 34/35=r, 36=s, 37=t, [38=v, 39=x, 40=z?], 41=y` (used both in T3 *hoy* and yeísta T2 *mueyes* = *muelles*).
- **Open nomenclator codewords (7 codes, 12 tokens total across T1 and T3 — left unmapped in `key.tsv`):**
  - `62` (1x, T3: *dispersos [62] Ochoa* — likely a conjunction/preposition/title such as *de* or *y* or *Gral.*)
  - `80` (3x, T1: *puedo ausiliar a [80]* 2x; T3: *me dicen hoy [80]* — key locality or commander in the La Noria theater)
  - `142` (1x, T1: *cuerpos tres y once de [142]* — military arm, likely *caballería* or *infantería*)
  - `143` (2x, T1: *con seiscientos [143]*, *con mil [143]* — unit count noun, likely *hombres* / *infantes* / *soldados*)
  - `173` (1x, T1: *fortificar [173]* — strategic town/city)
  - `184` (3x, T1: *elementos de [184] y [193]*; T3: *De [184] me dicen hoy*, *Ochoa contramarcha a [184]* — major town/state, e.g. Zacatecas or Durango)
  - `193` (1x, T1: *elementos de [184] y [193]* — second town/state paired with `184`)

## 3. Strictly blind holdout validation (`verification/RESULT_v1.json`)

Before decoding any letter of T3 (`9288/p-22`, 31 January 1872), we built `verification/key_v1.tsv` (31 codes) strictly from T1 and T2 (`10846/p-31, p-32, p-36`), transcribed T3 via an independent blind AI vision pass (`verification/holdout_v1.txt`, 76 tokens), and froze `MANIFEST_v1.sha256` (commit `cf6e09dac40`, pushed to `fork/corona1871` before measurement).

Single run of `tools/holdout/measure.py` (`metric = lex`, `lexicon_es_v1.txt`, 200 shuffled-key controls, seed `18720131`):

- **Score:** **`0.5972`** (`coverage = 89.47%`, 68/76 tokens covered by the 31 training codes)
- **Shuffled controls (200):** `best = 0.3380`, `p95 = 0.2368`, `mean = 0.1155`, `sd = 0.0709`, `at_or_above_real = 0/200` (`p_empirical = 0.005`, **`z = 6.8`**)
- **Criterion:** `threshold = 0.50`, `margin = 0.25`, `bar = 0.588`
- **Verdict:** **`VALIDATED`**

Unblinding T3 then immediately confirmed three previously unattested alphabetical consonants right in their predicted slots (`21=g` in *Guerra*, `22=h` in *hoy*, `33=q` in *aquí*) plus `5=u` in *mucha*.

## 4. Historical context and minor clerk slips

T1 and T3 concern General Ramón Corona's operations against the Plan de La Noria rebels under General Donato Guerra and Ochoa in western/northern Mexico (December 1871 – January 1872), while T2 reports repairing fifteen-adarme rifles in Guadalajara (*templar las muelles y soldar con cobre la boquilla*).

Minor receiving/draft slips documented verbatim in the decryptions:
- **T1 R01 (`p. 31`):** `11 12 36 8 25 3 1 34 6` decodes `aesiliara` (`12=e` slip for `10=u` in *ausiliar a*; T1 R08 on `p. 32` writes `10=u` correctly).
- **T2 R06 (`p. 36`):** `17 8 16 34 12` decodes `cibre` (`8=i` slip for `9=o` in *cobre*).
- **T2 R08 (`p. 36`):** `S. 8 36 11 15 37 6` decodes `S. isauta` (apparent slips `8` for `2/7/12=e` in *se*, and `15=u` for `25=l` in *salta*).
- **T3 R02 (`p. 22`):** `en 12 9 7 29 37 35 1 30` decodes `en eoentran` (`12 9` = `eo`, likely a truncated/corrupted 2-token opening before *entran aquí dispersos*), `contramacha` omits `r` in *contramarcha*, and final `3 13 30` decodes `dispersiin` (`13=i` slip for `14=o` in *dispersión*).

## Transcription doubts

All visual transcription and zoom adjudication of `10846/p-31, 32, 36` and `9288/p-22` was performed by AI vision sessions only (no independent human eye-check). On T3 (`9288/p-22`), a separate blind AI vision pass produced `verification/holdout_v1.txt` before decoding; post-measurement zoom adjudication corrected one digit (`L6 39 -> 35` in *sufrió*).

- `8` (`10846/p-31`, line 2, between `17` and `7` in *seiscientos*) - read: 8; checked: image, decode, transcription; overwritten/retouched pencil digit between `17` and `7` matching `8=i` in `seiscientos`.
- `35` (`9288/p-22`, line 6, token 2, in *sufrió*) - read: 35; checked: image, decode, transcription; blind Pass A read `39`, zoom crop confirms `35` matching the scribe's `35` later on the same line (`dispersión`).
- `12 9` (`9288/p-22`, line 2, after clear `en`) - read: 12 9; checked: image, decode, transcription; ink clearly reads `12-9.` (`eo` before `entran`), left bracketed `[?]` in `T3_reading.md`.
- `13` (`9288/p-22`, line 7, token 2, in *dispersión*) - read: 13; checked: image, decode, transcription; ink clearly reads `13.` (telegraph slip for `14=o`).

## Remaining gaps

- Seven nomenclator codewords (`62, 80, 142, 143, 173, 184, 193`, 12 tokens total across T1 and T3) - blocker: no-key-material; no codebook or parallel translated dispatch in this key was found in `exp. 10846` or `exp. 9288`.
- Opening two-token fragment `12 9` (`eo`) after `en` in T3 (`9288/p-22`, line 2) - blocker: no-key-material; crisp digits decode `eo` before *entran aquí dispersos*, indicating a transmission slip or truncation unrecoverable without the sending draft.
- Unattested rare letters of the 1..41 table (`j, ll, ñ, v, x, z`) - blocker: no-key-material; absent from T1–T3.

## Escalation

- [x] siblings: inspected all 39 pages of `exp. 10846` and `exp. 9288` pp. 20–22; earlier Corona telegrams (`10846/p-16, 17` of Jan 1871) use a different numeric key.
- [x] solver: constrained Spanish lexical matching on T1+T2 recovered the complete mod-5 vowel + alphabetical consonant system (`1..41`).
- [x] blind-holdout: froze `key_v1.tsv` (31 codes from T1+T2) and blind Pass A `holdout_v1.txt` (T3, 76 tokens) in `MANIFEST_v1.sha256` (`cf6e09dac40`) and measured once (`200b3206c98`): `lex = 0.5972` vs 200 controls (`best = 0.3380`, `z = 6.8`, `0/200`) -> **`VALIDATED`**.
- [x] image-check: verified zoomed crops of `10846/p-31`, `10846/p-36`, and `9288/p-22` (AI vision only).
