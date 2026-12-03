# Three Danish cipher files in the Rigsarkivet (TKUA, Copenhagen), 1660-1702: keys rebuilt, three failed held-out measures, no reading claimed (Brice Dudout, Europe chiffrée)

Brice Dudout with Claude (Anthropic), 2 Dec 2026. Text files only: **no image is committed**. The scans are the
Rigsarkivet's (Arkivalieronline) and stay private; this folder cites units and image numbers only.

Everything here is an **attempt**. Each of the three keys was frozen, RFC 3161-timestamped (freetsa.org) and measured
once on a held-out passage, and **each measure FAILED** its pre-registered bar. No key is validated and **no reading
is claimed**. Two of the three files were already deciphered at the time, on the sheet (existing decipherment); the
third was summarised in the margin by the chancery. What may be new is the keys, the inventories and the link between
tables.

| folder | Rigsarkivet unit(s) | writer, place, date | period decipherment | key | held-out measure | verdict |
|---|---|---|---|---|---|---|
| [`buchwaldt1660/`](buchwaldt1660/) | 261380 (TKUA Speciel del, Nederlandene B.43) | Gosche von Buchwaldt → Frederick III, The Hague, Feb-Apr 1660, German | marginal summaries of each passage (paraphrase); partial interlinear decipherment on image 263 only | 64 values (lead-3947 key completed from image 288) | 367 groups, lexicon metric: S = 0.695, best of 200 controls 0.401, margin +0.294 | **FAIL** |
| [`ahlefeldt1699/`](ahlefeldt1699/) | 260783 (TKUA Brandenburg-Preussen) | v. Ahlefeldt ("von Alefeld") → the King of Denmark, Berlin, 1699, German | interlinear, on every cipher line seen (**existing**) | 512 numbers (KEY.json), close to key S of unit 260610 | gloss agreement: S = 0.368, best control 0.257 | **FAIL** (metric defect, see below) |
| [`stoecken1700/`](stoecken1700/) | 262113 (1699-1700) and 262199 (1702) (TKUA Speciel del, Nederlandene) | Heinrich von Stöcken → Frederick IV, The Hague, French | interlinear, ~2/3 of the groups (**existing**) | 241 values, same key in 1700 and 1702 | gloss alignment on 5 of the 7 held-out pages: S = 0.817, best control 0.343 | **FAIL** (and a file bug, see below) |

Pre-registered bar, the same for all three: **S ≥ 0.85 AND S ≥ best of 200 controls + 0.30**, one measure, the
held-out passage burnt afterwards. Controls: the key's values permuted between its numbers, seed 20261202.

## Credits
- **Lead 3947** (unit 260610 images 241-243, filed by Daniel Bourdeau on 1 Dec 2026 from our issue #1129, item 2) gave
  the base key and the system of the Buchwaldt letters.
- **Daniel Bourdeau's TKUA paging sweep of 11 Nov 2026** (`research/sweep_2026-11-11_tkua_paging_4/README.md`) had seen
  the Stöcken volumes (262112, 262113 images 1-77, 262199 image 497) and noted "deciphered between the lines"; no row
  and no key were made. The Ahlefeldt unit 260783 was in the same sweep's queue (`batch_d3.sh`), not sheeted. Unit
  261380 was sampled one image in four in pass 2 ("none noted").
- The cipher images were found by **TAMIS (our visual sieve)**, then checked at full size: 261380 images 263-288,
  the 260783 views, and the Stöcken pages added to Daniel's (58, 101, 204, 266; 262199 images 107 and 496).
- Transcriptions, keys and measures: Claude agents (Opus) under Brice Dudout; independent passes as stated per file.

## Freezes and timestamps
| file stamped | SHA-256 | freetsa time (GMT) | what it fixes |
|---|---|---|---|
| `buchwaldt1660/mesure/GEL-H1660.sha256` | `3f1cb809b07937c2e34ad2fad30b773ead3048720d12278801dcaaf063dff6b6` | 2026-12-02 07:27:24 | key v1, held-out R2, both arbitrated transcriptions, metric script, lexicon, protocol |
| `ahlefeldt1699/measure/PREREG-B1699.md` | `092856de4f6159f2cfb8b20d3c7583ab3026d29dc08560cfaff73a247ebd1212` | 2026-12-02 07:26:56 | protocol, naming the frozen transcriptions (`transcription/GEL-TRANSCRIPTIONS.sha256`) and key (`key/GEL-CLE.sha256`) |
| `stoecken1700/measure/PREREG-S1700.md` | `7235ef6c6fbb8d3bd55128324120b2a8299d7401fe7e2f1f176f01629dfd8ae4` | 2026-12-02 07:31:41 | protocol, naming the freeze manifest `measure/FREEZE.sha256` (`35e62c72…b283`) |

Each stamp is the `.tsq` / `.tsr` pair beside the stamped file. Check with the freetsa certificates
(`cacert.pem`, `tsa.crt` from freetsa.org):
`openssl ts -verify -in <file>.tsr -queryfile <file>.tsq -CAfile cacert.pem -untrusted tsa.crt` (all three print
`Verification: OK`, checked 2 Dec 2026). The manifests verify with `shasum -a 256 -c` from each sub-folder's root
(paths are relative to it; Buchwaldt line 6 is the absolute path of the lexicon, see below).

These freezes are **not in the `tools/holdout` format** and were **not posted to the freeze registry (#1023)**; under
CONTRIBUTING ("Held-out tests and the freeze registry") they are notices. The order "frozen, then measured" rests on
the RFC 3161 stamps and on our record, and the measure outputs carry no commit hash.

The protocol files, notes and transcription briefs are in **French** and stay as written, because they are hashed.
This README is the English account of them. `KEY.json` files are in English (the Stöcken one is a field-name
translation of our French file, values unchanged; its `_meta` gives the original's hash).

---

## 1. Buchwaldt, The Hague 1660 (unit 261380) — `buchwaldt1660/`

**Pieces.** German letters to Frederick III signed "Gosche von Buchwaldt m.p." (images 279, 284, 287, 289), dated
26 Mar/5 Apr 1660 (277-279), 2 Apr (284) and 2/12 Apr 1660 (288-289). Seven cipher passages, 471 groups: images 263
right, 277 right, 278 right, 279 left, 284 right and 288 right (two passages). `INVENTAIRE-261380.tsv` lists images
1-315 (a Sonnet agent; images 1-199 seen on reduced contact sheets only, so less finely).

**Period help.** A chancery hand summarised each passage in the margin, e.g. 288: "Welches unter der Staten Couvert
fortgegangen". These are paraphrases, not letter-for-letter decipherments, so the letters were **read in part at the
time**. Image 263 also has a partial interlinear decipherment, which we did not use.

**System and key.** Homophonic letters 1-99, with several numbers per letter, plus 3-4 digit codes for words and names.
Multiples of 5 are possibly nulls. This is the system of **lead 3947**. It is not the system of Peder Charisius's
despatches of 1659-60 (unit 261383), which use an indicator and three shifted alphabets. `mesure/AVENANT-1.md` records
that finding, made before the measure. Key v1 (`cle/CLE-B-v1.tsv`, 59 values and 5 hypothetical nulls) is the
lead-3947 key, completed **only** from image 288 and its marginal summaries. Image 288 was decoded by eye to recognise
the system, so it is construction material and was excluded from the measure.

**Transcription.** Blind transcription, two passes and an arbitration:
- `transcription/T-passeA.txt`, `T-passeB.txt` → `T-arbitree.txt` (images 279, 284, 288; 238 groups);
- `T2-passeA.txt`, `T2-passeB.txt` → `T2-arbitree.txt` (images 263, 277, 278; 233 groups).

The differences between passes are in `ECARTS.md` and `ECARTS-2.md`. `CONTEXTE.md` gives the clear context and the
marginal notes.

**Measure** (`mesure/PREREG-H1660.md`, `mesure/CHOIX-RESERVE.md`):
- Held-out portion R2 = 367 groups (images 279 left, 284 right, 263 right, 277 right and 278 right), in
  `mesure/R2-chiffre.txt`.
- No glossed reference exists for R2, so the metric is "lex" (`mesure/tools/lexmesure.py`). S is the share of decoded
  letters covered by an optimal segmentation into words of a frozen German lexicon.
- The lexicon is `lexicon_de_v1.txt`, SHA-256 `c027f890…1b7e`. It is not copied here (1.2 MB): it is the file
  committed as `targets/becker1865/verification/lexicon_de_v1.txt` in PR #1108. Our 17th-century additions are in
  `mesure/AJOUTS-LEXIQUE.txt`, fixed before the measure.
- Calibration on image 288, which is construction material and so optimistic: 0.949 against controls 0.531.

**Result** (`mesure/MESURE-H1660.out`, `mesure/RESULTAT-H1660.md`): **S = 0.695**, controls max 0.401 (mean 0.250),
margin +0.294. **FAIL on both counts.** R2 is burnt.

**Why it failed.** The output is running German, for example "unter der Staten couvert … mit der Post fortgesendet
worden", "einseitigen Frieden" and "damit sie … unter dero Couvert sicher durchkommen und nicht in … Hände gerathen
möchten". However, homophones missing from the key break the words: 49 (×9), 94 (×6), 2 (×5), 29, 98 and 91 (×3
each). We read this as a key that is **right but incomplete**; the measure does not show it.

**After the measure (post hoc, not validated).**
- `cle/CLE-B-v2-posthoc.tsv` (13 values, e.g. 2 = b, 49 = n, 94 = r, 99 = w) was drawn from the burnt passage and the
  marginal summaries. It is listed under `posthoc_additions` in `KEY.json`.
- A provisional reading (about 75-80 % of words by sense) stays in our files and is **not submitted**: without a
  validated key, the 95 % read bar does not apply.
- Open codes: 1080, 267, 1422, 1703, 670, 590, 876.

**Next.** Find a fresh passage in the same key, for example other Buchwaldt letters of 1659-60 in TKUA Nederlandene
(units 261381 or 261385) or other pages of 260610, and test v1 together with the post-hoc additions under a new
manifest.

**Lead proposed.** One row in [`candidates.json`](candidates.json).

## 2. Ahlefeldt, Berlin 1699 (unit 260783) — `ahlefeldt1699/`

**Pieces.** German reports to the King of Denmark, signed "… von Alefeld" (image 159 left, "Berlin d. 6. Maij 1699").
The first name is not read. About 10 letters on roughly 20 double-page images:
- v005-006, v037-040, v054-055, v064-065 and v096;
- v119-120, v157-159, v169-170, v245-250 and v272.

The letter boundaries are not established. Other images flagged by the sieve were not checked: 4, 88, 95, 97, 118,
188-189 and 199-202.

**Status: EXISTING.** Every cipher line on the 39 half-pages we used carries the period decipherment between the
lines. We found no unglossed passage longer than a few groups: three short lines, under 15 numbers in all.

**Transcription** (frozen by `transcription/GEL-TRANSCRIPTIONS.sha256`):
- `A-G1..G4` hold the numbers only, from four Opus agents (4,412 numbers, 25-38 % flagged doubtful). The agents were
  told not to read the glosses, but the glosses remained visible on the image (declared deviation).
- `B-G1..G4` hold the gloss → number pairs, from four other agents.
- Two confusions are unsettled: the sign read as "b" may be 6 or 8, and "ʒ" may be 2 or 3.

**Key and measure.**
- Training groups: B-G1, B-G3 and B-G4. Held-out group: **B-G2** (v054-055, v064-065, v119-120, v272), chosen before
  transcription.
- `key/K-GLOSS.json` has 416 entries (EM segmentation, `tools/build_key.py`) and is frozen by `key/GEL-CLE.sha256`.
- Metric (`tools/measure.py`): character agreement between the decoded numbers and the gloss words of each glossed
  pair.
- **Result** (`measure/MEASURE-B1699.txt`): S = 0.368, controls max 0.257 (mean 0.236). **FAIL.**
- A descriptive run with key S of unit 260610 was pre-registered as not decisive: 0.4075 against 0.2081.
- B-G2 is burnt.

**Why it failed: a design error in the metric, found after the measure.** Our transcribers hung each word gloss on its
first number and marked the following syllable numbers "∅", for example "743 => geschehen | 4 475 10 => ∅". The
cipher is syllabic and the gloss is word by word. The decoded side was therefore truncated by construction, so the
measure tested the transcription format more than the key. This is our mistake. The portion is spent all the same.
Whole-line scoring after the measure (`tools/posthoc_lines.py`, not decisive) gives:

| key | training | held-out |
|---|---|---|
| K-GLOSS | 0.59 | 0.41 |
| key S | 0.52 | 0.51 |
| controls | ≈ 0.35-0.41 | ≈ 0.35-0.41 |

**What may be new: the table and its link to key S of unit 260610.** Key S is our transcription of 260610 images
230-232, c. 1686-97, copied in `key/CLE-S-v2.copie.tsv`. On 979 glosses where one number ≥ 200 maps to one word:
- the S value matches exactly 212 times, and shares the first letter 430 times (chance: about 40);
- identical codes include 78 Churfürst, 410 ein, 503 Ihr, 596 mit, 791 Tractat, 855 würde, 655 Printz, 899 zu,
  93 Hannover, and 452.743.4.475.10 = ge-sch-e-he-n;
- some codes are off by one entry: 747 solche/so, 870 wahl/wohl.

So the two keys are the same one-part table or a close revision. `KEY.json` has 512 numbers. Each entry gives the EM
value (all letters, built after the measure), the single-number glosses, the number of occurrences and the key-S value.
It is not validated.

**Content (from the period glosses, not a new reading).**
- The Celle-Hanover "combination" and the ninth electorate.
- Prince Maximilian Wilhelm of Brunswick-Lüneburg and his feared conversion; talks with Oberkammerherr Kolbe von
  Wartenberg.
- The Gartow affair, Elbing, and a treaty with the Lüneburg dukes due to expire.

**Next.**
1. Re-read the 6/8 and 2/3 signs on the images.
2. Re-align the glosses syllable by syllable.
3. Run a new test on fresh glossed letters (other 260783 views, or 260777/260775, Brandenburg 1693-96, "glossed code"
   in the 11 Nov sweep) with whole-line scoring, testing key S directly.

## 3. Stöcken, The Hague 1699-1702 (units 262113 and 262199) — `stoecken1700/`

**Pieces.** French relations of Heinrich (Henrik) von Stöcken, Danish envoy to the States General, to Frederick IV.
Dated examples: 262113 image 60, "à la Haye ce 20/10 Fevr. 1700"; 262199 image 460, "la Haye 8 Nov 1702". In file
names, vNNN = image NNN, with v459-v497 and b107, b496 in 262199; g/d = left/right page.

Cipher pages:
- 262113: 58 d, 59 g+d, 60 g, 88 g, 101 d, 102 g, 120 g+d, 161 d, 189 g, 204 d, 205 d, 206 g (207 g = duplicate),
  266 d (no gloss), 299 g, 331 g+d and 340 d;
- 262199: 107 d, 459 d (inserted slip), 460 g+d, 468 g, 496 d and 497 g+d.

In all, about 201 lines and about 1,160 groups, about 2/3 of them under a gloss.

**Status: EXISTING** for the content: the period decipherment is written between the lines, as Daniel's sweep noted.

**Transcription** (frozen by `measure/FREEZE.sha256`):
- `transcription/nombres-aveugles/` holds the numbers, transcribed by agents told not to read the visible glosses.
- `transcription/gloses/` holds the glosses, aligned by other agents.
- Line-by-line comparison and arbitration (`tools/check_lines.py`, `tools/merge.py`) give the canonical
  `transcription/T-STOECKEN.txt` (`0ab21d0b…7ccf`). 32 groups remain "X".

**Key.**
- Construction: values from single-number glosses, then hard-EM monotone alignment of each page with its gloss text
  (`tools/align.py`, 6 iterations).
- The system is a French nomenclator of about 1,200 numbers: letters with homophones (e = 24, 504, 403…), syllables,
  frequent words (439 de, 770 la, 510 et, 958 que) and names (132 les États généraux, 106 l'Angleterre, 166/168 le roi
  de Pologne, 176 le Czar, 149 la Suède, 196 Gottorp).
- The key from the 1700 pages alone scores 0.789 on the 1702 training pages (controls max 0.372), so the **same key**
  was used in 1700 and 1702.
- `measure/KEY-TRAIN.json` (217 values) is the frozen, measured key. `KEY.json` (241 values from all glossed pages, with
  attestation counts) was built **after** the measure and is not validated.

**Measure** (`measure/PREREG-S1700.md`, `tools/measure.py`).
- Held-out pages: 262113 340 d, 58 d, 101 d and 204 d; 262199 497 d, 107 d and 496 d.
- Statistic: character agreement between the frozen key's values and the gloss text after monotone alignment.
- Cross-validated calibration had given 0.57-0.94 (mean ≈ 0.80). That is modest power, declared in advance.
- **Result** (`measure/MEASURE-S1700.txt`): S = 0.8174 (449 aligned characters), controls max 0.3427 (mean 0.2975).
  **FAIL**: the 0.85 bar is missed by 0.033, while the +0.30 margin held (+0.475).
- Per page: 340 d 0.848, 497 d 0.844, 58 d 0.778, 101 d 0.677, 204 d 0.714.

**The bug.** Images 107 d and 496 d of 262199 are not in `T-STOECKEN.txt`, because `merge.py` read only `v*.txt` and
these files are named `b107.txt` and `b496.txt`. We found this **after** the measure. So the measure covers **5 of
the 7 pre-registered held-out pages**, and the output's header lists 7 pages but scores 5. Both pages are transcribed
and frozen (`transcription/nombres-aveugles/b107.txt`, `b496.txt` and `gloses/` likewise). They stay outside the key
and the measure. We did not run the measure again: the portion is burnt, and a re-run on 7 pages after seeing the
result would not be a held-out test.

**Declared deviations** (in the PREREG):
- the glosses were visible to the "blind" number readers;
- a segment metric was dropped during calibration;
- a back-tracking fix was made to `align.py` during calibration;
- `measure/calib2.log` keeps the traceback of that defect.

**Known defects of `KEY.json`.**
- Spurious codes "23]" and "772]" (a bracket left from underlining).
- "[reliure]" (binding) leaked into a few glosses.
- A few single letters were attached to word codes by misaligned glosses.
- Values attested only once are provisional.

**Unglossed passage.** Only one: 262113 image 266 d, 9 groups (`439 439 1122 586 1104 24 946 439 1067`). We decode it
as "informé ‹de de› Vostre [Majesté] faire une {proposition} de traitté". It is about 45 letters, far below the
300-character floor, and is given as an example only.

**Content (from the period glosses, not a new reading).** The 1700 relations cover:
- the guarantee of the Altona treaty for Holstein-Gottorp and the secret articles;
- the report that the King of Poland and the Czar planned to drive Sweden out of Germany;
- the Anglo-Dutch squadrons for the Sound and the Maritime Powers' proposals, the road to Travendal (Aug 1700).

The 1702 relations cover Marlborough, Prussia and the Czar.

**Next.** The same cipher is likely in 262112 (first film, images 29, 53, 117, 413, 477) and in 262115-262117 (Stöcken
1704), which gives a fresh portion for a second test.

---

## Leads proposed
- [`candidates.json`](candidates.json) has **one row**: Buchwaldt, 261380. The cipher is not deciphered on the sheet,
  only summarised. It follows the `verify` step of lead 3947 ("look in TKUA Nederlandene for unglossed despatches of
  1659-60 in the same key").
- **No row** is proposed for 260783 or 262113/262199. They are deciphered between the lines at the time, so under the
  BRIEF they are not leads and would close as `read`. They are recorded here for their keys: a catalogue row of the
  "existing decipherment" kind, or a key note, is for the maintainers to decide.

## Not checked
- Rosson, WAINUT, HistoCrypt, Cryptologia and Cryptoole were not consulted (no browser was used for this work).
- Printed Danish editions of these despatches were not looked up.
- The DECODE searches were plain HTTP, with no records found for any unit or name. Control terms also failed, so
  this is weak evidence.

## Files
Each sub-folder keeps the layout of our working folder, so that its manifests verify in place: `cle/`, `mesure/` and
`transcription/` for Buchwaldt; `key/`, `measure/`, `tools/` and `transcription/` for the other two. `SHA256SUMS`
lists every file. Licence CC BY 4.0 for the texts and keys; scripts MIT.
