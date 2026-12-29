# General Ramón Corona to Minister of War, Guadalajara, December 1871 – January 1872 (catalogue 11475)

Status: read in part (**167 of 185 cipher words = 90.3%** in six telegrams). The three telegrams of the catalogue entry, T1, T2 and T3: strictly exact unbracketed cipher words **35 of 48 = 72.9%** — T1: 17/22 = 77.3% [18/22 = 81.8% counting 19th-century *ausiliar* on p. 32 as exact], T2: 5/8 = 62.5%, T3: 13/18 = 72.2%; 42/48 = 87.5% counting the words with bracketed corrections. The three telegrams of exp. 10844 added on 29 Dec 2026 ([beling_1872](beling_1872/NOTES.md)), read at the time: 132 of 137 = 96.4%.

**Until 29 Dec 2026 the count of T1-T3 was 28 of 48 (58.3%).** The clear copies in exp. 10844 gave four of the seven open codewords (`62` brigada, `80` Neri, `142` caballería, `143` infantería), which stand in seven places of T1 and T3. Open now: `173, 184, 193` (5 tokens) and the opening fragment `[eo]` in T3 (blind holdout on T3 **VALIDATED** at `z = 6.8`, `0/200` controls).

## 1. Source documents (T1-T3)

Three part-cipher telegrams sent by General Ramón Corona (commander of the 4th Division in Guadalajara during the Plan de La Noria rebellion) to the Minister of War (Ignacio Mejía, as the catalogue entry names the addressee). Corona held the west for President Juárez against Porfirio Díaz's revolt:

- **T1 (`AHSEDENA exp. XI/481.4/10846`, ff. 21–22, PDF pp. 31–32):** Two-page pencil draft/copy, No. 2, Dec 1871 / Jan 1872. 12 cipher runs (89 numeric groups; **22 cipher words**: 17 strictly exact unbracketed [18 counting 19th-century *ausiliar* on p. 32], 1 slip *a[ux]iliar* on p. 31, 1 phonetic *au[x]iliar* on p. 32, and 3 open nomenclator codeword occurrences).
- **T2 (`AHSEDENA exp. XI/481.4/10846`, f. 26, PDF p. 36):** Official telegraph copy, remitted from Guadalajara 28 December 1871, received in Mexico at 5:35 PM. 8 cipher runs (51 numeric groups + written `"y"` in `28 - y - 10 - 7 - 41 - 2 - 36`; **8 cipher words**: 5 strictly exact [*rifles, adarmes, templar, soldar, disparar*] and 3 with slips [*m[ue][ll]es*, *c[o]bre*, *sa[l]ta*], with the overwritten sign after `"S."` in `S. - 8 - 36` likely a clear `"E"` for *se*). Marked **`read in part`** because three of the eight cipher words contain a slip.
- **T3 (`AHSEDENA exp. XI/481.4/9288`, f. 18, PDF p. 22):** Official telegraph copy, remitted 31 January 1872, received in Mexico at 5:00 PM. 2 cipher runs (76 numeric groups; **18 cipher words**: 13 strictly exact [*me, dicen, hoy, Neri, entran, aquí, dispersos, brigada, Ochoa, a, Guerra, sufrió, mucha*], 2 with single-letter slips [*contrama[r]cha*, *dispersi[ó]n*], 2 open nomenclator codeword occurrences, and 1 unread opening fragment `12 9` = `[eo]`). **Held out completely blind until `verification/RESULT_v1.json` was recorded.**

Measured on `ciphertext.txt`: 216 numeric groups across 22 runs (T1: 89, T2: 51, T3: 76; recounted 23 Dec 2026), 41 distinct codes (34 letter codes in `1..41` + 7 nomenclator codes `62, 80, 142, 143, 173, 184, 193`).

### Cipher-word count by telegram

| Telegram | Exact (unbracketed) | Corrected slips (bracketed) | Open nomenclator / unread | Total cipher words | Exact share |
|---|---:|---:|---:|---:|---:|
| T1 (`10846`, pp. 31–32) | 17 (18 incl. *ausiliar*) | 2 (*a[ux]iliar*, *au[x]iliar*) | 3 (`173`, `184`, `193`) | 22 | 77.3% (81.8%) |
| T2 (`10846`, p. 36) | 5 (*rifles, adarmes, templar, soldar, disparar*) | 3 (*m[ue][ll]es*, *c[o]bre*, *sa[l]ta*) | 0 (overwritten `S. [E/8]` = *se* likely clear) | 8 | 62.5% |
| T3 (`9288`, p. 22) | 13 | 2 (*contrama[r]cha*, *dispersi[ó]n*) | 3 (`184`×2, unread `[eo]`) | 18 | 72.2% |
| **Total T1–T3** | **35 (36 incl. *ausiliar*)** | **7** | **6** | **48** | **72.9% (75.0%)** |

### Three more telegrams, exp. 10844 (Andrew Beling, PR #4952, added 29 Dec 2026)

Corona, 28 December 1871 (PDF p. 52), and Corona with Governor Ignacio L. Vallarta, 14 January (pp. 48–49) and 15 January 1872 (p. 46), all from Guadalajara to the Minister of War: 539 numbers. Andrew Beling, with AI agents, found and transcribed them, applied the letter table of this folder unchanged and compared every word with the clear copies that the Ministry wrote on the next leaves (pp. 53, 50, 47). They were read at the time, so no first reading is claimed for them. They came as a folder of their own (`corona1872`) and were moved here in the review, because the key is the same. Everything on them is in [beling_1872](beling_1872/NOTES.md).

| Telegram | Straight from the key | Slip, word given by the clear copy | Not read | Cipher words | Counted as read |
|---|---:|---:|---:|---:|---:|
| 28 Dec 1871 (p. 52) | 8 | 2 | 0 | 10 | 10 |
| 14 Jan 1872 (pp. 48–49) | 97 | 6 | 5 | 108 | 103 (95.4%) |
| 15 Jan 1872 (p. 46) | 18 | 1 | 0 | 19 | 19 |
| **Total** | **123** | **9** | **5** | **137** | **132 (96.4%)** |

**All six telegrams: 167 of 185 (90.3%).** In T1–T3 a word with a slip is not counted, since no clear text of those messages is known; in the three of exp. 10844 it is, since the clear copy of the same message gives it. Straight from the key in all six: 158 of 185 (85.4%).

These telegrams are also a test of the letter table from outside: 92 of their 137 cipher words come out whole with the values recovered from T1–T3 alone, and no value is contradicted.

## 2. Key structure (mod-5 vowels + alphabetical consonants + nomenclator)

Corona's 1871–1872 cipher combines a clean alphabetical numeric letter table (`1..41`) with higher-numbered nomenclator codewords (`62..193`):

- **Vowels (`1..15`, exact `mod 5` arithmetic progression):**
  - `a = 1, 6, 11` (+5)
  - `e = 2, 7, 12` (+5)
  - `i = 3, 8, 13` (+5)
  - `o = 4, 9, 14` (+5)
  - `u = 5, 10, 15` (+5)
- **Consonants (`16..41`, strictly alphabetical Spanish order including digraph `18=ch`):**
  - `16=b, 17=c, 18=ch, 19=d, 20=f, 21=g, 22=h, [23=j, 24=l?], 25=l, [26=ll?], 27/28=m, 29/30=n, [31=ñ], 32=p, 33=q, 34/35=r, 36=s, 37=t, 38=v, [39=x?], 41=y, 42=z` (used in T3 *hoy* and yeísta T2 *myueyes* = *muelles*). `38` = v (*vuelva*, *grave*) and `42` = z (*Zacoalco*, *organizar*) come from the clear copies in exp. 10844, not from T1–T3.
- **Codewords known from the clear copies of the time in exp. 10844 (17, `beling_1872/clear_values.tsv`):** `55` Gobernador, `61` cuarta división, `62` brigada, `63` Legislatura, `80` Neri, `86` García de la Cadena, `138` revolución, `142` caballería, `143` infantería, `169` Estado, `175` (La) Barca, `178` Autlán, `182` Mascota, `186` Colima, `195` Jalisco, `204` Sinaloa, `211` Zacatecas. Four of them stand in T1–T3 and make sense there:
  - `62` (1x, T3: *dispersos brigada Ochoa*)
  - `80` (3x, T1: *puedo auxiliar a Neri* 2x; T3: *me dicen hoy Neri*). General Neri's brigade is what Corona and Vallarta ask for on 14 January.
  - `142` (1x, T1: *cuerpos tres y once de caballería*)
  - `143` (2x, T1: *con seiscientos infantería*, *con mil infantería*)
- **Open nomenclator codewords (3 codes, 5 tokens in T1 and T3 — left unmapped in `key.tsv`):**
  - `173` (1x, T1: *fortificar [173]* — strategic town/city)
  - `184` (3x, T1: *elementos de [184] y [193]*; T3: *De [184] me dicen hoy*, *Ochoa contramarcha a [184]* — major town/state, e.g. Durango; not Zacatecas, which is `211`)
  - `193` (1x, T1: *elementos de [184] y [193]* — second town/state paired with `184`)

## 3. Strictly blind holdout validation (`verification/RESULT_v1.json`)

Before decoding any letter of T3 (`9288/p-22`, 31 January 1872), we built `verification/key_v1.tsv` (31 codes) strictly from T1 and T2 (`10846/p-31, p-32, p-36`), transcribed T3 via an independent blind AI vision pass (`verification/holdout_v1.txt`, 76 tokens), and froze `MANIFEST_v1.sha256` (commit `cf6e09dac40`, pushed to `fork/corona1871` before measurement).

Single run of `tools/holdout/measure.py` (`metric = lex`, `lexicon_es_v1.txt`, 200 shuffled-key controls, seed `18720131`; `verification/RESULT_v1.json` kept untouched):

- **Score:** **`0.5972`** (`coverage = 89.47%`, 68/76 tokens covered by the 31 training codes)
- **Shuffled controls (200):** `best = 0.3380`, `p95 = 0.2368`, `mean = 0.1155`, `sd = 0.0709`, `at_or_above_real = 0/200` (`p_empirical = 0.005`, **`z = 6.8`**)
- **Criterion:** `threshold = 0.50`, `margin = 0.25`, `bar = 0.588`
- **Verdict:** **`VALIDATED`**
- **Sensitivity note:** The test has 76 groups and passes by `0.009` (`0.5972` vs bar `0.588`), and with 30 other random seeds the maintainer review obtained a pass in `17` of `30` runs.

Unblinding T3 then immediately confirmed three previously unattested alphabetical consonants right in their predicted slots (`21=g` in *Guerra*, `22=h` in *hoy*, `33=q` in *aquí*) plus `5=u` in *mucha*.

## 4. Historical context and clerk slips

T1 and T3 concern General Ramón Corona's operations against the Plan de La Noria rebels under General Donato Guerra and Ochoa in western/northern Mexico (December 1871 – January 1872), while T2 reports repairing fifteen-adarme rifles in Guadalajara (*templar las m[ue][ll]es y soldar con c[o]bre la boquilla*).

Receiving/draft slips documented verbatim in the decryptions and bracketed in the readings:
- **T1 R01 (`p. 31`):** `11 12 36 8 25 3 1 34 6` decodes `aesiliara` (`12=e` slip for `10=u` plus `s` for `x` in *a[ux]iliar a*; T1 R08 on `p. 32` writes `10=u` correctly: `ausiliara` = *au[x]iliar a*).
- **T2 R04 (`p. 36`):** The sheet literally writes `28 - y - 10 - 7 - 41 - 2 - 36` (`myueyes`), containing an intrusive clear `"y"` after `28` (`m`) plus yeísta `41=y` for *ll* in *m[ue][ll]es*.
- **T2 R06 (`p. 36`):** `17 8 16 34 12` decodes `cibre` (`8=i` slip for `9=o` in *c[o]bre*).
- **T2 R08 (`p. 36`):** `S. - 8 - 36 11 15 37 6` — the sign after `"S."` is heavily overwritten and may be a clear capital `"E"` (*se*) rather than digit `8` (`i`), followed by `sauta` (`15=u` slip for `25=l` in *sa[l]ta*).
- **T3 R02 (`p. 22`):** `en 12 9 7 29 37 35 1 30` decodes `en eoentran` (`12 9` = `eo`, unread 2-token opening before *entran aquí dispersos*), `contramacha` omits `r` in *contrama[r]cha*, and final `3 13 30` decodes `dispersiin` (`13=i` slip for `14=o` in *dispersi[ó]n*).

## Transcription doubts

T1–T3 only; for the telegrams of exp. 10844 see [beling_1872](beling_1872/NOTES.md).

All visual transcription and zoom adjudication of `10846/p-31, 32, 36` and `9288/p-22` was performed by AI vision sessions only (no independent human eye-check). On T3 (`9288/p-22`), a separate blind AI vision pass produced `verification/holdout_v1.txt` before decoding; post-measurement zoom adjudication corrected one digit (`L6 39 -> 35` in *sufrió*).

- `28 - y - 10 - 7 - 41 - 2 - 36` (`10846/p-36`, lines 4–5) - read: `28 y 10 7 41 2 36` (`myueyes` for *m[ue][ll]es*); checked: image (`p36_zoom.jpg`), decode, transcription; the sheet clearly writes a clear `"y"` between `28 -` and `- 10`, now restored in `T2_transcription.txt`.
- `S. - 8 - 36` (`10846/p-36`, line 7) - read: `S.` followed by an overwritten character (either clear capital `"E"` giving *se*, or digit `8`) then `36 11 15 37 6` (`sauta` for *sa[l]ta*); checked: image (`p36_zoom.jpg`), decode, transcription; `8` is retained in `ciphertext.txt` to preserve the 51-group count while the overwritten `"E"` reading (*se*) is noted explicitly.
- `8` (`10846/p-31`, line 2, between `17` and `7` in *seiscientos*) - read: 8; checked: image, decode, transcription; overwritten/retouched pencil digit between `17` and `7` matching `8=i` in `seiscientos`.
- `35` (`9288/p-22`, line 6, token 2, in *sufrió*) - read: 35; checked: image, decode, transcription; blind Pass A read `39`, zoom crop confirms `35` matching the scribe's `35` later on the same line (`dispersión`).
- `12 9` (`9288/p-22`, line 2, after clear `en`) - read: 12 9; checked: image, decode, transcription; ink clearly reads `12-9.` (`eo` before `entran`), left bracketed `[?]` in `T3_reading.md`.
- `13` (`9288/p-22`, line 7, token 2, in *dispersión*) - read: 13; checked: image, decode, transcription; ink clearly reads `13.` (telegraph slip for `14=o`).

## Remaining gaps

- Three nomenclator codewords (`173, 184, 193`, 5 tokens in T1 and T3) - blocker: no-key-material; they do not occur in the three telegrams of `exp. 10844` that have clear copies, and no codebook was found. Other SEDENA files of 1871-72 were not all searched for this key.
- Opening two-token fragment `12 9` (`eo`) after `en` in T3 (`9288/p-22`, line 2) - blocker: no-key-material; crisp digits decode `eo` before *entran aquí dispersos*, indicating a transmission slip or truncation unrecoverable without the sending draft.
- Unattested rare letters of the 1..41 table (`j, ll, ñ, x`) - blocker: no-key-material; absent from all six telegrams.
- Five words of 14 January 1872 (four that the clerk of the time could not read either, and *gua[r]necido*) - blocker: needs-physical-access; the numbers were wrong as received. Details in [beling_1872](beling_1872/NOTES.md).

## Escalation

- [x] siblings: inspected all 39 pages of `exp. 10846` and `exp. 9288` pp. 20–22; earlier Corona telegrams (`10846/p-16, 17` of Jan 1871) use a different numeric key. Three more telegrams in this key were found in `exp. 10844` (Andrew Beling, 26-29 Dec 2026, PR #4952). Also tested Corona's key on **D. Corella's telegram of 5 January 1872 from Potosí (`exp. 10846`, pp. 25–26)**: it uses a **different key** (Corella's letter codes lie strictly in `1..29`, with zero occurrences of `30..41` where Corona's high-frequency `r=34/35, s=36, t=37, y=41` sit, and applying `key.tsv` to Corella's opening `22-27-9-8-28-11-2-27` / `20-2-25-23-1-14-27-25-1-14-2` yields gibberish `hmoimaem` / `fel[23]aomlaoe`).
- [x] clear-pages: all 39 pages of `exp. 10846` were inspected; no clear copy or decipherment of the three telegrams was found there or on `exp. 9288` pp. 20-22. The three telegrams of `exp. 10844` have the Ministry's clear copies (pp. 47, 50, 53), used for 19 values of the key
- [x] known-keys: three other keys of 1871-72 from the same files are different. Corella's (`targets/corella1872`, consonants backwards on 1-29) gives no words on T1 or T3 (tried 23 Dec 2026), and of Corona's seven codewords only 62 occurs in that telegram; the key proposed for García and Donato Guerra (`targets/garciaguerra1871`) has 7 numbers in common and 1 equal value; Corona's own telegrams of January 1871 use another key
- [x] print: Roberto Narváez, *Historia Mexicana* 65/2 (2015), reads other telegrams of `exp. 9288` (vetting of 21 Dec 2026); one web search of 23 Dec 2026 for Corona's telegrams of December 1871 and January 1872 found none of them. No edition was gone through page by page
- [x] key-rebuild: the letter table is complete but for rare letters. `62`, `80`, `142` and `143` were fixed from the clear copies in `exp. 10844` (29 Dec 2026); `173`, `184` and `193` cannot be fixed from context, being places or persons met one to three times
- [x] retry: the slips and the fragment `12 9` were checked on zoomed crops and the readings regraded word by word on 23 Dec 2026; `12 9` stays unread
- [x] solver: constrained Spanish lexical matching on T1+T2 recovered the complete mod-5 vowel + alphabetical consonant system (`1..41`).
- [x] blind-holdout: froze `key_v1.tsv` (31 codes from T1+T2) and blind Pass A `holdout_v1.txt` (T3, 76 tokens) in `MANIFEST_v1.sha256` (`cf6e09dac40`) and measured once (`200b3206c98`): `lex = 0.5972` vs 200 controls (`best = 0.3380`, `z = 6.8`, `0/200`, margin `+0.009`, passing in `17/30` other random seeds) -> **`VALIDATED`**.
- [x] image-check: verified zoomed crops of `10846/p-31`, `10846/p-36`, `10846/p-25–26`, and `9288/p-22` (AI vision only).

## Credits

Viktor Kvant, with Google Gemini (PR #3116): transcription of T1–T3, recovery of the letter table from the ciphertext alone, the blind test and the readings. Andrew Beling, with AI agents (PR #4952): the three telegrams of `exp. 10844` with their clear copies, and the 19 values taken from them (`38`, `42` and 17 codewords). The clear copies are the Ministry of War's, of 1871-72. The files in `verification/` are Viktor Kvant's frozen test and were not changed; the frozen `key_v1.tsv` has none of the new values. No person has checked the images or the readings.
