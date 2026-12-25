# Notes — `torstenson1645` (Riksarkivet `R0001382`, June–July 1645: Torstenson, Erskein, George I & Sigismund Rákóczi, and the Secret Franco–Transylvanian Treaty)

## Target and provenance
- **Archive:** Stockholm, Riksarkivet, *Skrivelser till Kristina och förmyndarregeringen för henne*, `SE/RA/1133/1133.08/~/17` (`1645`, image series `R0001382`), uncatalogued in Cyphersolver (`0` matches in `catalogue.json` and `targets/` as of 14 Dec 2026).
- **Documents worked (all 5 enclosures share the exact same `1..115` homophonic key — 6,358 bare cipher tokens across 11 pages in both German and Latin):**
  1. `bil26_torstenson_084R_holdout` (`R0001382_00084R`, enclosure `Bil. N:o 26`, dated *"Signatum im Feldlager vor Brünn den 10 Julij Ao. 1645"*): **Held-out German test v1** (`464` bare groups; zero glosses).
  2. `bil26_torstenson_083R_084L` (`R0001382_00083R–00084L`, enclosure `Bil. N:o 26`, 10 July 1645): Opening pages of Field Marshal Lennart Torstenson's memorandum to Prince George I Rákóczi (`910` bare training groups; zero glosses).
  3. `bil15_erskein_063L` & `bil15_erskein_063R` (`R0001382_00063L–00063R`, enclosure `Bil. N:o 15`, signed *"Alexander Ersken, Datum Im Siebenbürgischen Lager bey Drnfa [Tyrnau] den 2 Julij 1645"* on `00064R`): Alexander Erskein's secret field report to Torstenson (`442 + 492 = 934` bare training groups; zero glosses on `063L–063R`; three faint pencil-glossed words on `00057R` were not used in the blind solve).
  4. `bil05_treaty_035` & `bil05_treaty_037` (`R0001382_00035L–R` & `00037L–R`, enclosure `Bil. N:o 5`, 1645): Secret **Franco–Transylvanian treaty** in Latin (`1,236 + 1,284 = 2,520` bare tokens; zero glosses) — Articles I–III (French protection, renunciation of claims to Hungary/Transylvania, 20,000 imperial thalers/year exile pension jointly with the Queen and Crown of Sweden) and later articles on post-war security against the House of Austria, neighbouring realms, and annual joint campaigns.
  5. `bil23_sigismund_079R_holdout` (`R0001382_00079R`, enclosure `Bil. N:o 23`, July 1645): **Second held-out Latin test v2** — Prince Sigismund Rákóczi's bare Latin memorandum to Torstenson complaining that Queen Christina's solemn ratification diploma has still not arrived and requesting **1,500 infantry and 600 cavalry** to send toward Košice (`Cassovia`) (`383` bare tokens; zero glosses).
  6. `bil29_30_holic_086R_088R` (`R0001382_00086R` & `00088R`, enclosures `Bil. N:o 29` dated *"Holíč die 28 Julij 1645"* on `00088L` and `Bil. N:o 30`): Prince George I Rákóczi's Latin dispatch from Holíč (`472` tokens) questioning the prolonged siege of Brno and demanding repayment of **36,000 imperial thalers** disbursed for the Ottoman Porte (`Portae 800^is`), paired with Torstenson's German reply (`675` tokens) defending his conduct and addressing the **36 thousand thalers of `Consensgelder`**.

## Cipher structure
- **System:** `23 × 5 = 115` homophonic substitution table (`1..115`) used seamlessly for **both German and Latin**, supplemented by 3- and 4-digit nomenclator codes and optional nulls.
- **Key recovery:** **111 of 115 codes (`96.5%`) recovered** — all **20 common letters** (`a, b, c, d, e, f, g, h, i, l, m, n, o, p, q, r, s, t, u, z`) are **5/5 complete (`100` codes)**, plus `j (1)`, `k (4)`, `x (3)`, `y (3)`. Only **4 rare codes** remain unseen in `1..115`: `3, 5, 49, 103`.
- **Symmetry:** Mirrored odd/even low–high pairing across `1..115` (e.g., `a`: `7, 9, 111, 113, 115`; `z`: `6, 8, 10, 112, 114`; `b`: `2, 19, 101, 105, 107`; `c`: `4, 17, 106, 108, 110`; `d`: `12, 29, 91, 93, 95`; `e`: `14, 27, 96, 98, 100`; `f`: `22, 34, 81, 83, 85`; `g`: `24, 37, 86, 88, 90`; `h`: `32, 39, 71, 73, 75`; `i`: `44, 47, 76, 78, 80`; `p`: `46, 48, 50, 77, 79`; `q`: `31, 35, 38, 72, 74`).
- **Doubled-`u` convention (`w = uu`):** German `w` is systematically enciphered as two `u`-homophones (`11, 15, 28, 92, 94`), e.g. `uuarumb`, `uuas`, `Schuueden`, `uueitleufftige`.
- **Inline plain numerals:** `100̄` (overbarred `100` on `084L` = *100 tausendt reichsthaler*), `1500` and `600` (`079R` = *1500 pedites*, *600 equites*), and `36` (`088R_L27` = *die 36 tausendt Rthaler Consensgelder*, matching *triginta sex millium imperialium* on `086R`).
- **Nulls (document-dependent):**
  - German dispatches `083R–084R` and `063L–063R` use **no nulls**.
  - Latin chancery copies (`035`, `037`, `079R`) insert **word-dividing numeric nulls** from `116..178` and `277..299` (plus 12 single-occurrence 4-digit fillers on `035`: `3569, 3805, 4615, 5206, 5511, 5810, 5969, 6021, 6112, 6401, 6612, 7006`).
  - Holíč correspondence (`086R`, `088R`) inserts **phrase-dividing lowercase letter strings** (`z b m o`, `c b r p y o c`, `v y ff g r m m i` on `086R`; `m b c d a r`, `f r a b e t oc r`, `p c r t a`, `f a c l t u r`, `a f r z t r u b`, `p d r u c a ff m b c s a d r`, `t c a b`, `c d r p r t ff a m e a`, `r c w a b` on `088R`).
- **Nomenclator codes confirmed by several contexts** (209 and 6300 occur only in the treaty, 035 and 037; 220 in the treaty and 063R; 8500 in the transcribed treaty page 035, and on the untranscribed 087R/088L):
  - `209 = Austria` (`035L` `ab [209]cis`, `037L` `a domo [209]ca`, `037R` `ut [209]am`).
  - `220 = Suecia` (`063R L11` *Schweden*, `035R L30` `regina [8500]que [220]e`, corroborated by `087R`/`088L` `8500^ae 220^ae`).
  - `6300 = Hungaria` (`035L/R` & `037L/R`, 6/6 contexts: `Hungariae`, `in Hungaria`, `Hungariam`).
  - `8500 = Corona` (`035R L30` `regina [8500]que [220]e` = *Regina Coronaque Sueciae*, corroborated by `8500^ae 220^ae` = *Coronae Sueciae* on `087R` and `088L`).
  - Context-only proposals (left as `[nn]` in mechanical decryptions): `219` (*Fürst Rákóczi*, 4× on `063R`), `900` (*Frankreich / Gallus*, 1× on `063R`), `800` (*Ottoman/Turkish Porte*, `Portae 800^is` on `086R`).
- **Treaty scribal variant `140 = e`:** On `00035L–00035R` only, the scribe writes crisp `140` nine times in positions requiring `e` (`libertat[140]s`, `r[140]stituantur`, `immunitat[140]s`, `adhaer[140]ntibus`, `temp[140]stiue`, `[140]t`, `r[140]gna`, `hab[140]bit`, `foed[140]re`) — visually confirmed on `00035L_bot.png` as an apparent scribal blend of `14 = e` and `100 = e`.

## Method & blind solve (zero-anchor Class A)
- A pure zero-anchor simulated-annealing solver (`40` restarts × `2M` steps, 17th-century German 3-gram + 4-gram model `de17-26-n4.npz` with KL letter-frequency penalty) was run strictly on the `1,838` bare `1..115` training tokens (`083R–084L` and `063L/R`), with **zero anchors** and **zero access to `084R`, `079R`, or `00057R`**.
- On restart 0 alone (35 s), the blind solver broke directly into continuous 17th-century German (`bpt = 3.0428`), independently recovering **20/22 letters (91%)** of the three pencil-glossed words on `00057R` (`dieser` 6/6, `gesandter` 9/9, `uwarumb` 5/7).
- Polishing 16 low/mid-frequency homophones strictly on the training corpus yielded the **102-code frozen key (`verification/key_v1.tsv`)**.
- Applying `key_v1.tsv` + `35=q` directly to the Latin treaty (`035`, `037`) immediately revealed continuous Latin and attested 8 additional rare codes (`16=x, 20=x, 31=q, 38=q, 48=p, 72=q, 74=q, 104=y`), word-dividing nulls, and `209/220/6300`, yielding the **111-code frozen key (`verification_079R/key_v2.tsv`)** — still with zero access to held-out Latin page `079R`.

## Two independent pre-registered DigiCert RFC 3161 holdouts

### 1. German holdout (`verification/` — `R0001382_00084R`, 464 groups)
- Frozen with `tools/holdout/freeze.py`, stamped with **DigiCert RFC 3161** (`MANIFEST_v1.sha256.tsr`, `2026-12-14T16:03:11Z`), committed & pushed (`08ace134626`) before `measure.py` ran (`16:03:37Z`) against `../../chemnitz1631/verification/de_lexicon.txt`.
- **Result (`verification/RESULT_v1.json`):** `lex = 0.8082` vs 200 shuffled-key controls (mean `0.1062`, SD `0.0300`, best `0.1853`, **`0/200`**, **`z = +23.38`**, `p_empirical = 0.005`, bar `0.55`) → **`VALIDATED`**.

### 2. Latin holdout (`verification_079R/` — `R0001382_00079R`, 383 groups)
- Dual blind AI transcription (`transcription_079R_pass1.txt` vs `_pass2.txt`) achieved **`383/383 = 100.00%` exact agreement (`0` diffs)**.
- Frozen with `verification_079R/key_v2.tsv`, `holdout_079R.txt`, `PROTOCOL_v2.json`, and `../../carpi1515/verification/r1_2026-11-28/lex_latin.txt`, stamped with **DigiCert RFC 3161** (`MANIFEST_v2.sha256.tsr`, `2026-12-14T16:20:15Z`), committed & pushed (`74ec7a89651`) before `measure.py` ran (`16:20:31Z`).
- **Result (`verification_079R/RESULT_v2.json`):** `lex = 0.6324` vs 200 shuffled-key controls (mean `0.0388`, SD `0.0249`, best `0.1108`, **`0/200`**, **`z = +23.86`**, `p_empirical = 0.005`, bar `0.55`) → **`VALIDATED`**.
- **RFC 3161 scope:** Both timestamps prove that each manifest, blind holdout transcription, and frozen key existed unchanged prior to `measure.py` execution (`16:03:11Z < 16:03:37Z` and `16:20:15Z < 16:20:31Z`), not independent human sign verification.

## Transcription doubts
All transcriptions were made by AI language-model readers viewing full-resolution Riksarkivet IIIF scans (`1.9–2.7 MB` per spread); **no human palaeographer has checked the signs**.
- `084R` `H14` tok 10 (`54` vs `51?`) — read: `51` (straight `1` with no crossbar; decodes to *vom*); checked: image, decode.
- `084R` `H20` tok 14 (`G` vs `67?`) — read: `67` (cursive open `6` sweeping into `7`; decodes to *neher*); checked: image, decode.
- `079R` `H08` tok 1 (`31` in `qactenus` for *hactenus*) — read: `31` (1645 clerk wrote `31=q` for adjacent `32=h`; 383/383 = 100.00% dual blind agreement); checked: image, decode.
- `079R` `H12` tok 3 (`107` in `iubta` for *iuxta*) — read: `107` (1645 clerk wrote `107=b` for `109=x`); checked: image, decode.
- `079R` `H15` tok 4 (`91` in `bend` for *bene*) — read: `91` (1645 clerk wrote `91=d` for `96=e`); checked: image, decode.
- `083R` `P83R_L04` (`30?`), `084L` `P84L_L03` (`47?`), `P84L_L16` (`78?`), `063L` `P63L_L13` (`27?`, `11?`), `P63L_L18` (`57?`), `063R` `P63R_L14` (`53?`) — read: as transcribed (blotted/overwritten single-pass AI digits; `P63L_L13 27?` reads `e` where `u` is expected); checked: image, decode.
- `035L–035R` `140` (9× on `035` only, in *libertates*, *restituantur*, *immunitates*, *adhaerentibus*, *tempestive*, *et*, *regna*, *habebit*, *foedere*) — read: `140` (visually confirmed crisp `140` on `00035L_bot.png`, scribal blend of `14=e` and `100=e`); checked: image, decode.
- `086R` `P86R_L08` (`61?` in `omittikus` for *omittimus*), `P86R_L16` (`57` in `quolodo` for *quomodo*), `P86R_L17` (`107` in `se ebcuset` for *se excuset*), `P86R_L18` (`26` in `td` for *Id*) — read: kept verbatim in `transcription_086R_088R.txt`, zoomed crops indicate `51 (m)`, `51/52 (m)`, `109 (x)`, `76 (i)` respectively; checked: image, decode.
- `088R` `P88R_L13` (`106` in `bleicen`), `P88R_L16` (`32` in `anregunh`), `P88R_L17` (`82` in `uerhorfe`), `P88R_L19` (`87` in `gebusendt`), `P88R_L22` (`98` in `eienotturfft`), `P88R_L30` (`58.97` in `amth`) — read: kept verbatim in `transcription_086R_088R.txt`, likely clerk slips for *bleiben*, *anregung*, *verhoffe*, *gebürendt*, *die notturfft*, *auch*; checked: image, decode.

## Remaining gaps
- Two unseen codes in `1..115` (`49`, `103`; `k` and `x` proposed) - blocker: open-codes. `3` = x, `5` = y and `102` = y (not j) are proposed from the pages read on 24 December 2026 (`key_additions_2026-12-24.tsv`) and are not in `key.tsv`.
- Name codes read from context: `219` France or the French envoy, `900` Prince Rákóczi (once), `200` the King of France, `273` d'Avaugour; `800` the Turk or the Porte (five places); `4300` open - blocker: too-short; few occurrences each. Until 24 December 2026 `219` and `900` were taken the other way round.
- Prior art in print (Sándor Szilágyi, *Actes et documents pour servir à l'histoire de l'alliance de George Rákóczy...*, Budapest 1874, p. 319 — referenced by a 19th-century pencil note on `R0001382_00065`) - blocker: workable; searched on 24 December 2026 in its machine-read text (MEK 08524): none of the four new texts was found, but two letters of Croissy with cipher in this key and the instruction behind Bil. N:o 23 (no. CLVIII) are printed there. The treaty is printed there, pp. 254–263 and 288–289 (issue #3689). The other texts of 14 December 2026 were not searched for one by one, and other editions were not searched.
- Human palaeographic verification of the signs - blocker: workable; all transcriptions are AI-reader passes from Riksarkivet IIIF scans (with dual blind AI agreement `99.57%` on `084R` and `100.00%` on `079R`).

## Escalation
- [x] siblings: All 5 enclosures (`Bil. N:o 5` treaty `035/037`, `Bil. N:o 15` Erskein `063L/R`, `Bil. N:o 23` Sigismund `079R`, `Bil. N:o 26` Torstenson `083R–084R`, `Bil. N:o 29–30` Holíč `086R`/`088R`) proven to share the exact same `1..115` homophonic key across German and Latin, with two independent DigiCert RFC 3161 holdouts (`084R z = +23.38`, `079R z = +23.86`).
- [x] clear-pages: Cleartext headers, dates, and framing on `00003`, `00035`, `00057`, `00063–00064`, `00079`, `00083–00084`, `00086–00088` read to establish dates, senders, and historical continuity; pencil glosses on `00057R` (3 words) were NOT used in the blind solve.
- [x] known-keys: Checked against `targets/rakoczi1644` (`R0003533`, different system) and `targets/transylvania1645` (different system).
- [x] print: Sándor Szilágyi (1874), *Actes et documents* (Budapest, MHH Diplomataria XXI), referenced on `R0001382_00065` ("sid. 319"), searched on 24 December 2026 in its machine-read text (last section); the texts of 14 December were not searched for one by one.
- [x] key-rebuild: Zero-anchor blind simulated annealing (`de17` 4-gram) recovered the `1..115` homophonic table directly from ciphertext only; Latin treaty `035/037` extended coverage to `111/115` (`96.5%`) and revealed word-dividing nulls and nomenclator codes `209/220/6300/8500`.
- [ ] retry: continuation pages `057R–060R`, `064L`, `080L–080R` and `087L–088L` read with the unchanged key on 24 December 2026; the treaty articles on `036` and `038–041` read on 24 December 2026 (issue #3689, last section).

## Further enclosures in the same key, 24 December 2026

Work by KubaFracek (Jakub Frackiewicz) with Claude (Anthropic) through Claude Code. It rests on kvant's key and readings above. `key.tsv`, the earlier files and all earlier figures are unchanged; where something above is now out of date, it is said here.

### What was added

| Enclosure | Images | Cipher signs | Files |
|---|---|---|---|
| Bil. 15, Erskein, 1 July 1645, German, whole letter | 57R–61L | 885 | `*_057R_060R.txt`, `reading_057R_061L_erskein_bil15.md` |
| Bil. 16, Erskein, 2 July 1645, German, one page | 64L | 669 | `*_064L.txt`, `reading_064L_erskein_bil16.md` |
| Bil. 23, Sigismund Rákóczi, Latin, rest of the text | 80L–80R | 1,102 | `*_080L_080R.txt`, `reading_080L_080R_sigismund_bil23.md` |
| Bil. 29, George I Rákóczi, 28 July 1645, Latin, rest of the letter | 87L–88L | 1,718 and 137 null letters | `*_087L_088L.txt`, `reading_087L_088L_holic_bil29.md` |

Each has an English translation. Words other than bare codes and numerals: 689 sure, 13 probable, 1 unread (lists in `verification_kubafracek/words_bil*.txt`, counted by `check.py`). Sure means sure in the opinion of the AI reader who made them.

### Order of work

1. The signs were transcribed from the scans and hashed before each group was decoded. This is not fully blind. The key values in these notes and in the first 16 lines of `key.tsv`, and the pencil glosses on 57R, had been seen before; and Bil. 23 and 29 were transcribed after Bil. 15 and 16 had been decoded.
2. A second pass by the same reader on other enlargements, one spread or page per group: 058L and 064L 1,018 of 1,019 signs, 080R 444 of 445, 087R 719 of 720 (rows P58L_L11 and P80R_L05 are missing from the second pass). The three differences were settled on the image. All other pages were read once.
3. Decoding by `scripts/decrypt.py` with the unchanged `key.tsv`.
4. The word lists and the proposed values were hashed at 16:23, and Szilágyi was opened at 16:25. The reading and translation files were written out after that, from the word lists.

That order rests on our own record. SHA-256: blind Bil. 15/16 `9f08dfd30435b4185b65d3ff13b6b5a9a29dd9f85d65b073801bb8c23f4c8105`, Bil. 23 `9ddc05e27a1ec2f0598482d37104444692af9d47cb7d715b272d9956f5656691`, Bil. 29 `7441c50b3c965d8ec1725e12da20d70dd8f34066d09047f731d3288801211b1e`; words Bil. 15 `2df08dc0d5cc11a26da371bb4bc6e4685486e153deddd4910e68d60031b90cac`, 16 `4d7b7e38fe220d83c6fba48e86d58af4f724b5e3ec04d97f472c9d3fd7a7a6f1`, 23 `c164e9fd7f20ea9229a5f2275f8fa1d53b9dd9e1f5a4c84832b56bd5b3fe2cde`, 29 `81cbfc2b0d699db8b486b711c476aa2806f257b525cdad6f54fa49f180d4e2d2`; `key_additions_2026-12-24.tsv` `bbb81b5e67709009e92c8f800aa8f828111a361247ac797dc35f22e3f3530d73`.

### Shuffled-key control

`control.py`, 1,000 keys with the same letters dealt at random over the codes; share of letters covered by lexicon words of four letters or more. No threshold was set beforehand.

| Text | `key.tsv` | shuffled mean | shuffled best | as good |
|---|---|---|---|---|
| 057R–060R (German) | 0.841 | 0.063 | 0.145 | 0 |
| 064L (German) | 0.863 | 0.064 | 0.155 | 0 |
| 080L–080R (Latin) | 0.684 | 0.015 | 0.059 | 0 |
| 087L–088L (Latin) | 0.692 | 0.015 | 0.043 | 0 |

### Key

In `key_additions_2026-12-24.tsv`, apart from `key.tsv`:

- **3 = x**, five places on 87L–88L (*iuxta* four times, *auxilio*).
- **102 = y**, not j: *Transylvania* is written with 102 three times and with 104 = y twice; also *Croissy*, *kayser*.
- **800 = the Turk (the Porte)**, now in five places.
- **219 = France or the French side**, not Prince Rákóczi as proposed above. In 64L `Legatus [219]` leaves the Prince a free hand. Then **900**, seen once on 63R, is probably Prince Rákóczi, so in `reading_063_erskein.md` the two names change places.
- Proposed only: 200 = King of France, 273 = d'Avaugour, 5 = y, 49 = k, 103 = x. Open: 4300.

If 102 and 5 are y, 3 and 103 x and 49 k, all 23 letters have exactly five codes. 49 and 103 have still not been seen.

### Corrections to the sections above

- 57R–61L is Bil. N:o 15. The header *Bil. N:o 16* stands on 61R, so 63L, 63R and 64 belong to Bil. N:o 16, not 15.
- The place read *Drnfa [Tyrnau]* on 64R is *Strasa*, the same as on 61L.

### Szilágyi 1874

The volume (MEK 08524) was searched in its machine-read text; a few pages were read as images. That can miss things.

- **The key is confirmed from print.** Szilágyi prints cipher groups with their plaintext from two letters of Croissy to George Rákóczi: 14 January 1645 (p. 232) and 22 May 1645 (pp. 313–314). With the unchanged `key.tsv`, 108 of the 121 letters compared agree. Several of the rest look like the printer's or the editor's slips: he has *suitate praeant* where the groups give *qui tute praeant*, which makes sense. Two damaged strings on p. 313 were left out. So the same key was in use by January 1645, by the French envoy too.
- **Bil. 23 is confirmed in content.** No. CLVIII (pp. 325–328), George Rákóczi's Hungarian instruction to Sigismund of 13 July 1645, has the same points, with 100,000, 37,500, about 39,000, 1,500 and 500. See `reading_080L_080R_sigismund_bil23.md`.
- P. 315 prints the deed on 48,000 imperials for 1,500 foot, agreed with the royal French envoy. This agrees with 219 = France.
- None of the four texts themselves was found there.

### Not done

- The treaty articles on images 38–40 were left; they are read since (next section).
- Other editions of Rákóczi letters, *Rikskansleren Axel Oxenstiernas skrifter* and Chemnitz were not searched, so "not found in print" holds for Szilágyi 1874 only.
- The clear text of 61R–62R and 64R is not transcribed.
- No human palaeographer has checked the signs, and the clear text was read once.

Scripts: `python verification_kubafracek/check.py` and `python verification_kubafracek/control.py 1000`.

## The treaty read to the end, 24 December 2026 (issue #3689)

Jacob Houtrouw, with Claude Opus 5.6, sent images 36 and 38–41 of Bil. N:o 5: Articles IV–VI, the end of IX, X–XVI and two declarations by George I Rákóczi. Ten pages, 295 lines, 5,514 number groups, 756 cipher words. Files: `transcription_036_038_041_treaty.txt`, `decryption_036_038_041_treaty.txt`, `reading_036_038_041_treaty.md`, `translation_036_038_041_treaty_en.md`, `variants_treaty.md`, `key_additions_treaty_2026-12-24.tsv`.

- Read with `key.tsv` unchanged: 748 of 756 words before any clear text was opened (the contributor's record). Counted on the key alone it is 745 (0.985), because three of the 748 were put right from the clear copy. 687 words come straight off the key; 61 rest on a number that is wrong, damaged, missing or one too many, each listed in the reading.
- New code words: 253 February, 259 August, 5900 Germany. A run of twelve months from 252 to 263 is an inference.
- The text was known. A clerk's clear copy lies in the same enclosure (images 42R–48L), and Szilágyi printed the treaty and the two declarations in 1874 (pp. 254–263, 288–289). `variants_treaty.md` gives the differences as the contributor reports them.
- Corrected in the filed files of image 37: P37L_L03 group 19 is 56, not 66 (*bonorum*); the heading on 37L is VII; 37R ends in *ii*, the start of *iisque* on 38L.
- Review: all groups looked up again with `scripts/decrypt.py`. The scans, the clear copy and the print were not opened (the image server was not available).
- 49 is written once (P41L_L12 group 22) where r is needed; taken as a slip, its own value stays open.
