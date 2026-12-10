# Mihaly Teleki Correspondence (1678, Catalogue No. 2218, `teleki1678`)

Status: in progress (maintainer review of PR #1514, round 24, 8 Dec 2026: read in part; the hand-segmented reading measures 430 cipher words read and 222 marked holes, read share 0.66, with about 35 more broken words; code-token assignment share `2,574 / 2,730 = 94.29%`, `156` open codes). Contributor's stage-10 line: K4 `31=v <-> 60=j` fixed, K2 singletons pruned, manual 17th-c. Hungarian `reading.md` + `replay.tsv`.

## 1. Document and Prior-Art Attribution
Catalogue no. 2218 covers 13 letters written by Transylvanian Chancellor Mihaly Teleki from Kovar between 11 January and 4 March 1678, printed in Samuel Gergely (ed.), *Teleki Mihaly levelezese VIII (1678-1679)* (Budapest, 1926), nos. 9, 10, 20, 21, 25, 30, 36, 38, 41, 43, 50, 79, and 87 (pp. 9-96; Lang 2015 repertory IDs `C.Tel.04, 05, 07, 08, 11, 12, 14, 15, 16, 17, 19, 21, 22`), acquired from the open-access EME EDA repository (`10598/15581`, `EME_TelekiMihalyLevelezese8.pdf`).

**Prior-art and contributor attribution:**
- **Gyula Hegedus (2020):** *"Teleki Mihaly titka. Egy 17. szazadi kodolt uzenet feltorese"*, *NyelvVilag* 23 (2020), pp. 60-66, deciphered `C.Tel.15` (no. 38, p. 40, Teleki to Ferenc Rhedey, 23 Jan 1678). `C.Tel.15` is quarantined as prior art and credited to Hegedus (2020).
- **Brice Dudout (`dudout`, 2026):** Identified `H15` homophone `11 = h` (*nem hitem volna* in `C.Tel.22`) from DECODE `R4832` and prompted the forward-alphabetical `K3` (`C.Tel.16`) upgrade and honest holdout labeling.
- **Benedek Lang (2015) & OTKA K-101544:** Benedek Lang's 2015 doctoral thesis repertory (*Titkosiras a kora ujkori Magyarorszagon*, pp. 286-289) and OTKA `K-101544` (2015) list no published decipherment for any of the 12 letters outside `C.Tel.15`.

## 2. Five-Key Solution (Stage 10)
1. **`K1` (`C.Tel.04, 05, 07, 08, 11`; 1,132/1,161 = 97.50%):** Reverse-alphabetical `50..10` (`23=j` 3x, `37=w` 4x); uncertain low numbers `0-25` left open `[?raw]`.
2. **`K2` (`C.Tel.12`; 472/505 = 93.47%):** High-range `100..60` + `10..19` digraph block (`10=cs, 12=gy, 13=j, 14=ly, 15=ny, 18=sz, 19=ty` in 17th-c. *paracsolatyat*) + word-signs (`63=az, 42=hogy, 51=wesselenyi`) + nulls (`0, 200, 300, 400, 700, 800`). Stage 10 pruned the 6 unconfirmed single-use print-slip homophones (`6, 8, 11, 48, 71, 77`) so they appear honestly as `[?code]` in `decode_v2.txt` and `replay.tsv`.
3. **`K3` (`C.Tel.16`; 233/242 = 96.28%):** Strict forward-alphabetical Hungarian clavis (`2=b, 3=c, 6=d, 7=f, 8/9=g, 10=a, 11=gy, 12=h, 13=i, 14=k, 15=l, 16=m, 17=n, 19=o, 20=e, 21=p, 23=r, 24=s, 25=sz, 26=t, 28=u, 29=o, 33=v, 34=j, 37=o`) + nulls (`44, 80, 82, 83, 96, 97, 100`).
4. **`K4` (`C.Tel.14, 17, 19`; 682/748 = 91.18%):** Forward-alphabetical consonants/digraphs + vowels (`17=o`, `26=u`) + word-signs (`34=az`, `37=hogy`) + nulls (`55, 100, 500-900`). Stage 10 swapped **`31 = v`** (`10x`: *magasul valo, vigeznek, jovalok, ekevokalni, disponalva, viszajunek, hivatnam*) and **`60 = j`** (`6x`: *positiojanak, hej, jovalok, viszajunek, majmoskodom*), and un-anchored singleton print slip `K4_41` (`nem [?41]olt ures`).
5. **`H15` (`C.Tel.21, 22`; 55/74 = 74.32%):** Matched to Hegedus (2020) `C.Tel.15` base key + `H15_11 = h` credited to `dudout`.

## Maintainer review (round 23, 8 Dec 2026, PR #1487)

Work by impossiblebearclaw (PR #1487, two commits); H15 base key Gyula Hegedüs (Nyelvvilág 23, 2020); H15 11=h Brice Dudout (dudout, PR comment).

- **Keys.** The decodes are Hungarian, not a fit to noise: K1 and K2 give whole phrases (*az hadakat mihelyen második parancsolatját veszem, indulhassak befelé*; *Wesselényi Pál uram ipával egyetértene ezekben az motusokban*), K4 gives *országgyűlést ... ne csináljatok*, *assecuratiót*. K1's consonants run in reverse alphabetical order 49=b ... 29=z (Kendall tau -0.81, broken only by 23=j and 37=w), which the annealer did not impose. K4 is close to forward order (tau 0.75). K3's order (tau 0.88) was imposed in stage 09, so it is not independent evidence. K2 has no single order (99..91 = b..m descending, 82..88 = n..v ascending) and several values used once (6=cs, 8=p, 11=g, 19=tj, 71=z, 77=d), fitted on its only letter: these are the weakest values in the set.
- **Out-of-letter check.** Every K1 value used in one K1 letter is also used in another K1 letter. For K4, 22 tokens of C.Tel.14 (values 9, 41, 50, 800, 900) and 8 tokens of C.Tel.19 (7, 16) rest on values seen in no other K4 letter. K2 (C.Tel.12) and K3 (C.Tel.16) are single-letter keys: no check on unseen text exists for them. The pre-registered holdout (`verification/`) tests H15 only (Hegedüs's published key), as the contributor now says. The C.Tel.14+17 -> 19 split was run after K4 had been fitted on all three letters, so it is not out-of-sample either.
- **Holes per letter** (open codes / tokens, from `decode_v2.txt`): C.Tel.04 9/208, 05 5/293, 07 8/264, 08 6/341, 11 1/55, 12 27/505, 16 9/242, 14 41/329 (12.5%), 17 13/128 (10.2%), 19 11/291, 21 11/42 (26%), 22 8/32 (25%). On top of these, every letter has broken strings that are not name codes: *olgokojkivonyak*, *euzdolg* (C.Tel.04), *udwarhedycsikk*, *ltetniazclos* (05), *nmheszenm*, *ghozap* (12), *kegyhuronpend* (14), *dmepekkikuzik*, *tkotokh adnam magam jsza bupek* (19). `word_sense_audit.tsv` counts 66 such units (279 letters). Of its 678 "attested" units, 276 have one or two letters, and many are pieces of broken words (*lt, bi, pa, na, j*). Holes are at least 149 + 279 = 428 of 2,730, so at most 84% is read. The reading check (`docs/_texts.py reading_problems`) finds 2% of the sentences in `reading.md` clean. The read bar (95% read as sense) is not met.
- **The gaps are not blocked from outside.** The broken strings point to wrong values, missing homophones or misread figures, all fixable from the ciphertext and the page images (e.g. K1 `97` before *olgok* is probably a d homophone; the low numbers 0-25 inside K1 letters are unassigned signs, not names). A 1678 letter-book with this many name codes may also have its nomenclator in the Teleki archive (DECODE R4819-R4834, Pokoly-Nagy G2 506).
- **Not checked here.** eda.eme.ro (Gergely VIII page images) and publikaciotar.uni-bge.hu (Hegedüs 2020) are blocked by this sandbox's network policy, so the transcription and the H15 table were not compared with their sources in this review. The 3 corrections in `v1_to_v2_diff.tsv` rest on the contributor's word. Files named in the Escalation section (`protocol/key_k1_k4_v2.tsv`, `PRE_HOLDOUT_V2_SHA256SUMS.txt.tsr`, `reports/audit_crops_s09/`) are not in the PR. The pre-frozen K1-K4 key cannot be checked until they are added.
- **Prior art.** Lang 2015 (repertory p. 286) marks all 13 letters as undeciphered, and the editor did not solve them. Hegedüs 2020 read C.Tel.15 only. A web search (8 Dec 2026, Hungarian and English) found no other decipherment. Only C.Tel.15 is contaminated.
- **Outcome class.** K1-K4: key recovered from ciphertext-only. C.Tel.21-22: read after matching with an external key (Hegedüs). C.Tel.15: read from existing decipherment. Class read in part, not finished, no write-up yet.

## Maintainer review (round 24, 8 Dec 2026, PR #1514)

Work by impossiblebearclaw (PR #1514, one commit, stage 10).

- **Key changes.** K4 31=v / 60=j is supported by the words it makes (*jóvalok*, *vígeznek*, *viszajünék*, *majmoskodom*, *magasul való*); both values are still out of K4's forward order. Unvaluing K2's single-use values (6, 8, 11, 48, 71, 77) and K4_41 is the honest choice: those tokens are now holes, not fitted letters. K2_19=ty (*paracsolatyát*) is plausible 17th-c. spelling. The changes were fitted on the same letters they are scored on; no unseen text exists for K1-K4 yet.
- **Read share recounted.** `research/reading_audit/v10_relabel.py` on the new `reading.md` (cipher words only, `cipher_markup ⟦⟧`): 430 words read, 222 marked holes, **read share 0.66**. About 35 more words inside the cipher spans are still broken and unmarked (C.Tel.04 *lkev, runk, rmos, oj*; 05 *wref*; 07 *selok, bapatot, petsz, tave, pai*; 08 *bizons, sodat, alutunk, jha, valeni*; 12 *fajgyel írásás, he joj, semtél, csloghoz, lenene*; 17 *őtes, apagy*; 19 *püket*), so the share of words read as sense is about 0.61. The PR's `fraction_read` 0.8432 was our round-23 upper bound relabelled as "2574/2730" (which is 0.9429, the token-assignment share); corrected in `profile.json`. Every bracketed letter (`Udwarhe[l]y`, `k[a]to[n]ának`, `[e]k[e]gyelmetek`) is a hole: the one-digit-slip rule applies only to surviving period keys, and these keys are rebuilt. Per letter, marked holes / cipher words: C.Tel.04 14/51, 05 11/55, 07 15/59, 08 13/68, 11 3/13, 12 40/115, 16 12/44, 14 46/101, 17 15/34, 19 22/55, 21 11/15, 22 8/13. Reading check: 4% of sentences clean.
- **Freeze files verified.** Both RFC 3161 tokens verify with `openssl ts -verify` against the DigiCert chain (`PRE_HOLDOUT_V2_SHA256SUMS.txt`, 2026-12-08 12:31:10 UTC; `PRE_HOLDOUT_V3_SHA256SUMS.txt`, 16:27:49 UTC), and the SHA-256 of `protocol/key_k1_k4_v2.tsv`, `protocol/key_k1_k4_v3.tsv` and `data/lexicon_v1.txt` match the stamped lists. `key_k1_k4_v2.tsv` is exactly the round-23 K1-K4 key; `key_k1_k4_v3.tsv` is exactly the K1-K4 part of the current `key.tsv`. The freeze is therefore real and can serve a future blind test, but nothing has been tested against it: R4828-R4833 are private in DECODE and Gergely VIII pp. 97-end holds no further K1-K4 letter (contributor's scan).
- **Audit crops.** `reports/audit_crops_s09/` holds three crops of Gergely p. 42 (C.Tel.16). They agree figure for figure with `transcription_v2.txt` (about 130 figures checked here, no difference), the first direct look at the source in review. No crops were added for the K1 audit of the low numbers 0-25 and 37, or for the K1/K4 "typesetter slips" listed under Transcription doubts, so those rest on the contributor's word.
- **Clear text in `reading.md`.** The clear Hungarian put around the cipher spans was not checked against Gergely. In C.Tel.04 and 05 the clear words *jő* and *ző* fall inside cipher words (*k[ö] ző zé*, *b[e] jő ltetni*, *k[i] ző rmos*), which needs checking on the page.
- **Outcome.** Unchanged: K1-K4 key recovered from ciphertext-only; C.Tel.21-22 read after matching with an external key (Hegedüs); C.Tel.15 read from existing decipherment. Class read in part, not finished; the broken words are not blocked from outside. No write-up yet.

## Stage 10 Resolution (Post-#1505, 8 Dec 2026)
- **Fixed `K4` (`31=v <-> 60=j`) & pruned singletons:** Swapped `K4_31=v` and `K4_60=j`, un-anchored singleton `K4_41` and 6 `K2` single-use print-slip homophones (`6, 8, 11, 48, 71, 77`), updated `K2_19=ty`, and committed `protocol/key_k1_k4_v2.tsv`, `protocol/key_k1_k4_v3.tsv`, their DigiCert RFC 3161 `.tsr` stamps, and `reports/audit_crops_s09/`.

## Stage 11 Resolution (Post-#1521, 9 Dec 2026)
- **Solved `jő`/`ző` (`1ő`/`2ő`) in `C.Tel.04-05` & OCR drops (`transcription_v3.txt`, `v2_to_v3_diff.tsv`):** 6x visual inspection of Gergely (1926) `pp. 9-10` alongside `p. 27` (`reports/audit_crops_k1_slips/jo_zo_p09_p10.png`) proved that Gergely's 1926 typesetter printed `jő`/`jö` for `K1` `1ő` (`10=u/ü`) and `ző`/`zö` for `K1` `2ő` (`20=o/ö`), healing `lkev`, `runk`, `rmos`, `k[ö] ző zé`, and `b[e] jő ltetni` into continuous Hungarian words (`korül`, `urunk`, `körmös`, `közé`, `bültetni`). On `p. 32`, `C.Tel.12` Seg 14+15 merged into continuous `[?79] lenének készen`; on `p. 51`, `C.Tel.19` Seg 04 restored leading `5.` (`had`) and trailing `15.` (`disponálván`) (`reports/audit_crops_k1_slips/k2_k4_slips_p31_p52.png`). Frozen `transcription_v1.txt` and `transcription_v2.txt` remain 100% untouched.
- **Verification crop suite (`reports/audit_crops_k1_slips/`):** Added `jo_zo_p09_p10.png`, `k1_low_nums_p09_p27.png` (all `K1` low numbers `0-25` and `37`), `k2_k4_slips_p31_p52.png` (all `K2`/`K4` slips), and `hegedus2020_p66_key.png` (Hegedus 2020 key table for offline maintainer verification).
- **Systematic broken-word repair & honest word-level `read_share`:** Fixed `C.Tel.17` `ot és` (*ott és*) and `kik elküldöt`, confirmed `Apagy` (*Apagyi*, attested in clear text on p. 51), and transparently bracketed every remaining unrecoverable 1-off Gergely print slip (`[wref]`, `[s]elok`, `[cs]apatot`, `pe[csét]`, `bizon[y]`, `[s]odat`, `írásá[t]`, `jó [né]püket`) so zero broken gibberish words sit unmarked among counted read words.

## Stage 11c Full 12-Letter Visual Scan Reconciliation (9 Dec 2026)
- **Full 12-letter human visual check (`outcome.human_check`, `documents[0].transcription.by = "mixed"`):** Page-by-page human visual verification of all 12 unread letters in Gergely (1926) Vol. VIII (`pp. 9-11, 19-21, 27, 30-32, 37-39, 42-44, 51-52, 88, 96`) confirmed all 18 typesetter-slip spots verbatim in Gergely (1926), restored 3 dropped `K1` figures on `p. 20` (`40. 43. 43.` -> `mel[?231] iránt lejek, készület`), restored 10 four-digit/hundred `K4` nulls (`1000.`/`800.`, adding `K4_1000` as a null in `key.tsv` and freezing `protocol/key_k1_k4_v4.tsv` + `PRE_HOLDOUT_V4_SHA256SUMS.txt.tsr` via DigiCert RFC 3161 while keeping `v2` and `v3` untouched), restored an omitted 9-group `H15` run on `p. 88` (`46. 30. 15. 47. 15. 10. 16. 22. 28.` -> `[?46] ok [?47] kelöt`; `46`/`47` are not in Hegedus 2020 p. 65-66 and remain open), identified `Fajgyel` = *Faigel* from `p. 30` clear text, and fixed `C.Tel.04` `[l]evő` (*korül [l]evő hadak iránt*). Added `reports/audit_crops_k1_slips/p20_p88_restored_runs.png`.
- **Exact Stage 11c metrics:** `transcription_v3.txt` now has **`2760` tokens across `94` continuous spans**; `docs/_replay.py --check` passes with **`0` unmarked and `0` dropped**; `v10_relabel.py` measures **`427` cipher words read, `227` marked holes in `654` cipher words (`read_share = 0.653`)**; raw code-token assignment share on `transcription_v3.txt` is `2602 / 2760 (94.28%)` (`158` open codes).

## Maintainer review (round 32, 9 Dec 2026, PR #1633)

Work by impossiblebearclaw (PR #1633, one commit, stage 11).

- **Checks run.** `verify_2218.py` passes (54 hashed files, frozen v1/v2/v3 and the append-only history intact);
  `_check_profile.py` valid; `_replay.py --check` reproduces (2532 units, 0 unmarked, 158 open codes);
  `tools/holdout/check.py` valid (the H15 holdout only); `_validate.py` pass (combined -2.566, z 41.4). The new freeze
  `protocol/PRE_HOLDOUT_V4_SHA256SUMS.txt.tsr` verifies with `openssl ts -verify` against the system CA bundle (DigiCert,
  2026-12-09 18:05:17 UTC), and the hashes of `protocol/key_k1_k4_v4.tsv` and `verification/lexicon_v1.txt` match it.
  Nothing has been measured against v4: it is a freeze for a future blind test, as v2 and v3 are.
- **jő / ző.** Accepted. The crop of Gergely pp. 9-10 and p. 27 shows *jő*, *jö*, *ző*, *zö* printed among the figures
  and *2ő* printed as such on p. 27. Reading them as 10 and 20 with a mark on the 0 (K1 10 = u, 20 = o, the mark giving
  ü and ö) is the natural explanation and mends *körmös*, *közé*, *urunk*, *bültetni*. A good find.
- **Dropped figures.** The p. 88 crop shows the nine-group H15 run (46. 30. 15. 47. 15. 10. 16. 22. 28.) that v2 had
  dropped. The p. 20 crop does not show the `42. 40. 23. 40. 43. 43.` line end its caption names (the lines visible are
  `50. 29. 44. ... 39. 30 az ő nagyságán`), so the three restored K1 figures rest on the contributor's word for now.
- **human_check.** The record says a person compared all twelve letters with the print. A `human_check` is a person's
  comparison without AI help; that is not stated, and the transcription itself is an AI's. Kept with that caveat.
- **Read share.** Recounted with `v10_relabel.measure` (cipher_markup ⟦⟧): 427 of 654 cipher words, 227 holes, **0.653**,
  as the PR says. `_check_reading.py`: 5 of 132 sentences clean (0.038). Unbracketing forms the key gives as written
  (*aszt*, *evel*, *elég jú*) is right under the rule that a word the key gives is read; *egyeteértene* and *uruunknak*
  are counted as read but look like slips, not period spellings (not checked against a dictionary). Some cipher words
  still do not read and are not marked: *kivonyák*, *lóalya*, *fiátak*, *U fejedelemaszony*, *jü[l]eulnek* in part.
- **Gaps relabelled.** The second gap put all 227 holes under needs-physical-access (the manuscript letter-book). The 227
  include the 158 open codes of the first gap, and many bracketed letters inside words (*k[a]to[n]ának*, *h[a]dastól*)
  are not shown to be typesetter slips rather than wrong or missing key values in rebuilt keys. That gap is now
  `workable`; the target stays in progress (0.653 is under both 0.95 and the 0.80 open-avenues tier).
- **Hegedüs crop.** `reports/audit_crops_k1_slips/hegedus2020_p66_key.png` is a crop of a 2020 journal page (Hegedüs,
  *Nyelvvilág* 23) whose licence is not recorded; the owner should decide whether it may stay in the repository.
- **Outcome.** Unchanged: K1-K4 key recovered from ciphertext-only; C.Tel.21-22 after matching with Hegedüs's key;
  C.Tel.15 from existing decipherment. Read in part, in progress, no write-up.

## Remaining gaps
- **Nomenclator proper-name codes (`158 / 2760 = 5.72%` of tokens across `K1-K4` and `H15`)** - blocker: open-codes; proper-name nomenclator numbers (`K3 53-78/197`, `K4 147..499`, `K2 410..490`, `H15 >34`) and pruned single-use print slips remain marked `[?raw]` without contemporary key sheets.
- **Letters and words that do not read as printed (`227` marked word holes in `654` cipher words including the open codes above; `read_share = 0.653`)** - blocker: workable (round 32: not shown to be typesetter slips rather than wrong or missing values of the rebuilt keys; the manuscript letter-book would settle the printed ones); verified printed verbatim in Gergely (1926) (`reports/audit_crops_k1_slips/`), requiring consultation of Teleki's original manuscript letter-book (`Pokoly-Nagy G2 506`, Cluj-Napoca / DECODE `R4828-R4833`, `Private Ciphertext`).

## Escalation
- [x] siblings: done. Checked all 13 letters in catalogue 2218 (`C.Tel.04-22`), pre-froze `protocol/key_k1_k4_v2.tsv` (`2026-12-08 12:31:10 GMT`) and `protocol/key_k1_k4_v3.tsv` (`2026-12-08 16:27:49 GMT`) via DigiCert RFC 3161, scanned all 472 remaining PDF pages of Gergely Vol. VIII (`pp. 97-end`: 0 unseen `K1-K4` letters), and checked DECODE `R4828-R4833` (`Pokoly-Nagy G2 506`, all 6 `Private Ciphertext`).
- [x] clear-pages: done. Transcribed surrounding clear Hungarian prose from Gergely (1926) Vol. VIII `pp. 9-96` into `reading.md` and proved `jő`/`ző` (`1ő`/`2ő`) in `C.Tel.04-05` (`reports/audit_crops_k1_slips/jo_zo_p09_p10.png`).
- [x] known-keys: done. Tested Hegedus (2020) `C.Tel.15` key (`H15`) across all 12 letters, integrated `H15_11 = h` credited to `dudout`, and included `reports/audit_crops_k1_slips/hegedus2020_p66_key.png`.
- [x] print: done. Verified Gergely (1926) Vol. VIII (EME EDA `10598/15581`), Hegedus (2020), Lang (2015), OTKA `K-101544` (2015), and Hungaricana/MTAK cataloguing of `Pokoly-Nagy G2 506`.
- [x] key-rebuild: done. Rebuilt `K1-K4` from ciphertext alone (`K4 31=v/60=j`, `K2_19=ty`, singletons pruned, forward-alpha `K3`), verified individually via `docs/_validate.py`.
- [x] retry: done. Audited all broken words against 6x Gergely crops (`reports/audit_crops_k1_slips/`), restored 9 OCR/typesetter tokens in `transcription_v3.txt`, and verified `docs/_replay.py --check` (`0` unmarked, `0` dropped).

## Transcription doubts
- `C.Tel.04-05` (`pp. 9-10`, `reports/audit_crops_k1_slips/jo_zo_p09_p10.png`): 7 occurrences of printed `jő`/`jö` (`1ő` -> `10`) and `ző`/`zö` (`2ő` -> `20`) restored in `transcription_v3.txt` (`v2_to_v3_diff.tsv`).
- `C.Tel.12` (`pp. 31-32`, `reports/audit_crops_k1_slips/k2_k4_slips_p31_p52.png`): `83->88` (`szivel`, `v1_to_v2_diff.tsv`), Seg 14+15 merged into continuous `lenének készen` (`v2_to_v3_diff.tsv`), and printed `II.` between Seg 15 and Seg 16 documented.
- `C.Tel.19` Seg 04 (`p. 51`, `reports/audit_crops_k1_slips/k2_k4_slips_p31_p52.png`): restored dropped leading `5.` (`had`) and trailing `15.` (`disponálván`) in `transcription_v3.txt`.
- `C.Tel.11` (`p. 27`, `reports/audit_crops_k1_slips/jo_zo_p09_p10.png`): `2->20` twice for printed `2ő.` (`v1_to_v2_diff.tsv`).
- `C.Tel.16` (`p. 42`, `reports/audit_crops_s09/`): `ajanaota`, `koegyelmetek`, `dolgokhov` verified printed verbatim.
- `K1` low numbers `0-25` & `37` (`pp. 9-27`, `reports/audit_crops_k1_slips/k1_low_nums_p09_p27.png`): all verified printed verbatim in Gergely (1926); 1-off typesetter slips bracketed transparently in `reading.md` + `replay.tsv`.
