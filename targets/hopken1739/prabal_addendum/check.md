# Verification and Archival Check: 11 Unglossed Pages and Swedish Gloss Key Extension (Issue #924)

## Credit

- **Archive:** Riksarkivet (Stockholm), Diplomatica Turcica `SE/RA/2119/2119.1/I/9/21`, IIIF series `R0003582` (`https://lbiiif.riksarkivet.se/arkis!R0003582/manifest`, 568 images). No archive image is redistributed in this repository.
- **Prior work credited:** WAINUT (`LcCompany`) and Daniel Bourdeau (`targets/hopken1739/`, PRs #236 and #379) rebuilt the French-glossed portion of this Code-1 syllabary (`../key.tsv`) from images `255` to `257` and `260`, ran the held-out test on `260`, and transcribed bare postscript `263`. None of WAINUT's files or credits are altered here; all new files live under `prabal_addendum/`.
- **Contribution (23-24 Nov 2026):** Prabal Gupta (`prabal-rje`): Swedish gloss rows from images `18`, `34`, and `50`; separate Swedish key extension (`key_swedish.tsv`); transcription, diacritic catalogue, mechanical decodes, and working Swedish/English readings of 11 unglossed pages (`p114R` to `p118R`, `p120L` to `p120R`); archival identification of the glossed duplicate copy (`p029R` to `p035R`) and reconciliation of all six conflicts against WAINUT's confirmed values.

---

## 1. The 11 unglossed pages as filed and the supralinear marks

- `transcription.txt` preserves the 11 unglossed pages (`p114R`, `p115L`, `p115R`, `p116L`, `p116R`, `p117L`, `p117R`, `p118L`, `p118R`, `p120L`, `p120R`) exactly as filed on Issue #924 (**1,610 four-digit groups**). No archive image is included.
- **Treatment of supralinear marks over groups:** Inspecting all 11 scans directly reveals that the marks written above cipher groups (ring, two strokes, and single curved/accent-like stroke) are **Swedish vowel diacritics applied directly to four-digit code groups containing `a` or `o`**:
  - **Ring (`°`):** modifies `a` to Swedish `å` (e.g., `1740°` = `så`, `1267°` = `lå`, `1110°` = `på`, `1305°` = `wå`, `1363°` = `frå`, `1255°` = `nå`, `1327°` = `må`).
  - **Two strokes (`¨`) and cursive single stroke (`´`/`ˇ`):** both mark Swedish umlaut `ä` or `ö` (the scribe writes `¨` either as two short strokes or as a single curved flick in fast handwriting, exactly as in the clear Swedish text on the same pages; e.g., `1511¨` = `fö`, `1305¨` = `wä`, `1740¨` = `sä`, `1705¨` = `rä`, `1264¨` = `lö`, `1157¨` = `nö`, `1227¨` = `öf`, `1601¨` = `strä`, `1608¨` = `är`).
  - This same convention explains the superscript `o` over the second digit of `1363` recorded by WAINUT in `../bare_263.tsv` (`p02`: `1636 1511 1062 1363° 1319 1551 1122` = `at förfråga sig`).
  - In `transcription.txt`, marks are stripped from the 4-digit group keys so the mechanical decoder uses uniform 4-digit lookup; all **110 marked groups** observed across `p114R` to `p120R` are catalogued with `(page, line, pos_in_line, group, mark_shape, swedish_vowel, word_context)` in `diacritics.tsv` and verified 100% against `transcription.txt` by `scripts/verify_reading.py`.
- **Other manuscript features noted on the 11 scans:**
  - `p114R` L11: `1457 1062 1093` (`barns`) is an interlinear scribal insertion with a caret between `1138` and `1055` (already included in `transcription.txt`).
  - `p116R` L11: `1305 1616 1110 1000 1260 1323` (`wårt pacquet`) is underdotted by the scribe as a deletion (marked `{[del:]}` ... `{[/del]}` in `transcription.txt` and absent from the duplicate copy `p031R`).
  - **Paleographic corrections noticed during review (kept separate so `transcription.txt` stays as filed):**
    1. `p114R` L13-L14 clear text transcribed `{til at wisa [händing?]} {den}` actually reads `til at wisa huru mycken` (`huru my- / ken`, confirmed on `p029R` L13).
    2. `p115L` L13 right margin: the final group `1093` (`hans` = `1420 1093`, clear on `p030L`) was clipped at the page edge of the scan and filed as `1126`.

---

## 2. Gloss rows of Riksarkivet images 18, 34, and 50

- All three glossed images belong to **one single general relation**:
  - **Despatch:** Relation **No. 6** (`N:o 6`, bottom of `p005R`), endorsed at top of `p005R` *"Douppelt. upl. ... d. 25 Jun. 1739. [Första utskriften ankom först d. 28 Sept. 1739]"* and *"17 1/12 April 39"*.
  - **Date, place, and signatures (`p056R`):** **Pera i Constantinopel, d. 1/12 April 1739**, signed `C. F. v. Höpken` and `E. Carlson` (`p005R` to `p056R`, 26 numbered sheets, reporting events from `13/24 Sept. 1738` to `26 March / 6 April 1739`).
  - **Image `018`** (`018L` and `018R`): 13 cipher runs covering `3 Nov.` and `8 Nov. 1738 St. N.` and the subsequent Nov. 1738 courier news (including the death of Knes Repnin from plague).
  - **Image `034`** (`034L` and `034R`): 19 cipher runs covering the `19/30 Dec. 1738` recap of earlier alliance negotiations (Stanislaus, Russia's rupture with the Porte, the Grand Vizier's overture).
  - **Image `050`** (`050L`; `050R` is folio `24` and contains clear Swedish prose only, reporting the deposition of Grand Vizier Yeğen Mehmed Pasha on `11/22 March 1739`, with zero cipher runs): 4 cipher runs covering `20 Feb. / 1 Mar.` and `10 Mar. 1739 St. N.`
- Every run (groups and Swedish interlinear gloss, run by run, 36 runs, **725 four-digit groups**, **188 distinct groups**) is recorded in `gloss_18_34_50.tsv`. Gutter-clipped line-end digits on left pages (`018L`, `034L`, `050L`) were verified on full-spread gutter crops and against the duplicate copy (`103L`, `119L`) as noted per run.
- **Audit of the 157 `swedish_gloss` entries against `gloss_18_34_50.tsv`:**
  - **153** of the 157 `swedish_gloss` groups occur directly in `gloss_18_34_50.tsv` (`glossed_multi` or `glossed_single`).
  - **4** groups tagged `swedish_gloss` in the 23 Nov key have 0 occurrences on images 18, 34, and 50 and are now honestly graded `carried_from_wainut` in `key_swedish.tsv`:
    - `1575` (`ir`, 6 tokens on the 11 pages) and `1616` (`rt`, 6 tokens): already confirmed `3/3` in WAINUT's `../key.tsv` (whose own source strings already cited `hopken1739:ir` and `hopken1739:rt`).
    - `1563` (`gre`, 2 tokens): `single 1/1` in WAINUT's `../key.tsv` (`agréable`, `255 r07`), and attested in Swedish on adjacent `p017R` (`någre = 1255 1563`), misattributed to `p018` in the 23 Nov note.
    - `1530` (`dre`, 1 token): `single 1/1` in WAINUT's `../key.tsv` as `dri` (`voudriés`, `256 r25`), adapted to `dre` (`andre`).

---

## 3. Separate key file, corrected counts, and all six conflicts with WAINUT

- `key_swedish.tsv` sits beside WAINUT's untouched `../key.tsv` and holds **only** Prabal's 207 entries (`157` `swedish_gloss` + `50` `bare_inferred`), with columns `group`, `value`, `tier`, `grade`, `wainut_value`, `wainut_status`, and `source`.
- **Corrected Tier-1 numbers (fixing the error caught on Issue #924):**
  - Strict Tier-1 key = **243 groups** (`157` `swedish_gloss` from `key_swedish.tsv` + `86` non-overridden non-unresolved entries from WAINUT's `../key.tsv`), **not 245**.
  - Why the 23 Nov report had 245 / 1,516: `1462` (`rince`, 5 tokens) and `1601` (`s`, 2 tokens) were inherited from WAINUT in the pre-export script, then overwritten as `bare_inferred` (`nce`, `stra`) in `key.tsv`. Both `1462` and `1601` are now strictly excluded from Tier-1 `decryption_frozen.txt` and remain bracketed there.
  - Strict Tier-1 mechanical coverage across the 11 pages = **`1,509 / 1,610` tokens (`93.7%`)**, not `1,516` (`94.2%`).
  - **Source split of those 1,509 Tier-1 tokens:** **`1,431` tokens** take one of the `157` `swedish_gloss` values and **`78` tokens** take one of the `86` WAINUT values. (If the 4 `carried_from_wainut` groups `1530`, `1563`, `1575`, `1616` [15 tokens total] are reassigned to WAINUT, the split is `1,416` from images 18/34/50 + `93` from WAINUT = `1,509`.)
  - Tier 1+2 expanded key (`293` groups = `243` Tier-1 + `50` `bare_inferred`) = **`1,604 / 1,610` tokens (`99.6%`)**, leaving 6 single-occurrence tokens unvalued (`1113`, `1475`, `1195`, `1492`, `1186`, `1726`).
- **Agreement on WAINUT's confirmed values:** Of 48 values that WAINUT marks `confirmed` and that also appear in `swedish_gloss`, **44 agree** and **4 differ** (`1220`, `1352`, `1624`, `1742`); two more WAINUT `confirmed` values differ from Tier-2 `bare_inferred` entries (`1462`, `1601`), making **6 conflicts in total**.

### Complete table of all six conflicts against WAINUT's `confirmed` values

| Group | WAINUT `key.tsv` (status & French witnesses) | Prabal `key_swedish.tsv` (tier & Swedish witnesses) | Resolution on re-examination |
|---|---|---|---|
| `1220` | **`e`** (`confirmed`, `9/10`, `l:1`): `255 r01` *Porte* (`1403 1616 1220`), `256 r12` *éclaircissemens*, `256 r24` *cette*, `256 r29` *Porte*, `257 r33` *differe*, `257 r36` *affaire*, `257 r43` *celle*, `257 r46` *concluë*, `260 h04` *celle*, *avec* (plus `258 r05/r08/r09/r15`, `259 l03/r04`) | **`a`** (`swedish_gloss`, noted `a/e`): `p034R` L05, L13 *denna* (`1020 1070 1220`), `p018R` L16 *dessa* (`1020 1615 1220`); **but** `p034L` L03 *emellan* (`1220 1415 1581 1393`) and `p050L` L06 *skulle* (`1108 1581 1220`) give **`e`** | **WAINUT (`e`) is right.** On the Swedish pages `1220` is `e` in *emellan*, *skulle*, *henne*, *wille*, *måtte*, *rådde*, *trodde*, *förtroende*, and occurs in *denna*/*dessa* only where 18th-c. Swedish varied between *denne/denna* and *desse/dessa*. |
| `1352` | **`se`** (`confirmed`, `3/3`): `256 r29` *seconder* (`1352 1749 1020 1062`), `256 r32` *defense* (`1020 1124 1652 1352`), `260 h12` *Ses* (`1352 1501`) (plus `258 r22` *refuser*, `261 l13` *seroit*, `261 r04` *Venise*, `261 r11` *service*, `259 r01` *rebrousser*, `259 r04` *sensibles*) | **`s`** (`swedish_gloss`): `p018R` L11 (`1352 1255 1712`, misread as *snara* on 23 Nov; actually glossed ***senare*** = `se-na-re`), `p034L` L06 *retablissement* (`... 1501 1352 1647` = `...s-se-ment`) | **WAINUT (`se`) is right.** Re-reading `p018R` L11 shows *senare* (`se-na-re`), and all 11 occurrences on `p114R`-`p120R` (*flatteuse*, *befrielse*, *observerade*, *påminnelse*, *interesse*, *Seraglions*, *sedermera*, *observera*, *skrifwelse*, *interesse*, *sedan*) read `se`. |
| `1624` | **`ble`** (`confirmed`, `2/2`): `255 r07` *honorable* (`1621 1157 1705 1624`), `256 r32` *redoutable* (`1712 1321 1222 1115 1624?`, already flagged `?` in `pairs.tsv`) | **`ku`** (`swedish_gloss`): `p018L` L01 *kunde* (`1624 1508`), `p018R` L06 *kunde* (`1624 1508`), `p034R` L13 *kunna* (`1624 1070 1331`), plus 6 occurrences on `p114R`-`p120R` | **Swedish (`ku`) is right.** In this cipher `1524` is `ble` (confirmed by WAINUT `255 r07` *agréable*, `259 r04` *sensibles*, and Swedish `p018R` *blefwen*, `p117L`/`p117R` *blef*). WAINUT's two `1624` readings (`255 r07`, `256 r32 1624?`) reflect the `5`/`6` handwriting similarity noted in WAINUT's own `VERIFY.md`. |
| `1742` | **`des`** (`confirmed`, `2/2`): `257 r50` *demander des* (`... 1742`), `260 h04` *deshonorable* (`1742 1621 1157 1705 1698`) (plus `256 r13/r16`, `257 r49`, `258 r10`, `261 r02/r08`, `259 l06`) | **`de`** (`swedish_gloss`): `p018R` L16 *giordes* (`1437 1097 1742`) | **WAINUT (`des`) is right.** `p018R` L16 itself is glossed *giordes* (`gi-or-des`), and `p030L`/`p031R` confirm *tordes* (`1273 1062 1742`) and *lycktades* (`1099 1000 1380 1115 1742`). The 23 Nov entry dropped the final `-s`. |
| `1462` | **`rince`** (`confirmed`, `2/3`, `nce:1`): `256 r29` *Puissances* (`1507 1478 1740 1462 1501` -> `nce`), `260 h08` *Prince* (`1143 1462`), `260 h10` *Prince* (`1143 1462`) (also `256 r15` X *instances* -> `nce`) | **`nce`** (`bare_inferred`, excluded from Tier 1): `p116L` L09, L12, `p116R` L02, `p117L` L05 *conferencer* (`1749 1495 1712 1462 1421/1062`), `p120R` L01 *correspondence* (`... 1045 1020 1462`) | **`nce` is right (with `1143 = pri`).** `1462 = nce` fits *Puissances*, *instances*, *conferencer* (4x), and *correspondence*, while WAINUT's `pairs_258_261.tsv` `261 r09` (*surprise* = `1690 1701 1143 1352`) independently confirms `1143 = pri`, giving *Pri-nce* (`1143 1462`). Kept out of Tier 1 because `1462` does not appear on images `18`, `34`, `50`. |
| `1601` | **`s`** (`confirmed`, `2/2`): `255 r06` *tems* (`1132 1632 1601`), `260 h11` *pas* (`1110 1601?`, explicitly flagged doubtful against `1501` in `VERIFY.md`); also `256 r16` X *Turcs* | **`stra`** (`bare_inferred`, excluded from Tier 1): `p117L` L09 *strängel:* (`1601¨ 1045 1018 l:`), `p117L` L10 *straf* (`1601 1021`), both confirmed verbatim by the glossed twin `p032L` | **`stra` is right.** Both `p117L` and `p032L` show `1601` unmistakably in *strängel:* and *straf*, and `p117L` L09 places a Swedish umlaut `¨` directly over `1601` (impossible for a bare consonant `s`). WAINUT's `1601 = s` places are `5`/`6` misreadings of `1501 = s` (`17/17` in WAINUT's key), as `VERIFY.md` already suspected on `260 h11`. Kept out of Tier 1 because `1601` does not appear on images `18`, `34`, `50`. |

- **Additional non-confirmed notes (not among the 6 `confirmed` conflicts, logged for completeness):**
  - `1021`: WAINUT hand-set `fensive` (`codeword, set by hand`, from `257 r38` *defensive*, `260 h04` *def:*). Swedish glosses (`p018L` *sielf*, *gifwa*; `p034L` *hufwud*, *sielf*; `p034R` *bref*; 22x on `p114R`-`p120R`) prove `1021 = f` (explaining `260 h04` `1020 1021` = *de-f:* and `259 r01` `1021 1501` = *-f-s* in *tifs*).
  - `1675`, `1457`, `1529`: On `p018L`/`p018R`/`p116L`/`p116R`, `1675 1457 1615:` ends in a colon and stands for abbreviated `Am-ba-ss:` (`Ambassadeuren`), while `1675 1529:` on `p116R`/`p117L` stands for `Am-b:` (`Ambassadeur`). Thus `1675 = am` (agreeing with WAINUT `260 h09` *amitie*), `1457 = ba` (confirmed by *barns* `p029R`, *tilbaka* `p035R`/`p054L`, *Baron* `p007L`/`p054L`), and `1529` (WAINUT speaker tag `[B]`) is `b` (also used as `B: Sinclair` on `p049R` and `p054L`). The as-filed 23 Nov values (`1675 = Ambassa`, `1457 = deur`) are preserved in `key_swedish.tsv` for exact decode parity, and the affected words (*barns*, *tilbaka*, *Ambassadeur*) are marked as departures in `reading_aligned.md`.
  - `1608`: On `p034R` L15 the scribe wrote `1205 1305 1608` under *hwad* (a slip for `1605`, which appears in the duplicate `p119R` L15). Elsewhere (`p018L` *arméen* = `1608 1415 1652` and *är* = `1608¨`; `p120L` *ärnade*, *arméen*, *försäkringar*; `p116L` *försäkringar*; `p117L` *utskrifningar*), `1608 = ar`. Kept as filed (`d`) in `key_swedish.tsv` for exact mechanical parity and marked as a departure in `reading_aligned.md`.

---

## 4. Mechanical decode, full 11-page Swedish reading, and sure cipher word counts

- **Reproduce and verify from `targets/hopken1739/prabal_addendum/`:**
  ```
  python3 scripts/decode.py --check
  python3 scripts/verify_reading.py
  ```
- `scripts/decode.py` reads `../key.tsv`, `key_swedish.tsv`, and `transcription.txt`, and reproduces both `decryption_frozen.txt` (**1,509/1,610 = 93.7%**, strict Tier-1 243 groups) and `decryption_expanded.txt` (**1,604/1,610 = 99.6%**, Tier 1+2 293 groups) byte-identically, with zero hand edits.
- `reading_sv.md` gives the full Swedish reading of all 11 pages (`p114R` to `p120R`) with clear manuscript text in `{braces}` and every inferred, unvalued, or Tier-1-departing piece in `[brackets]`; `reading_en.md` gives the complete English translation of all 11 pages.
- `scripts/verify_reading.py` walks all **1,610 groups** of `reading_aligned.md` letter-by-letter against the **strict 243-group Tier-1 frozen key** (`OK: all 1,610 groups verified with zero unmarked departures`). A cipher word counts as **sure (Tier-1 only)** only if every group in that word comes from the 243-group Tier-1 key with zero Tier-2 (`bare_inferred`) group, zero unvalued group, and zero departure mark:

| Page | Journal date (in Relation No. 5, 1/12 Apr 1739) | Groups (Tier-1 / total) | Sure Tier-1 cipher words | Tier-2 words | Tier-1 dep./norm. words | Unvalued words |
|---|---:|---:|---:|---:|---:|---:|
| `p114R` | Late Nov. 1738 (f. 13) | 154 / 158 (97.5%) | **50 / 64** (78.1%) | 2 | 10 | 2 |
| `p115L` | Late Nov. 1738 | 117 / 125 (93.6%) | **33 / 46** (71.7%) | 6 | 6 | 1 |
| `p115R` | Late Nov. / early Dec. 1738 | 138 / 147 (93.9%) | **43 / 58** (74.1%) | 9 | 6 | 0 |
| `p116L` | Early Dec. 1738 | 142 / 154 (92.2%) | **46 / 63** (73.0%) | 9 | 7 | 1 |
| `p116R` | 5/16 and 11 Dec. 1738 St. N. (f. 14) | 138 / 147 (93.9%) | **43 / 58** (74.1%) | 8 | 7 | 0 |
| `p117L` | 8/19 Dec. 1738 | 112 / 122 (91.8%) | **35 / 48** (72.9%) | 9 | 4 | 0 |
| `p117R` | 11/22 Dec. 1738 | 127 / 134 (94.8%) | **50 / 65** (76.9%) | 6 | 9 | 0 |
| `p118L` | 11/22 Dec. 1738 | 130 / 143 (90.9%) | **45 / 60** (75.0%) | 10 | 4 | 1 |
| `p118R` | 19/30 Dec. 1738 (f. 15) | 148 / 157 (94.3%) | **46 / 59** (78.0%) | 8 | 5 | 0 |
| `p120L` | 19/30 Dec. 1738 | 149 / 160 (93.1%) | **44 / 63** (69.8%) | 10 | 9 | 0 |
| `p120R` | 19/30 Dec. 1738 (f. 16) | 154 / 163 (94.5%) | **43 / 59** (72.9%) | 7 | 9 | 0 |
| **Total (single despatch: Relation No. 5, 11 pages)** | **1/12 April 1739** | **1,509 / 1,610 (93.7%)** | **478 / 643 (74.3%)** | **84** | **76** | **5** |

- By dated journal section within Relation No. 5: late Nov. to 11 Dec. 1738 (`p114R`-`p116R`) **215 / 289 (74.4%)**; `8/19 Dec. 1738` (`p117L`) **35 / 48 (72.9%)**; `11/22 Dec. 1738` (`p117R`-`p118L`) **95 / 125 (76.0%)**; `19/30 Dec. 1738` (`p118R`, `p120L`-`p120R`) **133 / 181 (73.5%)**.

---

## 5. Timestamp and SHA-256 of the Tier-1 key (no pre-registered zero-leakage claim)

- In `prabal-rje/branicki-1757`, all six files of `hopken-1739/` (`key.tsv`, `transcription.txt`, `decryption_frozen.txt`, `decryption_expanded.txt`, `reading.md`, `README.md`) were committed together in a single commit:
  - **Commit:** `b647718bcd3a8b373ccdddecad6a2e6afee02811`
  - **Commit timestamp:** `2026-11-23 22:19:06 -0500` (`2026-11-24 03:19:06 UTC`)
  - **SHA-256 of `hopken-1739/key.tsv`:** `0ecff0eef88e9f0cd09dc57a7298f1f4d0a46c1844776434d18e29a8412e0395`
  - **SHA-256 of `hopken-1739/transcription.txt`:** `312e75ffffaed2ef5b008bf7be0f3385179d56a8ab7c8cef608ffe6ac6ad4841`
- Because no earlier public commit or pre-bare-page SHA-256 of the Tier-1 key exists from before `p114R`-`p120R` were opened, **zero leakage is NOT claimed here**. The Tier-1 vs Tier-2 split in `key_swedish.tsv` documents provenance (attested on images `18`, `34`, `50` + WAINUT `key.tsv` vs inferred from `p114R`-`p120R`), not a pre-registered blind freeze.

---

## 6. Duplicate-despatch check, chancery ground-truth audit, and printed-edition search

### A. Do these 11 pages duplicate a glossed despatch in R0003582? **Yes (all 11 pages).**

Inspecting the surrounding openings of `R0003582` on 24 Nov 2026 established that **every one of the 11 unglossed pages (`p114R` to `p118R`, `p120L` to `p120R`, plus `p119L` to `p119R`) duplicates an interlinearly glossed copy bound earlier in the same volume (`p029R` to `p035R`)**:

| Unglossed copy (`p087R` to `p141R`, Relation No. 5, *Första utskriften*, rec. 28 Sept. 1739, *Från Dublettsamlingen 1907*) | Glossed copy (`p005R` to `p056R`, Relation No. 6, *Douppelt*, rec. 25 June 1739) | Folio |
|---|---|---:|
| `p114R` | `p029R` | 13 |
| `p115L`, `p115R` | `p030L`, `p030R` | 13v / 14r-facing |
| `p116L`, `p116R` | `p031L`, `p031R` | 14 |
| `p117L`, `p117R` | `p032L`, `p032R` | 14v / 15r-facing |
| `p118L`, `p118R` | `p033L`, `p033R` | 15 |
| (`p119L`, `p119R`, excluded from 11-page count) | (`p034L`, `p034R`) | 15v / 16r-facing |
| `p120L`, `p120R` | `p035L`, `p035R` | 16 |

- **Archival explanation:** Höpken and Carlson sent their 26-sheet general relation dated **Pera i Constantinopel, 1/12 April 1739** in multiple copies. The duplicate (*Douppelt*, No. 6, `p005R`-`p056R`) arrived in Stockholm first on **25 June 1739** and was deciphered interlinearly in Swedish by the Stockholm chancery. The first fair copy (*Första utskriften*, No. 5, `p087R`-`p141R`, stamped *Från Dublettsamlingen 1907* on `p087R`) arrived three months later on **28 September 1739** and was therefore filed unglossed (a third unglossed copy also appears later in the volume, e.g. `p165R` repeats `p113R`).
- **Date correction:** Because the despatch is dated **1/12 April 1739** (covering Sept. 1738 through March 1739, including Grand Vizier Yeğen Mehmed Pasha's deposition on `11/22 March 1739` on `p050R`), the internal journal dates on `p114R`-`p120R` (`11 Dec. St. N.`, `5/16 Dec.`, `8/19 Dec.`, `11/22 Dec.`, `19/30 Dec.`) belong to **November-December 1738**, not December 1739 as stated in the initial Issue #924 post.
- **Implication for `profile.json`:** `p114R`-`p120R` have `plaintext.location = ["separate folio"]` (the contemporary decipherment exists in archive on `p029R`-`p035R`), and are filed honestly as `decoded, not read` (`documents[].read = "not read"`), preserving WAINUT's `outcome.class = "read in part"` and all WAINUT credits.

### B. Independent chancery ground-truth check against `p029R`-`p033R`, `p035L`-`p035R`

Because the 23 Nov transcription and decode of `p114R`-`p120R` used only images `18`, `34`, and `50` and had never opened `p029`-`p033` or `p035`, the glossed twin provides an independent 18th-century ground-truth audit of the blind decode and reading:

- **What held up:** The running Swedish narrative across all 11 pages matches the Stockholm chancery's interlinear Swedish gloss word-for-word on almost every sentence, confirming 49 of the 50 `bare_inferred` syllables (`1015 ft`, `1076 og`, `1090 im`, `1099 ly`, `1114 cre`, `1122 g`, `1141 ee`, `1164 cu`, `1166 bä`, `1180 ch`, `1234 ob`, `1236 sco`, `1247 j`, `1249 kla`, `1268 we/wit`, `1281 ad`, `1284 ob`, `1310 dd`, `1311 ka`, `1316 rt`, `1332 rnes`, `1338 ker`, `1340 sto`, `1372 ju`, `1379 fru`, `1405 my`, `1421 r`, `1462 nce`, `1481 st`, `1489 plo`, `1494 skri`, `1500 ö`, `1503 sko`, `1516 ke`, `1527 he`, `1537 drö`, `1539 bli`, `1559 ed`, `1578 slu`, `1594 sui`, `1601 stra`, `1631 ts`, `1651 cli`, `1666 spo`, `1668 sy`, `1671 js`, `1683 ot`, `1709 at`, `1739 id`).
- **What the chancery gloss resolves (the 6 unvalued single-occurrence groups left open in `reading_sv.md`):**
  1. `1113` (`p114R` L03 / `p029R`): *så **flatteuse*** (`1113 = fla`).
  2. `1475` (`p114R` L09 / `p029R`): *den **Danska** captainskan* (`1475 = da`, **Danish**, correcting the blind footnote guess "Swedish?").
  3. `1195` (`p115L` L04 / `p030L`): *till **Said Effendi*** (`1195` = codeword for Said Effendi).
  4. `1492 1186` (`p116L` L07 / `p031L`): *på **Seraglions** befallning* (`1492 = gli`, `1186 = on`, matching WAINUT `256 r13` `1569 1186` = *qu'on*).
  5. `1726` (`p118L` L07 / `p033L`): *warit **wållandes** til* (with `1368 1585` vs `til` at the line break).
- **What the chancery gloss corrects in the 23 Nov blind reading / `bare_inferred` list:**
  1. `1173` (`p120R` L13 / `p035R`): glossed ***nyttan*** (`1173 = ny`, "usefulness"), **not** *rättan* (`bare_inferred: ra` was wrong).
  2. `1608` (`p120L` L01, L05 / `p035L`): glossed ***ärnade*** (`1608¨ = är`) and ***ifrån arméen*** (`1608 1415 1652`), resolving the bracketed `[1608]` and correcting *ordnade* to *ärnade*.
  3. `1457` (`p114R` L11 / `p029R`; `p120R` L09 / `p035R`): glossed ***barns befrielse*** (`1457 1062 1093`) and ***tilbaka*** (`1368 1187 1457 1311`), proving `1457 = ba` rather than `deur`.
  4. `1742` (`p115L` L12 / `p030L`; `p116R` L01 / `p031R`): glossed ***tordes*** and ***lycktades***, confirming WAINUT `1742 = des`.

### C. Printed-edition search (24 November 2026)

Five explicit web searches were run in English and Swedish on 24 November 2026:
1. `"Höpken" "Carlson" "1739" "Diplomatica Turcica" OR "R0003582" edition OR transcription OR deciphered`
2. `"Höpken" "Carlson" "Sinclair" "1/12 April 1739" OR "12 april 1739" Constantinople despatches`
3. `"Carl Fredrik von Höpken" "Edvard Carlson" "1739" "Bonneval" OR "Storviziren" OR "Kastamonu" OR "Castambol"`
4. `"Höpken" "Carlson" OR "Carleson" "1739" "depescher" OR "relation" "Konstantinopel" "Historiska handlingar" OR "utgåva" OR "Malmström"`
5. `"SE/RA/2119/2119.1/I/9/21" OR "Turcica" "Höpken" "1739" "chiffer" OR "kryptogram"`

- **Result:** No printed edition, transcription, or modern decipherment of Relation No. 5/6 (`1/12 April 1739`, `R0003582` images `005` to `056` / `087` to `141`) was found online. Published works located concern only Höpken and Carleson's earlier travel accounts (*Twänne stora swenska herrars rese-beskrifning*, Stockholm 1768; Paavo Roos, *Beskrifning öfwer resan till Ephesus och Scalanova*, 2007), secondary historical narrative (C. G. Malmström, *Sveriges politiska historia*; Svenskt Biografiskt Lexikon entries for Höpken and Carleson; C. Görür 2021 citation), and S. Kuneralp's edition of Villeneuve's French reports (already noted by WAINUT in `../NOTES.md`).
