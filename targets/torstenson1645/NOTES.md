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
- Four unseen codes in `1..115` (`3, 5, 49, 103`, belonging to rare letters `k, x, y`) - blocker: open-codes; need additional bare pages (`039`, `058`, `060`, `064`, `087`, `088L`) to attest them.
- Three context-only 3-digit nomenclator codes (`219` on `063R`, `900` on `063R`, `800` on `086R`, proposed from context as *Fürst Rákóczi*, *Frankreich / Gallus*, and *Ottoman/Turkish Porte*) - blocker: too-short; each rests on `1–4` occurrences.
- Remaining bare cipher pages in `R0001382` (`039–041`, `058`, `060`, `064`, `080`, `087L–088L`) - blocker: workable; continuation pages of the same 1645 dossiers in this key, outside the eight documents counted here, left for follow-up (marked not-attempted until 18 Dec 2026).
- Prior art in print (Sándor Szilágyi, *Actes et documents pour servir à l'histoire de l'alliance de George Rákóczy...*, Budapest 1874, p. 319 — referenced by a 19th-century pencil note on `R0001382_00065`) - blocker: workable; the volume is online (MEK 08524, MTAK REAL-EOD 769) but was not opened, so a 19th-century print of part or all of this dossier or its key is not ruled out and was not used here.
- Human palaeographic verification of the signs - blocker: workable; all transcriptions are AI-reader passes from Riksarkivet IIIF scans (with dual blind AI agreement `99.57%` on `084R` and `100.00%` on `079R`).

## Escalation
- [x] siblings: All 5 enclosures (`Bil. N:o 5` treaty `035/037`, `Bil. N:o 15` Erskein `063L/R`, `Bil. N:o 23` Sigismund `079R`, `Bil. N:o 26` Torstenson `083R–084R`, `Bil. N:o 29–30` Holíč `086R`/`088R`) proven to share the exact same `1..115` homophonic key across German and Latin, with two independent DigiCert RFC 3161 holdouts (`084R z = +23.38`, `079R z = +23.86`).
- [x] clear-pages: Cleartext headers, dates, and framing on `00003`, `00035`, `00057`, `00063–00064`, `00079`, `00083–00084`, `00086–00088` read to establish dates, senders, and historical continuity; pencil glosses on `00057R` (3 words) were NOT used in the blind solve.
- [x] known-keys: Checked against `targets/rakoczi1644` (`R0003533`, different system) and `targets/transylvania1645` (different system).
- [ ] print: Sándor Szilágyi (1874), *Actes et documents* (Budapest, MHH Diplomataria XXI), referenced on `R0001382_00065` ("sid. 319"), was not opened.
- [x] key-rebuild: Zero-anchor blind simulated annealing (`de17` 4-gram) recovered the `1..115` homophonic table directly from ciphertext only; Latin treaty `035/037` extended coverage to `111/115` (`96.5%`) and revealed word-dividing nulls and nomenclator codes `209/220/6300/8500`.
- [ ] retry: Remaining continuation pages (`039–041`, `058`, `060`, `064`, `080`, `087L–088L`) left for follow-up.
