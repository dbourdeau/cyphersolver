# Charles XII (Bender) to Magnus Stenbock, 18 June 1712: a Swedish chancery nomenclator with period glosses, checked against the field chancery's register (Riksarkivet A0040373, A0039152)

Status: read in part, open avenues (206 of 218 cipher words/units read strictly on Copy 1 = 94.5%, 12 holes; 203 of 218 = 93.1% excluding the three words using code 493 shortened from `stenbock1713`'s probable `"dragit"` to stem `"drag"` via this letter's register; 207 of 218 = 95.0% with Copy 2 image 246 supplying the clerk's omitted code 99 = bä in *bäst*; 471 of 478 cipher groups mapped = 98.5% by `key_bender1712.tsv`, checked word for word against the field chancery register `A0039152` images 341-342)

Stockholm, Riksarkivet, Ericsbergsarkivet, *Svenska kungliga autografer, kronologiskt*, SE/RA/720266/01/Vol. 282-302/292
(IIIF `https://lbiiif.riksarkivet.se/arkis!A0040373/manifest`, 398 images), images 216-250: cipher letters of Charles XII,
at Bender in Ottoman Moldavia, to Field Marshal Magnus Stenbock about the transport of troops to Pomerania, 1712. Some
sheets carry period interlinear glosses (a decipherment written over the groups), others none. The clear copy of the
letter of 18 June 1712 is in the field chancery's register: Riksregistraturet SE/RA/1112.1/B/657 (1712), IIIF
`https://lbiiif.riksarkivet.se/arkis!A0039152/manifest`, images 341-342, countersigned "C: Feif". No images are published
here; link the Riksarkivet viewer.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1314, 5 Dec 2026**, with the Zenodo deposit
10.5281/zenodo.24869577 (CC BY 4.0). The data files are in `research/kvant_zenodo_2026-12-05/bender1712/` (corpus D,
two AI readers adjudicated; locked plan; steps 4-6 results; the registry comparison `konceptkontroll.md`; SHA-256 list).
His report (PDF), `nyckel.py`, `las.py`, `jamfor.py` and `sammanjamka.py` were downloaded from Zenodo to read on 11 Dec
2026, not kept and not run. The target folder was made on 11 Dec 2026 from an own replay of his files, and completed to a
full reading on 22 Dec 2026 by directly inspecting the Riksarkivet IIIF scans of the period glosses (`A0040373` and
`A0073659`), Copy 2 (`A0040373` 242 and 246), the register (`A0039152` 341-342), and Brice Dudout's sibling key
`targets/stenbock1713/dudout/evidence/fable_lot5/KEY-PROPOSAL.tsv`.

## What the contributor reports (his figures, 5 Dec 2026)

- A key of 226 values built only from the period glosses (majority gloss per code, both readers), tested on the held-out
  glossed letter 224-225: 317 reference groups (where his two readers agree), coverage 93.4%, exact 94.3% (gate 90%).
- The full key decodes the unglossed 238-239 (470 groups, 3.561 bits per character against a null median 4.512, z +5.0)
  and the P.S. 241 (82 groups, z +4.6), with the copies 243-244 and 246 the same; 237, 242, 230 and 222 did not pass his
  gate ("inte läst").
- Only after these were locked did a separate agent find and transcribe the register copy: 238-239 and 241 are the King's
  letter and P.S. to Stenbock of 18 June 1712. The register shows two wrong key values (615 *furage* for *hwar*, 614
  *seland* for *hwad*) and the name *Tarlou* in the cipher P.S. where the register has *Tessin*. The Bender chancery used
  at least two codes (447 = *Eder* to Funck, 499 = *Eder* to Stenbock). His step 5b compares the key with K1710
  (`targets/stade1710`): 111 of 173 shared codes equal.

## Maintainer replay (11 Dec 2026, `replay/replay_bender.py`, output `replay/replay.out`)

- **The key rebuilt from corpus D.** Majority rule applied to the adjudicated corpus D gives 226 values without 224-225
  and 257 with all glossed units (`key_rebuild_D.tsv`). On 224-225: 437 glossed groups, 374 covered (0.856), 290 exact
  (0.775); on the 307 glosses with no `?`, 283 covered (0.922), 248 exact (0.876).
- **238 and 239 are one sheet photographed twice** (like 243 and 244 for Copy 2). With 237 (66) and the P.S. 241 (82),
  the letter has 478 groups (475 numbers and 3 letter codes `GG`; `docs/_check_profile.py --measure --digits --drop-first`
  on `transcription_letter.txt` gives 477 with the two figures of the clear date).
- **237 is the first page of the same letter**, matching the register's opening sentence and running directly into 238.
- **First pass and sibling pass (11 Dec 2026):** `key_rebuild_D.tsv` read 128 of 219 cipher words (58.4%). Applying 38
  sibling values from `stade1710/key.tsv` and `stenbock1714` (`key_sibling_values.tsv`) raised the count to 188 of 220
  cipher words (85.5%), leaving 32 holes.

## Direct scan verification & reading pass (22-23 Dec 2026, `key_bender1712.tsv`, `verify_replay.py`)

All visual inspections in this pass were performed by AI vision sessions viewing full-resolution (`2400 px`) Riksarkivet
IIIF scans (`A0040373` images `223, 224, 225, 226, 227, 228, 234, 235, 236, 237, 238, 239, 241, 242, 246, 250`;
`A0039152` images `341, 342`; `A0073659` images `169, 198, 200, 204`); **no human palaeographer checked the scans in this
pass**. All new values come from external period glosses or sibling keys, except that shortening `493` from
`stenbock1713`'s probable `"dragit"` to the stem `"drag"` rests on the register of the 18 June 1712 letter itself (noted
below and counted separately).

### 1. Period gloss misreadings in corpus D corrected directly from `A0040373` scans

- `12`, `17` = `<null>`: corpus D misread the 1712 gloss on `A0040373_00235` line 13 as `mili`; the scan clearly reads
  **`nihil`** above both `12` and `17`. This establishes that codes `< 30` are nulls, directly explaining the closing
  groups `14. 27.` after `GG` (*Pommern*) at the end of `241` and `246`, where the register ends at *Pommern*.
- `99` = `bä`: explicitly glossed **`bä`** on `A0040373_00224` right p. line 13 (`484. 478. 99. 295.` = *det den bä-sta*;
  also `99 = ba` in `stenbock1713` `KEY-PROPOSAL.tsv`). Copy 2 (`A0040373_00246` line 9) has `550. 39. 99. 57.` (*för
  [e] bä-st*), showing that Copy 1 (`241` line 9: `550. 39. 57.`) reflects a clerk's omission of `99`.
- `165` = `ri`: corpus D misread cursive `ri` as `vi` on `225`–`227`; the scans of `225` rH3 (*n-ä-ri-ko*), `225` rH5
  (*ch-ri-st-i-n*), `227` r5 (*be-hö-ri-ge-n*), `235` rH19 (*be-hö-ri-g*), and `250` r3/r7 (*commissariats*) all write
  **`ri`**, matching the CV grid `163 ra, 164 re, 165 ri, 166 ro` in `stade1710` and `stenbock1713`.
- `183` = `et`: corpus D misread `et` as `at`/`ut?`/`nt?`; the scans of `223` r12 (*man-skap-et*), `227` r1 (*I et eller
  annat*), `236` r7 (*wo-r-d-et*), and `250` r17 (*i land-et*) all clearly gloss **`et`**. Combined with `531 = fall`,
  `531 183` decodes **`fall-et`**, matching register `A0039152_00342` (*"i detta fallet"*).
- `274` = `lig`: clearly glossed **`lig`** on `A0040373_00235` rH8 (*an-se-n-lig*; also `stade1710` and `stenbock1713`).
- `330` = `alfwar`: corpus D misread `alfwar` as `alleser?`; `A0040373_00227` r11 clearly glosses **`alfwar`** in
  `330. 168. 46. 261.` (*alfwar-sa-m-het*). Resolves `alfwar` on `239H`.
- `431` = `commender`: corpus D read `commendan?`; `A0040373_00223` r13 clearly glosses **`commender`** in `431. 93.`
  (*commender-t*). Combined with `164 = re` and `59 = t`, resolves `re-commender-t` (*recommenderat*) on `239H`.
- `488` = `doch`: corpus D misread `doch` as `Des?`; `A0040373_00224` rV4 clearly glosses **`doch`** in
  `783. 652. 149. 488. 334.` (*öfwer-kom-ne doch allenast*). Resolves `doch` on `241`.
- `587` = `hafwa`: corpus D misread `hafwa` as `sestan?`; `A0040373_00228` r1 (*men hafwa wi*) and `236` r3 (*at wi
  hafwa*) clearly gloss **`hafwa`** (also `stade1710` and `stenbock1714`).
- `678` = `lik`: corpus D misread `lik` as `Göt?`; `A0040373_00228` r3 (`997. 678. 31.` = *till lik-a*) clearly glosses
  **`lik`**. Combined with `1029 = wäl` (`226`, `227`), resolves `lik-wäl` on `237`.
- `732` = `mycke`: corpus D misread `mÿck` as `mÿel?`; `A0040373_00224` rH11, `225` rH11, `226` r4, `227` r9, and `250`
  r12 all clearly gloss **`mÿck`** before `93`/`59` (`t`, *mÿck-t*). Resolves both occurrences of `mycket` (`237`, `238V`).
- `922` = `sky`: corpus D misread `skÿ` as `lij?`; `A0040373_00234` rV17 clearly glosses **`skÿ`** in
  `922. 47. 110. 886.` (*skÿ-n-de-samma*). Resolves both occurrences of `skyndesamma` (`238V`, `239H`).

### 2. Register misreadings in the 11 Dec `count_letter.tsv` corrected directly from `A0039152` `341`–`342`

- `hafwa` (not *hafwen*) in both `237` (*"där Wij lickwäl aldeles hafwa förlit Oss"*) and `238V` (*"så at Wij hafwa
  orsak at tro"*): matches `587 = hafwa` directly.
- `Wåhras` on `237` (*"först i förleden Wåhras skulle utkomma"*): matches `178 42 163 53 = va-h-ra-s` directly.
- `lända` (not *länder*) on `239H` (*"uti alt hwad I pröfwa lända"*): matches `666 31 = land-a` directly.
- `således` on `241` (`A0039152_00342` right p. line 1: *"om den således blifwit fulbordat"*): matches `890 272 = så-leda`
  with `272 = leda` from `targets/stade1710/key.tsv` (merging `890` and `272` into one word `således`).

### 3. Additional sibling values (`stenbock1713` and `A0073659` 1714 period glosses)

- `493` = `drag`: `targets/stenbock1713/dudout/evidence/c03/train_pairs.tsv` and `fable_lot5/KEY-PROPOSAL.tsv` list `493 = dragit` (rated `"probable"`). Shortening `"dragit"` to the stem `"drag"` rests on this letter's register (`ut-drag-s` on `238V`, `u-p-drag` on `238V`, `drag` on `239H`), so zero circularity is **not** claimed for `493`; the tally is reported both with and without those three words.
- `456` = `conserv` (`targets/stenbock1713/dudout/evidence/c03/recon_pairs.tsv` and `fable_lot5/KEY-PROPOSAL.tsv`:
  `456 = conserv`): resolves `Conservation` (`239H`).
- `221` = `are` (`targets/stenbock1713/dudout/evidence/fable_lot5/KEY-PROPOSAL.tsv`: `221 = are`), combined with
  `1062 = ytte` (`stenbock1714`) and `274 = lig` (`235` gloss, `K1710`, `stenbock1713`): resolves `ytte-lig-are` (`238V`).
- `919` = `ske` (`skie`): visually verified on two 1714 period glosses in `A0073659` (`stenbock1714`): image `200` right
  p. line 14 (`334. 53. 148. 86. 59. / 919. 764. 43. 993.` = *allenast snart ske och i tid*, explaining why EM in
  `stenbock1714` had shifted *snart* onto `919`) and image `204` left p. line 14 (`484. 919. 38. 59.` = *det ske-d-t*).
  Resolves `skie-d-t` (`238V`) and `skie-r` (`241`).

### 4. Updated count (`verify_replay.py`)

Merging `531 183` into one word (*fallet*), merging `890 272` into one word (*således*), including the unvalued closing
cipher group `2031` after *Pommern* as a 218th unit (while excluding the `nihil` nulls `14 27`), and counting `239H` row
7 `47 32 111 120` (*nådige*, written `n-ä-di-ge`) as a hole consistently with `239H` row 12 `47 32 38` (*nåd*, written
`n-ä-d`) gives **218 cipher words/units** across `237 + 238V + 239H + 241`:

- **Copy 1 strictly (`transcription_letter.txt`):** **206 read of 218 units (`94.5%`)**, **12 holes** (`237`: 27/29;
  `238V`: 69/72; `239H`: 73/75; `241`: 37/42). Mechanical group coverage: `471` of `478` cipher groups (`98.5%`, 7
  unvalued group occurrences across the whole letter).
- **Strictly excluding `493 = drag`** (whose stem shortening from `stenbock1713`'s probable `"dragit"` relies on this
  letter's register): **203 read of 218 units (`93.1%`)**, 15 holes.
- **Combined with Copy 2 (`A0040373_00246` supplying `99 = bä` in *bäst*):** **207 read of 218 units (`95.0%`)**, 11
  holes (`204/218 = 93.6%` without `493`).

## Prior art

- This repository: no record of A0040373 or A0039152 as a target before this folder. `targets/stade1710` (Charles XII to
  the Council, Bender 26 April 1710, Brice Dudout), `targets/stenbock1713` (Stenbock's 1714 petition, Brice Dudout), and
  `targets/stenbock1714` (Stenbock's 1714 captivity letters, Viktor Kvant) belong to the same Swedish chancery key family.
- Public web search (23 Dec 2026): Tomokiyo's cryptiana has no Swedish 1712 entry; public George Lasry publications and
  DECODE public listings show no record of this Bender–Stenbock letter or `A0040373`; Samuel Loenbom's *Kongl. rådets
  och fält-marskalkens, herr grefwe Magni Stenbocks lefwerne* (4 vols., Stockholm 1757–1765) prints Stenbock letters from
  1712–1713, but the login-walled DECODE database and the full 1757–1765 print pages of Loenbom have not yet been
  inspected directly (kept under Open avenues below).
- The register copy `A0039152` images 341-342 is a contemporary clear text of the letter; the cipher adds key evidence
  across the Bender/Stenbock family and documents the courier variant *Tarlou* (both cipher copies) vs *Tessin* (register).

## Remaining gaps

- unattested nomenclator codes in the 18 June 1712 letter (`884` in *försäkringar* `237` and *försäkrade* `238V`; `235` in
  *befordran* `238V`; `543` in *flijt* `238V`; `346` in *angående* `241`; `451` in *conjungerade* `241`; unvalued group
  `2031` after `GG` *Pommern* on `241`/`246`) - blocker: open-codes; none of these 6 codes is attested in the glossed pages
  of `A0040373` or the checked sibling keys (`stade1710`, `stenbock1713`, `stenbock1714`), so they are left unvalued to
  avoid circular inference from the target letter's own register copy
- five single-code clerk slips/omissions on Copy 1 (`giorde` `121 48 53 110` = `gi-o-s-de` on `237` and `242`; `nådige`
  `47 32 111 120` = `n-ä-di-ge` on `239H` row 7 and `nåd` `47 32 38` = `n-ä-d` on `239H` row 12, both counted as holes
  consistently; `landstigningen` `666 954 284 245` = `land-stig-rät-en` with `284` for `282` on `241` and `246`; `bäst`
  `550 39 57` omitting `99 = bä` on `241`, restored by Copy 2 `246`) - blocker: illegible; verified as written in the
  manuscript scans rather than transcription errors, with the intended words given by the register
- direct inspection of login-walled DECODE records and the full 1757–1765 print pages of Loenbom's *Magni Stenbocks
  lefwerne* (and other printed Charles XII letter collections, e.g. Carlson 1893) - blocker: workable; only public web
  indexes were searched so far

## Open avenues

- **Print & gated-database prior-art check:** inspect login-walled DECODE entries for Charles XII / Stenbock 1712 ciphers
  and check Samuel Loenbom (*Kongl. rådets och fält-marskalkens, herr grefwe Magni Stenbocks lefwerne*, 4 vols.,
  1757–1765) and Ernst Carlson (*Konung Karl XII:s egenhändiga bref*, 1893) directly to determine whether the 18 June 1712
  letter (from the register or cipher) was already published in print.
- **Independent key attestation for `493` and the six open codes (`235, 346, 451, 543, 884, 2031`):** other unexamined
  Swedish chancery letters from 1711–1714 in Riksarkivet (*Turcica*, *Ericsbergsarkivet*, *Stenbocks samling*) may carry
  period glosses establishing `493 = drag` independently of this letter's register and resolving the six open codes.

## Escalation

- [x] siblings: `237` confirmed as page 1; `238`/`239` and `243`/`244` confirmed as double-photographed sheets; Copy 2
  `242` and `246` opened and checked (`246` supplies omitted `99 = bä` in *bäst*); `A0040373` unglossed `216`–`222` and
  `230`–`232` confirmed to be bare duplicates of the glossed 23 Feb (`223`–`228`) and 7 Mar (`234`–`236`) 1712 letters.
- [x] clear-pages: the register copy (`A0039152` 341-342) re-read directly on 2400 px scans (resolving *hafwa*, *Wåhras*,
  *lända*, *således*, *nådige*, and the end at *Pommern*).
- [x] known-keys: `K1710` (`stade1710`), `stenbock1714` (including direct scan verification of `919 = ske` on `A0073659`
  200 and 204), and `stenbock1713` (`KEY-PROPOSAL.tsv` values `221 = are`, `456 = conserv`, and `493 = dragit` shortened
  to stem `drag` using this letter's register) applied.
- [ ] print: public web search on DECODE/Lasry/Loenbom turned up no hit, but the full 1757–1765 print pages of Loenbom and
  login-walled DECODE records remain to be inspected directly (listed under Open avenues).
- [x] key-rebuild: 12 corpus-D gloss misreadings corrected directly from `A0040373` scans (`12, 17, 99, 165, 183, 274,
  330, 431, 488, 587, 678, 732, 922`), producing `key_bender1712.tsv` (287 entries).
- [x] retry: `verify_replay.py` replayed `key_bender1712.tsv` on `transcription_letter.txt`, yielding 206/218 units (94.5%)
  strictly on Copy 1 (203/218 = 93.1% without `493`; 207/218 = 95.0% with Copy 2 `246`).

## Transcription doubts

All visual inspections in both the 5 Dec corpus-D transcription, the 11 Dec maintainer replay, and the 22 Dec scan check
were carried out by AI vision sessions; no independent human palaeographer has verified the scans.

- `241` line 9 (`550 39 57` vs Copy 2 `246` `550 39 99 57`) - read: `550 39 57` on Copy 1, `550 39 99 57` on Copy 2;
  checked: image (`A0040373_00241` and `A0040373_00246`), decode; Copy 1 lacks `99`, Copy 2 clearly writes `99` (`bä`),
  settling *bäst* while Copy 1 is kept strictly as a hole in `count_letter.tsv`
- `241` line 13 (`2031. 14. 27.`) - read: `2031 14 27`; checked: image (`A0040373_00241` and `A0040373_00246`), decode;
  all three groups appear identically on both copies immediately after `GG` (*Pommern*) before *uthj Bender*; `14` and
  `27` fall in the `1`–`29` `nihil` null range verified on `235` r13 (`12, 17`), while `2031` is left unvalued
- `237` line 14 (`121 48 53 110`) - read: `121 48 53 110`; checked: image (`A0040373_00237` and `A0040373_00242`), decode;
  both copies clearly show `53` (`s`) rather than `52` (`r`), confirming an original enciphering slip for *giorde*
- `241` line 8 (`666 954 284 245`) - read: `666 954 284 245`; checked: image (`A0040373_00241` and `A0040373_00246`),
  decode; both copies clearly show `284` (`rät`, verified on `236` r9) rather than `282` (`ning`), confirming an original
  enciphering slip for *landstigningen*
- `238` left row 3 (`652 144 52`) - read: `652 144 52`; checked: image (`A0040373_00238` full-resolution crop, 11 Dec
  2026), decode, transcription (`243` row 3 also has `652.144.52`); flat-topped `5` confirms `52` (`r`) in *kommer*
- `239` right page (`47 32 111 120` on row 7 and `47 32 38` on row 12) - read: `47 32 111 120` (*nådige*) and `47 32 38` (*nåd*); checked: image (`A0040373_00239`), decode; both clearly write `32` (`ä`) rather than `33` (`å`) (`n-ä-di-ge` and `n-ä-d`), and both are counted consistently as holes in `count_letter.tsv`
- clear-text spans in `transcription_letter.txt` (`238V7` `<ännu>`, `238V16` `<weste Wij>`, `239H15`–`16` `Ragnwitzer`/`Ragnwitz`) - read: `jämte`, `wele Wij`, `en dehl Regementer` / `Regementz officerare`; checked: image (`A0040373_00238`, `00239`, `A0039152_00341`–`342`); `transcription_letter.txt` is left unchanged to preserve corpus D provenance and exact token count, with the corrected clear readings noted in `reading.md`

## Credits

- **Viktor Kvant (Precatio), with AI agents:** initial transcription (two readers and adjudication, corpus D), period-gloss
  key, held-out test, blind decode, discovery of the register copy and *Tarlou*/*Tessin* variant (issue #1314, Zenodo
  10.5281/zenodo.24869577, 5 Dec 2026); direct scan verification of 1712/1714 period glosses (`A0040373`, `A0073659`),
  Copy 2 (`242`, `246`), and register (`A0039152`), producing `key_bender1712.tsv`, `reading.md`, `translation_en.md`, and
  `verify_replay.py` (22 Dec 2026).
- **Maintainer replay (Claude, AI agent, for Daniel Bourdeau, 11 Dec 2026):** independent replay of corpus D, register
  reading, identification of `237` as page 1 and `238`/`239` (`243`/`244`) as double-photographed sheets, initial word
  count (`count_letter.tsv`), and first sibling-key pass (`key_sibling_values.tsv`).
- **Brice Dudout (`bdudout`):** sibling keys `targets/stade1710/key.tsv` (`K1710`) and
  `targets/stenbock1713/dudout/evidence/fable_lot5/KEY-PROPOSAL.tsv` (supplying non-circular values `221 = are`,
  `456 = conserv`, `493 = drag`, and corroborating `99`, `165`, `274`).
- **Contemporary (1712/1714):** period interlinear glosses in Ericsbergsarkivet vol. 292 (`A0040373`) and Stenbock's
  1714 correspondence (`A0073659`), and the field chancery register copy in Riksregistraturet 657 (`A0039152`).
