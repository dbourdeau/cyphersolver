# Höpken and Carlson, Constantinople, 1740–1742: the third I/9/21 code (Code 3, 1000–2999) and the bare 63-page October 1740 Secret Riksdag Relation (catalogue 1771, 2244)

Status: read in part (7 Dec 2026). This target documents the four-digit cipher system (**Code 3**, groups `1000–2999`) used by Swedish envoys Carl Fredrik von Höpken and Edvard Carlson in Constantinople (1740–1742), rebuilds a strictly gloss-attested 665-group key (`key.tsv`, v4) from 10,852 aligned contemporary Swedish glossed groups across 12 glossed TSV inputs in two Riksarkivet volumes (`R0003582` and `R0003637`, plus a 6-line excerpt file `gloss_369_374_excerpts.tsv`), validates an earlier frozen May 1741 key (`key_frozen_1741.tsv`) on two independent blind held-out dispatches (`p <= 0.0020`, `0/500` shuffles each), and presents a complete blind transcription, mechanical decryption, marked reading, Swedish reading, and English translation of the entire **63-page bare (unglossed) October 1740 Secret Riksdag Relation** (`R0003582`, images `416R–447R`, 32 spreads — 7 opening lines on `416R` plus 31 full openings `417L–447R` = 63 page sides, 1,177 lines, 10,441 cipher groups).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Headline strict word-level share (bare October 1740 Relation only; glossed training pages excluded):** **4,903 of 5,366 raw cipher word tokens (91.4%)** read strictly verbatim from `key.tsv` (**4,799 / 5,366 = 89.4%** excluding words containing any `?`-flagged digit); rejoined across manuscript line breaks: **4,614 of 5,075 cipher words (90.9%)** strictly verbatim (**4,510 / 5,075 = 88.9%** excluding `?`-flagged digits), plus **62** marked repairs, **129** guessed words (`135` `[?...]` marks), and **272** words with unread groups (`278` `[NNNN]` marks). **10,028 of 10,441 cipher groups (96.04%)** are strictly gloss-attested in `key.tsv` (10,088 / 10,441 = 96.62% in raw EM output `key_raw_em_v4.tsv`). Because the verbatim word share is below the 95% full-read bar, the target is classed **read in part**.

## Why a separate target

One key, one entry. Three existing Höpken–Carlson Constantinople targets appear in this repository (*Diplomatica Turcica*), representing two earlier four-digit codes (`targets/hopken1735/profile.json` records that `hopken1735` and `hopken1739` share 58 of 122 common groups, so they appear to be the same first code, while `hopken1740` is titled "the second code"):

1. **`targets/hopken1735`** (1735–1737, `I/9/20`, `R0003581`): profile summary cites groups `1000–2999`, while its committed key (`contributor_kvant/nyckel_full.tsv`, 234 entries) covers `1000–1749` (sharing 58 of 122 groups with `hopken1739`). Comparing `nyckel_full.tsv` against our `key.tsv` gives **115 shared groups and 0 agreements (0/115)**.
2. **`targets/hopken1739`** (1739–1740, `I/9/21`, `R0003582`, first `I/9/21` code): groups `1000–1749`.
3. **`targets/hopken1740`** (Jan 1740–1742, `I/9/21` and `I/9/26–29`, second code): groups `1006–1915`.
4. **`targets/hopken1740_code3`** (this target — June 1740–Dec 1742, **the third code**): groups `1000–2999`, a substantially expanded random-order Swedish syllabary + nomenclator with word codes for courts, rulers, titles, and diplomatic terms (`2888 = constantinople`, `2620 = storvizir`, `2460 = vizir`, `2109 = turk`, `2172 = republique`, `2369 = pohlen`, `2300 = tartar`, `2399 = chan`, `2858 = krig`, `2086 = moldav`, `2116 = caspiskahafvet`, `2350 = aga`).

Values clash completely with `hopken1735` (0/115 shared groups agree), `hopken1739`, and `hopken1740`. Notably, `targets/hopken1740/profile.json` already flagged this exact unworked system on `R0003637` image 482 (*"groups run to 2959 and 'Castellane' is 1531 1733 1442 1034 1182, which the hopken1740 key does not give; a different code, not worked"*). Our frozen May 1741 key (`key_frozen_1741.tsv`, built solely from `R0003582` before `R0003637` was opened) decodes those exact five groups letter-for-letter as `1531=ca`, `1733=ste`, `1442=ll`, `1034=a`, `1182=ne` (`castellane`).

## Documents

### Bare target document (read in part; counted in headline)

- **Stockholm, Riksarkivet, *Diplomatica Turcica*, `SE/RA/2119/2119.1/I/9/21` (`R0003582`, catalogue 1771), images `416R–447R` (63 page sides across 32 spreads: 7 opening lines on `416R` plus 31 full openings `417L–447R`).** Secret Riksdag Relation from C. F. von Höpken and E. Carlson, Constantinople, dated `20/31 October 1740` (closing on `447R`), addressed to King Fredrik I of Sweden and the Estates of the Realm (Riksdag). **Completely bare** (no contemporary interlinear decipherment or gloss on any of the 63 page sides), with interspersed clear Swedish passages (including an extended clear commercial section on `442L–444R`). Transcribed and decoded in 9 contiguous chunks (`416_417` through `446_447`), 1,177 manuscript lines, 10,441 cipher groups.

### Contemporary glossed key sources & held-out controls (not counted in headline)

Twelve glossed TSV files (10,852 aligned of 10,864 parseable glossed groups) feed the EM key builder. A 13th file, `gloss_369_374_excerpts.tsv` (6 lines, 25 groups, 13 distinct — zero groups unique to it), was excluded from the EM run and used as an independent crop re-check on July 1740: three lines match `train_jul1740_remaining.tsv` (`369R_11`, `369R_13`, `374R_02`), one (`374L_10`) matches `374L_04` under a different line number, one (`374R_16`) has no counterpart in the 12 EM files, and one (`374R_07`: `warsamt gå med oss`, `… 1899 1710 2800`) conflicts in two digits and gloss with `train_jul1740_remaining.tsv` `374R_07c` (`interessent gå med oss`, `… 1299 1710 2200`). Three curated rows in `key.tsv` (`1682`, `2020`, `2037`) cite this excerpt as corroborating evidence; `key.tsv` retains `2200 = oss` (single) and one of two attestations of `1299 = me` from `374R_07c`, neither of which occurs in the bare October 1740 relation (zero bare counts affected). All 13 TSV files are committed in this folder and SHA-256 frozen in `FROZEN.sha256`:

| Volume (Riksarkivet IIIF) | Catalogue | Images | Date / Description | Files | Aligned groups | Role |
|---|---|---|---|---|---|---|
| `I/9/21` (`R0003582`) | 1771 | `493R–502L` | May 1741 glossed Swedish dispatch | `train_A_493_495.tsv`, `train_B_496_497.tsv`, `train_C_498_499.tsv`, `train_D_500_502.tsv` | 4,814 | Frozen seed key (`key_frozen_1741.tsv`, 399 groups) + full key |
| `I/9/21` (`R0003582`) | 1771 | `365R–367L` | June 1740 glossed Swedish dispatch | `heldout_1740_365_367.tsv` | 621 | **Blind held-out test #1** (different year, same volume), then merged into `key.tsv` |
| `I/9/21` (`R0003582`) | 1771 | `368R–377L` | July 1740 glossed Swedish dispatches | `train_jul1740_B.tsv`, `train_jul1740_remaining.tsv` (plus `gloss_369_374_excerpts.tsv`, not an EM input) | 1,124 | Full key expansion (excerpt file excluded from EM) |
| `I/9/28` (`R0003637`) | 2244 | `476–483`, `497–512`, `535–539`, `554–563` | Sept–Dec 1742 glossed Swedish dispatches (5 batches) | `train_1742_A.tsv` – `train_1742_E.tsv` | 4,293 | **Blind held-out test #2** (different year & different volume), then merged into `key.tsv` |

## Method, key construction, and blind held-out tests

1. **Frozen May 1741 key (`key_frozen_1741.tsv`).** Built solely from the May 1741 glossed dispatch (`R0003582` `493R–502L`, 4,814 groups) using paragraph-aware monotonic Forward-Backward EM + Viterbi alignment (`scripts/build_code3_key.py`), producing 399 group values. Rebuilds byte-for-byte from `train_A_493_495.tsv`–`train_D_500_502.tsv` with `scripts/build_code3_key.py`.
2. **Dual independent blind held-out tests (`scripts/verify_code3.py --shuffles 500 --seed 42`, `key_frozen_1741.tsv` unchanged):**
   - **Held-out #1 — June 1740 (`R0003582` `365R–367L`, 621 groups, 539 known = 86.8%):** **411 / 621 exact DP matches** (`66.2%` of all groups, `76.3%` of known groups) vs. shuffled-key control mean `49.73`, max `74` over 500 sorted shuffles (`0/500 >= real`, **`p <= 0.0020`**).
   - **Held-out #2 — Sept–Dec 1742 (`R0003637` `476–563`, 5 batches, 4,293 groups, 3,702 known = 86.2%, different volume & year):** **2,859 / 4,293 exact DP matches** (`66.6%` of all groups, `77.2%` of known groups) vs. shuffled-key control mean `346.47`, max `545` over 500 sorted shuffles (`0/500 >= real`, **`p <= 0.0020`**).
   - **Freeze-registry caveat:** The SHA-256 freeze in `FROZEN.sha256` was local and was **not** posted to the repository's freeze registry (issue 1023) before the measurements, so the chronological order of freeze and measurement rests on the contributor's record. A prospective `tools/holdout` test on an untranscribed glossed Code 3 dispatch (e.g., from `I/9/25–28`) can be run as a registry-grade follow-up.
3. **Full strictly gloss-attested key (`key.tsv`, 665 entries).** `key.tsv` is the v4 key (earlier v2/v3 working drafts mentioned in `about_reading_*.md` revision histories are not shipped). Running `scripts/build_code3_key.py` on the 12 EM input TSV files (all gloss TSVs except `gloss_369_374_excerpts.tsv`; 10,852 aligned of 10,864 parseable groups) reproduces all 699 values of `key_raw_em_v4.tsv` (with three rows differing in the tally/status columns: `1522`, `2531`, and `2909`, so `key_raw_em_v4.tsv` is value-reproducible rather than byte-reproducible from the shipped inputs). Curated `key.tsv` (665 entries) is a strict subset of `key_raw_em_v4.tsv` after dropping 34 noisy/spill-over EM singletons (including 7 unused EM spill-over singletons dropped during final audit) and resolving 16 boundary shifts purely from the glossed TSVs (each curated row cites its gloss evidence; three minor comment-string slips remain in the frozen `key.tsv` notes column — `1102` quotes `1181 1102 1698` where `367L_06b` has `1756 1102 1698`, `1260` cites `476L_02` for `476L_02a`, and `1336` cites `bespara` where May 1741 `497R_17–18` has `fotspår` — while all 665 values are gloss-attested). Training-file digit note: `train_jul1740_B.tsv` transcribes looped `8` as `2` in `1742` about a dozen times where the gloss requires `1748 = n` (giving raw EM `1742 = n`, 14/20; curated to `skap` in `key.tsv`). **Zero values in `key.tsv` were invented from bare pages.** Both `key.tsv` and `key_raw_em_v4.tsv` are committed and SHA-256 verified.
4. **Blind transcription of the bare 63-page October 1740 Relation (`416R–447R`).** Full-resolution Riksarkivet IIIF page images (`lbiiif.riksarkivet.se`) were cropped into overlapping top/bottom left/right half-page bands using `ffmpeg` (after catching an early macOS `sips --cropOffset` bug on left pages). Each of the 9 chunks was first transcribed strictly blind (digits + clear text only, without consulting any key) into `blind_pass_<chunk>.txt`, whose SHA-256 checksums are frozen in `FROZEN.sha256` and enforced by `scripts/verify_code3.py`. Outside the 34 `?`-flagged cipher digit revisions (`profile.json` `corrections: 34`), crop re-checks after decoding made **61 clear-text cursive revisions across 56 lines** (43 without trailing `?`, including sense-changing cursive re-reads such as `fördelaktig → förhatlig` on `429L_16`, `wij → ej` on `437R_19`, and `misstagen? → wänskapen` on `438L_01`), all logged in `about_reading_*.md`.
5. **Mechanical decryption, marked alignment, and deterministic verification.** `scripts/verify_code3.py` applies `key.tsv` mechanically to every `transcription_<chunk>.txt` to produce `decryption_<chunk>.txt`, compares every line strictly against `marked_<chunk>.txt` (requiring 0 unmarked departures across all 1,177 lines, handling `NNNN000` enciphered numerals cleanly as group `NNNN` + clear `000`, and preserving exact digit-level clear text), enforces that **100% of post-decode digit revisions (`34 / 10,441 = 0.33%`) carry `?`**, checks cross-chunk guess consistency (**0 conflicts across 70 distinct guessed groups**), and runs a 3-point non-`assert` tamper self-test. Output is bit-for-bit identical across `PYTHONHASHSEED=1` and `PYTHONHASHSEED=999` under `python3 -O`.
6. **English translation notation.** Every `[NNNN]` hole (`278` marks) and `[?...]` context guess (`135` cipher-guess marks; plus `2` bare `[?]` unread clear-word marks in `442_445`) in `reading_*.md` has a 1-to-1 counterpart in `translation_*.md`, and nothing is supplied for any `[NNNN]` hole. Across chunks, guessed words in English appear in explicit bracket/label forms (`[?styr]ka [?strength]`, the Swedish `[?...]`, `[?Kejsar: Emperor]`, `{?seeks}` / `{Seraglio}`, hyphenated `[2317]-ns`, or `sö{t/?ker}` for a combined repair-and-guess on `446_447`).

## Word counts (`scripts/verify_code3.py`) and reading checker (`docs/_check_reading.py`)

| Chunk | Pages | Lines | Groups attested (`key.tsv` / raw EM) | `?`-edits | Raw cipher words | Verbatim (raw) | Verbatim excl. `?` (raw) | Rejoined words | Verbatim (rejoined) | Repaired | Guessed | Holes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `416_417` | 416R–417R | 45 | 374/391 (95.7% / 96.2%) | 2 | 183 | 164 (89.6%) | 157 (85.8%) | 174 | 155 (89.1%) | 2 | 7 | 10 |
| `418_421` | 418L–421R | 152 | 807/890 (90.7% / 92.2%) | 14 | 438 | 353 (80.6%) | 338 (77.2%) | 417 | 332 (79.6%) | 6 | 23 | 56 |
| `422_425` | 422L–425R | 152 | 1,315/1,387 (94.8% / 95.7%) | 5 | 687 | 605 (88.1%) | 599 (87.2%) | 686 | 604 (88.0%) | 12 | 12 | 58 |
| `426_429` | 426L–429R | 152 | 1,788/1,845 (96.9% / 97.3%) | 1 | 945 | 879 (93.0%) | 868 (91.9%) | 884 | 819 (92.6%) | 12 | 29 | 25 |
| `430_433` | 430L–433R | 152 | 1,739/1,804 (96.4% / 96.8%) | 0 | 947 | 877 (92.6%) | 866 (91.4%) | 885 | 815 (92.1%) | 6 | 11 | 53 |
| `434_437` | 434L–437R | 152 | 1,587/1,650 (96.2% / 96.7%) | 0 | 888 | 826 (93.0%) | 815 (91.8%) | 824 | 762 (92.5%) | 1 | 20 | 41 |
| `438_441` | 438L–441R | 152 | 1,263/1,293 (97.7% / 97.8%) | 7 | 668 | 625 (93.6%) | 615 (92.1%) | 638 | 596 (93.4%) | 13 | 14 | 16 |
| `442_445` | 442L–445R | 152 | 682/697 (97.8% / 98.3%) | 1 | 355 | 335 (94.4%) | 319 (89.9%) | 329 | 309 (93.9%) | 5 | 4 | 11 |
| `446_447` | 446L–447R | 68 | 473/484 (97.7% / 98.3%) | 4 | 255 | 239 (93.7%) | 222 (87.1%) | 238 | 222 (93.3%) | 5 | 9 | 2 |
| **Total** | **63 pages** | **1,177** | **10,028/10,441 (96.04% / 96.62%)** | **34** | **5,366** | **4,903 (91.4%)** | **4,799 (89.4%)** | **5,075** | **4,614 (90.9%)** | **62** | **129** | **272** |

- **Cyphersolver reading checker (`docs/_check_reading.py`, `lang/lexicons/sv.json.gz`):**
  - CLI (`python docs/_check_reading.py hopken1740_code3`, auto language detection): labels all 18 files (`decryption_*.txt` + `reading_*.md`) `not a reading` (clean share below 0.45), with per-file `reading_*.md` clean share ranging from `0.030` (`reading_446_447.md`) to `0.210` (`reading_426_429.md`), target summary `clean share 0.21, worst secret_relation_oct1740 0.21, shapes {'reading': 1}, translated 1/1`.
  - Fixed-language `score_text(lang='sv')` across all 9 `reading_*.md` files (9,419 words, 776 sentences, all `shape=reading`): per-file range `0.000` (`446_447`) to `0.200` (`426_429`), combined `57/776 = 0.073` (`hole_rate = 0.381`). For calibration, the repository's own contemporary Swedish chancery decipherment in `targets/hopken1740/reading_sv.txt` is also labelled `not a reading` (`0.091` CLI; `0.058`, `11/189`, `hole_rate = 0.400` under `score_text(lang='sv')`), because `sv.json.gz` is built from modern-orthography Biblical Swedish (which lacks 18th-century `w` spellings such as *wår*, *inwärtes*, *skrifwa* and chancery terms such as *Eders*, *Kongl*, *Majst*, *Riksens*, *Hof*, *relation*, *författning*).

## What the 63-page Secret Riksdag Relation says

- **`416R–417R` (Mandate and the lost 1739 report):** Answering the Chancery College order of 14 August 1740 for the forthcoming Riksdag, Höpken and Carlson explain that they had already dispatched a report on `1/12 April 1739` with the late Major Malcolm Sinclair (murdered in Silesia in June 1739); not knowing whether it ever reached Stockholm or was recovered with his seized papers, they restate the empire's general constitution before reporting subsequent changes.
- **`417R–422L` (Ottoman finances and military strength):** Survey of standing annual revenues (`Miri` under the Defterdar), the Sultan's private treasury (*Chasna*) inside the Seraglio, the Sultan's reluctance to advance private funds for war, standing forces (Janissaries, Spahis, Crimean and Budjak Tatars) and provincial levies. (Many exact treasury figures and troop counts remain `[NNNN]` holes because numeral code groups appear rarely in glossed dispatches.)
- **`422L–425R` (Military discipline, navy, Persia, and the Emperor):** Weaknesses in Ottoman military discipline and the decay of the fleet; peace with Persia (Nadir Shah) and the slowly approaching Persian ambassador; assessment of the Habsburg Emperor after the 1739 Peace of Belgrade.
- **`426L–429R` (Venice, Poland, Russia, and Sweden's alliance plan):** The Porte's waning regard for Venice and Poland; the deep, long-standing Ottoman hatred and contempt for Russia; review of the 1739 campaign and the strategic plan to reduce Russia within its borders.
- **`430L–437R` (The 1739 peace, French mediation, and the Villeneuve/Cangioni affair):** Detailed inside account of why the Porte concluded the 1739 peace with Russia, the envoys' sharp confrontation with French ambassador Villeneuve (and dragoman/agent Cangioni) over the mediation and the lack of Russian full powers, and why popular and ministerial hostility toward Russia remains unabated.
- **`438L–441R` (The Swedish–Ottoman defensive alliance, France, Maritime Powers, and Sicily):** The Porte's high esteem for King Fredrik I's firmness, the practical value and limits of the December 1739 Swedish–Ottoman defensive alliance, warnings against French insinuations at Stockholm, France's unique credit at the Porte, the declining influence of the Maritime Powers beyond their Levant trade, and the newly concluded peace and commercial treaty with the King of the Two Sicilies.
- **`442L–444R` (Ottoman commerce, mostly clear text):** Analysis of Ottoman trade principles and Swedish commercial prospects in the Levant, transitioning at `444R` to the character of the Ottoman ministry.
- **`444R–447R` (Portraits of the Sultan and ministers; closing):** Assessment of Sultan Mahmud I as a weak prince governed by the Kislar Aga (Chief Black Eunuch) and palace factions, intense rivalries between the Grand Vizier (a capable, well-informed minister) and the Reis Effendi (skilful and experienced, but driven by greed), and brief sketches of the Defterdar and lesser ministers; formal closing dated Constantinople, `20/31 October 1740`, signed by C. F. v. Höpken and E. Carlson.

## Transcription doubts

Checks were made by AI sessions on cropped Riksarkivet IIIF full-resolution images (`ffmpeg` half-page bands), cross-checked against `key.tsv` decodes and the untouched `blind_pass_*.txt` files; no human palaeographer has verified the images. Every one of the 34 post-decode digit revisions retains `?` in `transcription_*.txt` (enforced by `scripts/verify_code3.py`):

- `1338? -> 1388?` (416R_07 g10) - read: `tt` (`författning`); checked: image, decode, transcription; looped 8 misread as 3 in blind pass (already listed as alternative in blind-pass doubts; matches `417R_01` and `417R_12`).
- `1735? -> 1733?` (417R_18 g14) - read: `ste` (`inkomste-rne`); checked: image, decode, transcription; final digit 3/5 ambiguity flagged in blind pass (`1735` unattested, `1733=ste`).
- `1325 -> 1385?` (418L_03 g10) - read: `ri` (`förtäring`); checked: image, decode, transcription; looped 8 misread as 2 in blind pass (`1385=ri`).
- `2137? -> 2187?` (418L_04 g8) - read: `under` (`underhåld`); checked: image, decode, transcription; 3/8 ambiguity flagged in blind pass (`2187=under`).
- `2272 -> 2278?` (418L_09 g3) - read: `rik` (`konungariket`); checked: image, decode, transcription; chancery looped 8 vs 2 (`2278=rik`).
- `1672 -> 1678?` (418L_09 g5) - read: `e` (`konungariket`); checked: image, decode, transcription; chancery looped 8 vs 2 (`1678=e`).
- `1033 -> 1053?` (418L_16 g5) - read: `ra` (`arrenderade`); checked: image, decode, transcription; 3/5 ambiguity in third digit (`1053=ra`).
- `1742 -> 1748?` (418L_19 g4) - read: `n` (`årligen`); checked: image, decode, transcription; chancery looped 8 vs 2 (`1748=n`).
- `1162 -> 1168?` (418R_07 g14) - read: `te` (`ducate-r`); checked: image, decode, transcription; chancery looped 8 vs 2 (`1168=te`).
- `1742 -> 1748?` (418R_08 g8) - read: `n` (`presenterade`); checked: image, decode, transcription; chancery looped 8 vs 2 (`1748=n`).
- `1162 -> 1168?` (418R_08 g9) - read: `te` (`presenterade`); checked: image, decode, transcription; chancery looped 8 vs 2 (`1168=te`).
- `2272 -> 2278?` (418R_14 g10) - read: `rik` (`konungariket`); checked: image, decode, transcription; chancery looped 8 vs 2 (`2278=rik`).
- `2372 -> 2378?` (418R_17 g2) - read: `med` (`medfarna`); checked: image, decode, transcription; chancery looped 8 vs 2 (`2378=med`).
- `1322 -> 1328?` (418R_17 g4) - read: `rna` (`medfarna`); checked: image, decode, transcription; chancery looped 8 vs 2 (`1328=rna`).
- `1742 -> 1748?` (418R_19 g8) - read: `n` (`någon`); checked: image, decode, transcription; chancery looped 8 vs 2 (`1748=n`).
- `1612? -> 1618?` (420R_03 g14) - read: `ot` (`emot`); checked: image, decode, transcription; looped 8 vs 2 already flagged in blind pass (`1618=ot`).
- `1326 -> 1526?` (423R_02 g4) - read: `sta` (`kostar`); checked: image, decode, transcription; 3/5 ambiguity in second digit (`1526=sta`).
- `2823° -> 2825?°` (423R_07 g3) - read: `stand` (`tilstånd`); checked: image, decode, transcription; 3/5 ambiguity in final digit (`2825=stand`).
- `1612 -> 1618?` (424R_14 g12) - read: `ot` (`emot`); checked: image, decode, transcription; chancery looped 8 vs 2 (`1618=ot`).
- `1984 -> 1954?` (425L_04 g1) - read: `at` (`at släcka`); checked: image, decode, transcription; 8/5 ambiguity in third digit (`1954=at`).
- `1317 -> 1817?` (425L_08 g5) - read: `ad` (`förvissad`); checked: image, decode, transcription; 3/8 ambiguity in second digit (`1817=ad`).
- `1783 -> 1785?` (429L_02 g5) - read: `efter` (`efter den [?Pru]tska freden`); checked: image, decode, transcription; 3/5 ambiguity in final digit (`1785=efter`).
- `2382 -> 2388?` (438L_16 g10) - read: `vara` (`vara`); checked: image, decode, transcription; chancery looped 8 vs 2 (`2388=vara`).
- `1742 -> 1748?` (438L_19 g9) - read: `n` (`ifrån`); checked: image, decode, transcription; chancery looped 8 vs 2 (`1748=n`).
- `1008 -> 1005?` (438R_06 g2) - read: `s` (`portens`); checked: image, decode, transcription; 8/5 ambiguity in final digit (`1005=s`).
- `1922 -> 1928?` (438R_07 g1) - read: `in` (`ingåen`); checked: image, decode, transcription; chancery looped 8 vs 2 (`1928=in`).
- `1008 -> 1005?` (439L_06 g11) - read: `s` (`des`); checked: image, decode, transcription; 8/5 ambiguity in final digit (`1005=s`).
- `1566 -> 1568?` (439R_19 g1) - read: `fred` (`fred`); checked: image, decode, transcription; 6/8 ambiguity in final digit (`1568=fred`).
- `1223 -> 1225?` (439R_19 g3) - read: `si` (`sine`); checked: image, decode, transcription; 3/5 ambiguity in final digit (`1225=si`).
- `2329? -> 2389?` (445L_16 g3) - read: `samma` (`densamma`); checked: image, decode, transcription; looped 8 vs 2 already flagged in blind pass (`2389=samma`).
- `1956? -> 1958?` (446L_10 g1) - read: `ko` (`kom`); checked: image, decode, transcription; 6/8 ambiguity flagged in blind pass (`1958=ko`).
- `1366? -> 1360?` (446R_11 g11) - read: `ba` (`uppenba[?rt]`); checked: image, decode, transcription; 6/0 ambiguity flagged in blind pass (`1360=ba`).
- `1369? -> 1389?` (446R_15 g10) - read: `af` (`af-`); checked: image, decode, transcription; 6/8 ambiguity flagged in blind pass (`1389=af`).
- `2376? -> 2378?` (447L_15 g9) - read: `med` (`medel`); checked: image, decode, transcription; 6/8 ambiguity flagged in blind pass (`2378=med`).
- `1739` (435L_16, `den [2106] [2915] [1739] mera än [2212] månader derefter`) - read: kept as unread hole `[1739]`; checked: image, decode, transcription; digits `1739` are confirmed on `R0003582_00435` and almost certainly represent the clear-text calendar year 1739 (day, month, year), cautiously kept out of `CLEAR_YEARS` so the group counts remain conservative.
- `102 additional ?-flagged groups kept as read in blind pass` (416R–447R, see `about_reading_*.md`) - read: kept as transcribed; checked: image, decode, transcription; blind-pass uncertainties (mostly 3/8, 5/8, 2/8, 6/0, or ink smudges) whose blind reading already produced valid attested words or remained unattested either way.
- `Clear-text cursive doubts` (61 post-decode clear-text revisions across 56 lines, including `af`/`och` glyph ambiguity on 417L–417R, `neml:` ×3 on 445R, `för det tredie` on 440L_06, `wij → ej` on 437R_19, `fördelaktig → förhatlig` on 429L_16, and `?`-marked clear Swedish words on `426L–444R`) - read: kept with `?` where still uncertain, corrected where crop + syntax forced a reading (all logged in `about_reading_*.md`); checked: image, decode, transcription; 18th-century Swedish chancery hand checked on half-page crops by AI sessions only.

## Remaining gaps

- 413 unattested cipher group occurrences (3.96% of 10,441 groups; 205 distinct groups: 160 occurring only 1–2×, mostly enciphered treasury/military numerals, and 45 occurring 3+× such as `2317` ×19, `1634` ×13, `2012` ×12, `1768` ×9) producing 272 words with unread groups (278 `[NNNN]` marks) and 129 guessed words (135 `[?...]` marks; 70 distinct guessed groups, 0 cross-chunk conflicts) - blocker: open-codes; these groups do not appear in the 10,852 aligned glossed groups across `R0003582` and `R0003637` and are deliberately kept out of `key.tsv`. Additional glossed Code 3 dispatches in other *Diplomatica Turcica* volumes (e.g., `I/9/25–28`) could attest further groups.
- 62 marked repairs (`{key/read}` or `{+x}`) across 5,366 raw cipher words - blocker: open-codes; encipherer slips, rare homophones, or single-attestation EM values (e.g., `1221 = correspond` vs *det* on `417R_16`, `1727 = dechiffrera` vs *dne* on `417R_05`).
- 136 `?`-flagged digit readings (including the 34 post-decode revisions) and `?`-flagged clear-text cursive readings across 63 page sides - blocker: illegible; ink blots, gutter curvature, and the scribe's looped `8`/`2` and `3`/`5` forms.
- Independent human palaeographer verification of the 63-page transcription, Swedish reading, and English translation - blocker: needs-physical-access; all image readings and audits were performed by AI sessions only.

## Escalation

- [x] siblings - Surveyed `I/9/21` (`R0003582`, finding May 1741, June 1740, and July 1740 glossed Code 3 dispatches) and extended across volumes into `I/9/28` (`R0003637`, catalogue 2244, finding 4,293 additional glossed Code 3 groups across Sept–Dec 1742, which raised attestation on the bare October 1740 relation to 96.04%).
- [x] clear-pages - Verified that all 63 page sides of `R0003582` `416R–447R` carry no interlinear gloss; transcribed all interspersed clear Swedish text (including the extended clear commercial section on `442L–444R`). After all 9 blind passes were SHA-256 frozen, noted an earlier clear `1/12 April 1739` report in `I/9/23` (`R0003592`, catalogue 2241) and cross-referenced `targets/hopken1739`'s `rel5_p114r_p120r` (`1/12 April 1739`, `R0003582` `114R–120R`) — neither was transcribed or used as a crib.
- [x] known-keys - Checked all three existing Höpken–Carlson targets: `targets/hopken1735` (`0/115` shared groups agree with `key.tsv`), `targets/hopken1739` (`1000–1749`), and `targets/hopken1740` (`1006–1915`); none fits Code 3, and Code 3 directly explains the unworked 2959-range code noted on `R0003637` image 482 in `targets/hopken1740/profile.json` (`Castellane = 1531 1733 1442 1034 1182`).
- [x] print - Searched for printed editions or modern decipherments of Höpken & Carlson's 20/31 October 1740 Secret Riksdag Relation: none found. Identified the separate 2-digit cipher on `R0003582` images `282–293` as the already-printed Dec 1739 Latin Swedish–Ottoman defensive treaty (Wenck 1781, pp. 504–518).
- [x] key-rebuild - Rebuilt the key iteratively from May 1741 (`key_frozen_1741.tsv`, 399 groups), tested blind held-out on June 1740 (`p <= 0.0020`) and Sept–Dec 1742 (`p <= 0.0020`), then rebuilt across all 12 EM glossed TSVs (10,852 aligned groups) via `scripts/build_code3_key.py` into `key_raw_em_v4.tsv` (699 entries) and curated strictly gloss-attested `key.tsv` (665 entries).
- [x] retry - Re-decoded and polished all 9 chunks (`416R–447R`) across four key iterations (`v1`→`v4`), five independent AI audit passes and one independent adversarial AI audit, achieving 0 unmarked departures across 1,177/1,177 lines and 0/70 cross-chunk guess conflicts.

## Archival disclosures, prior art, and image terms

- **Earlier `1/12 April 1739` reports (`R0003592`, catalogue 2241, and `targets/hopken1739` `rel5_p114r_p120r`):** While surveying neighboring *Diplomatica Turcica* volumes *after* all 9 blind passes of `416R–447R` were SHA-256 frozen, we spotted Höpken & Carlson's earlier `1/12 April 1739` report (the one they feared lost with Major Sinclair on `417L–417R`) in cleartext in volume `I/9/23` (`R0003592`, e.g. image `340`). Note also that `targets/hopken1739` already lists a Relation No. 5 dated `1/12 April 1739` in `R0003582` itself (`114R–120R`, `rel5_p114r_p120r`). We deliberately did **not** transcribe, compare, or crib from either `R0003592` or `rel5_p114r_p120r`; moreover, the entire second half of the October 1740 relation (events after April 1739, including the Peace of Belgrade, the December 1739 Swedish–Ottoman defensive alliance, the 1740 Sicilian treaty, and the autumn 1740 ministerial portraits) post-dates April 1739.
- **Volume `R0003582` survey footnotes:** Images `282–293` use a separate 2-digit cipher encoding the already-printed Dec 1739 Latin treaty (F. A. W. Wenck, *Codex iuris gentium recentissimi*, vol. 1, 1781, pp. 504–518). Bare spreads `382–390`, `408–415`, `466–471`, and `503–511` in `R0003582` are duplicate copies of glossed dispatches present in the same volume. Key and decode of that two-digit cipher on images 288L and 293LR (issue #2534, 17 Dec 2026): `../hopken1739_treaty2digit/`.
- **Image sources and terms of use:** All manuscript images were fetched from Riksarkivet's open public IIIF service (`https://lbiiif.riksarkivet.se/arkis!R0003582/manifest`, `https://lbiiif.riksarkivet.se/arkis!R0003637/manifest`, full-size `.../full/max/0/default.jpg`; viewer `https://sok.riksarkivet.se/bildvisning/R0003582_00416` through `_00447`). These are 18th-century Swedish state diplomatic records (1740–1742, out of copyright) served openly via Riksarkivet's public data APIs (`https://riksarkivet.se/psidata`; API terms at `https://sok.riksarkivet.se/data-api/api/anvandarvillkor-api`, stating no authentication required and digitized records mostly marked Public Domain Mark 1.0); note that the IIIF manifest JSON itself omits a `rights` field. No image files are committed to git.

## Independent audits

Five independent AI audit rounds plus one independent adversarial AI audit reviewed `key.tsv`, `verify_code3.py`, `build_code3_key.py`, `marked_*.txt`, `reading_*.md`, `translation_*.md`, `about_reading_*.md`, `NOTES.md`, `profile.json`, and spot-checked crops. All critical, moderate, and minor findings were resolved and re-verified, including: splitting `NNNN000` enciphered numerals (`2134000`, `2952000`, `2283000`), removing all speculative fills at `[NNNN]` holes so nothing is supplied for any hole, fixing 12 Swedish→English mistranslations, adding `targets/hopken1735` (`0/115` shared groups agree) and `hopken1739` Relation No. 5 cross-references, fixing clear-text misreads (`neml:` ×3 on `445R`, `437R→438L` join, `440L_06 för det tredie`, `Wij` ×15 in `430–433`, `samt`, `at här uprepa`, `alla`), fixing `1069 = y` (solving `430L_06` *nöyactige svar*), dropping 7 unused EM spill-over singletons from `key.tsv`, and cleaning all `about_reading_*.md` summaries and counts. All checks were by AI sessions only; no human palaeographer has reviewed the images.

## Files and verification

- `key.tsv` (665 strictly gloss-attested groups, v4), `key_frozen_1741.tsv` (399 groups, May 1741 only), `key_raw_em_v4.tsv` (699 raw EM entries).
- `FROZEN.sha256` (all 25 frozen SHA-256 checksums).
- Glossed training, held-out, and excerpt TSVs (12 EM inputs + 1 excerpt file): `train_A_493_495.tsv` – `train_D_500_502.tsv`, `heldout_1740_365_367.tsv`, `train_jul1740_B.tsv`, `train_jul1740_remaining.tsv`, `train_1742_A.tsv` – `train_1742_E.tsv`, plus `gloss_369_374_excerpts.tsv`.
- Bare October 1740 Secret Riksdag Relation (9 chunks: `416_417`, `418_421`, `422_425`, `426_429`, `430_433`, `434_437`, `438_441`, `442_445`, `446_447`): `blind_pass_<c>.txt`, `transcription_<c>.txt`, `decryption_<c>.txt`, `marked_<c>.txt`, `reading_<c>.md` (Swedish), `translation_<c>.md` (English), `about_reading_<c>.md` (summary, post-decode changes, doubts).
- `scripts/verify_code3.py` (deterministic standard-library verifier; Python 3.9+) and `scripts/build_code3_key.py` (monotonic EM + Viterbi key builder).

Reproduce deterministic verification and key rebuilds (standard library only, from repo root):

```bash
PYTHONHASHSEED=1 python3 -O targets/hopken1740_code3/scripts/verify_code3.py --shuffles 500 --seed 42 > /tmp/v1.out
PYTHONHASHSEED=999 python3 -O targets/hopken1740_code3/scripts/verify_code3.py --shuffles 500 --seed 42 > /tmp/v999.out
diff -u /tmp/v1.out /tmp/v999.out

# Rebuild frozen 1741 seed key (byte-for-byte identical to key_frozen_1741.tsv):
python3 targets/hopken1740_code3/scripts/build_code3_key.py \
  --train targets/hopken1740_code3/train_A_493_495.tsv targets/hopken1740_code3/train_B_496_497.tsv \
          targets/hopken1740_code3/train_C_498_499.tsv targets/hopken1740_code3/train_D_500_502.tsv \
  --out-key /tmp/rebuilt_frozen_1741.tsv --out-align /tmp/rebuilt_frozen_1741.txt

# Rebuild 12-file raw EM key (matches all 699 values of key_raw_em_v4.tsv; 3 tally/status diffs on 1522, 2531, 2909):
python3 targets/hopken1740_code3/scripts/build_code3_key.py \
  --train targets/hopken1740_code3/train_A_493_495.tsv targets/hopken1740_code3/train_B_496_497.tsv \
          targets/hopken1740_code3/train_C_498_499.tsv targets/hopken1740_code3/train_D_500_502.tsv \
          targets/hopken1740_code3/heldout_1740_365_367.tsv targets/hopken1740_code3/train_jul1740_B.tsv \
          targets/hopken1740_code3/train_jul1740_remaining.tsv targets/hopken1740_code3/train_1742_A.tsv \
          targets/hopken1740_code3/train_1742_B.tsv targets/hopken1740_code3/train_1742_C.tsv \
          targets/hopken1740_code3/train_1742_D.tsv targets/hopken1740_code3/train_1742_E.tsv \
  --out-key /tmp/rebuilt_raw_em.tsv --out-align /tmp/rebuilt_raw_em.txt
```

## Tools and credit

- **Tools:** AI sessions under the contributor's direction (orchestration and verification; transcription, decoding and translation; independent audits). The image readings have been checked by AI sessions only.
- **Credit:** Amund S. Erichsen (`@uppla`).

## Maintainer review (round 20, 7 Dec 2026)

- `scripts/verify_code3.py --shuffles 500 --seed 42` re-run: every strict check PASS; both held-out tests 0/500 shuffles at or above the real score (June 1740 411/621, Sept-Dec 1742 2,859/4,293); grand total 4,614 of 5,075 rejoined cipher words verbatim (0.909), 4,510 (0.889) when the words resting on `?`-flagged digits are left out.
- The claim that Code 3 is none of the three earlier Höpken-Carlson codes was checked: `key.tsv` agrees with `targets/hopken1739/key.tsv` on 0 of 99 common groups and with `targets/hopken1740/key.tsv` on 3 of 151. `key_frozen_1741.tsv` gives *ca-ste-ll-a-ne* for 1531 1733 1442 1034 1182, the Castellane groups noted on image 482 of R0003637 in `targets/hopken1740/profile.json`.
- Image `R0003582_00430`, lines 1-4 of 430L, compared with `transcription_430_433.txt`: the groups agree. The rest of the 10,441 groups were not compared with the images here.
- Class: read in part (0.909 or 0.889, under 0.95), grade B. The AI tool names and versions the contributor listed were replaced by a generic description in `NOTES.md` and `profile.json`; `conditions.attack` was changed from "archive decipherment" to "known plaintext" (the key came from glossed pages of the same code, none of this document). The contributor's held-out tests stand beside the statistical test run at the write-up (7 Dec 2026): `validation.tsv` was made by applying `key.tsv` mechanically to the 9,916 four-digit groups of the report that it values (399 left out), and `python docs/_validate.py hopken1740_code3 --write` scored it with `sv-modern` (a 1800-1920 Swedish letter model, later than the 1740 text): reading -2.415 per letter, random keys -4.148 (z 12.6), key annealed onto shuffled ciphertext at best -2.590, verdict pass, recorded as `outcome.validation`. That tests whether the key's output reads as Swedish better than a fitted key, not the transcription. The site page is `docs/hopken1740-code3.html` (a hyphen, because the checker's slug pattern does not accept an underscore); the folder keeps its name.
- Catalogue 1771 is a whole 568-image volume and 2244 a second one; this target reads 63 page sides of 1771.

## Added pages of vol. I/9/28, R0003637 (catalogue 2244, W. Williams, 21 Dec 2026)

Three 1742 despatch pages that carry no gloss, read with `key.tsv` of this folder. The key is the work of uppla and is not changed. Each page has its own sub-folder `addendum_2026-12-21_R0003637_<image>/`.

| image | date | groups | words read | state | what it says |
|---|---|---|---|---|---|
| 00198 | 8/19 April 1742, despatch no. 6 | 230 | 118 of 122 (96.7 %) | read | Höpken tells the Khan (apparently the Khan of Crimea, then at Constantinople) that the Porte is bound to help Sweden and that Russia must not get her hands free; the Khan agrees, lays the Porte's delay on the times, and promises to press the Swedish case with the Grand Vizier the next day. |
| 00246 | 10/21 May 1742, despatch no. 9 | 115 | 50 of 52 (96.2 %) | read | The Persian troubles take all the Grand Vizier's attention; the Porte only waits to settle them before turning her power to weakening Russia, and meanwhile means to help the King of Sweden with money. |
| 00378 | 10/21 July 1742, signed Edv. Carlson | 88 | 42 of 44 (95.5 %) | read | Carlson says most foreign ministers will write that war with Persia is certain, partly from poor information and partly from interest; his own account comes from the best source; Ekeblad in Paris has word that war was already declared by 24 May. |

Words with a bracketed part count as holes. Two blind AI readers and a tie-breaker transcribed each page (`transcription_blind_frozen.txt`); every group was then compared with the scan again, and each sub-folder's NOTES.md lists what that changed. The page's own replay reproduces: `python3 docs/_replay.py hopken1740_code3/addendum_2026-12-21_R0003637_<image> --check`. outcome.fraction_read of this target is left as it was; it counts the earlier documents.

The values in each `key_additions.tsv` come from context only; they are bracketed in the reading and not used by the replay.

For the owner of the key: 1452 has the value "hvadtry". Its only gloss (train_1742_E.tsv, 555R_08, "hvad trygghet") and its two places here, efter[try]ck and [try]gghet, fit "try". 1565 "serali" rests on one gloss and reads oddly on image 00378. key.tsv is not changed.

### Transcription doubts on the added pages

- 00198: 2824 (198R L02 g3) - read: 2824; checked: image, decode, transcription; both blind readers had 2624 and flagged 6 or 8.
- 00198: 1867 (198L L07 g7, L09 g3) - read: 1867; checked: image, decode, transcription; one reader had 1267, the tie-breaker 1867.
- 00198: 2243 (198L L01 g4) - read: 2243; checked: image, decode, transcription; blot on the last digit, both readers agree.
- 00198: 1978 (198R L07 g10) - read: 1978; checked: image, decode, transcription; one reader had 1976, the tie-breaker 1978.
- 00246: 2824 (246R L15 g13) - read: 2824; checked: image, decode, transcription; cut off in one reader's strip, clear on the full scan.
- 00246: 1377 (246L L10 g4) - read: 1377; checked: image, decode, transcription; both readers agree; not in the key.
- 00246: 1802 (246R L18 g8) - read: 1802; checked: image, decode, transcription; both readers agree; not in the key.
- 00378: 1928 (L01 g5) - read: 1928; checked: image, decode, transcription; one reader had 1926, the tie-breaker 1928.
- 00378: 1452 (L11 g3) - read: 1452; checked: image, decode, transcription; ink clear; the key's value "hvadtry" is doubtful (see gaps).
- 00378: 1565 (L13 g9) - read: 1565; checked: image, decode, transcription; both readers agree; the key has "serali" from one gloss.

### Remaining gaps on the added pages

- 00198: 2391 (198L L14, a word before "af någon annan") - blocker: open-codes; not in the key and the sense does not fix it.
- 00198: 1577 in in[bro]tt and 2101 in [puissan]ce (198L L08, L15) - blocker: open-codes; values from context only, bracketed.
- 00198: 1452 in efter[try]ck (198R L06) - blocker: open-codes; the key has "hvadtry"; its only gloss (train_1742_E.tsv, 555R_08, "hvad trygghet") fits "try" alone.
- 00246: 1377 in o[mö]geligit (246L L10) - blocker: open-codes; value from context only.
- 00246: 1802 in bi[spri]nga (246R L18) - blocker: open-codes; value from context only.
- 00378: 1452 in [try]gghet (L11) - blocker: open-codes; the key has "hvadtry"; its only gloss (train_1742_E.tsv, 555R_08, "hvad trygghet") fits "try" alone.
- 00378: 1565 "[serali]" (L13) - blocker: open-codes; one gloss only; "the best and surest seraglio" is odd Swedish and may hide another word.

## Added 25 December 2026: 11 more bare images (agp1p7)

Transcribed, read and translated by agp1p7 with AI agents, with the key of this folder unchanged. Each PR came as a folder of its own; they are filed here because the code is the same. A word counts as read only if the key gives all of it and it is a word. The headline count of this folder does not include them.

| Image | Date (as given) | Cipher words read | State | Folder | PR |
|---|---|---|---|---|---|
| R0003637_00199 | 1742-04-19 | 116 of 132 (87.9%) | read in part | `addendum_2026-12-25_R0003637_00199/` | #3802 |
| R0003637_00200 | 1742-04-19 | 132 of 140 (94.3%) | read in part | `addendum_2026-12-25_R0003637_00200/` | #3808 |
| R0003637_00247 | 1742-05-21 | 83 of 93 (89.2%) | read in part | `addendum_2026-12-25_R0003637_00247/` | #3807 |
| R0003637_00201 | 1742-04-19 | 98 of 105 (93.3%) | read in part | `addendum_2026-12-25_R0003637_00201-00249/` | #3896 |
| R0003637_00202 | 1742-04-19 | 40 of 44 (90.9%) | read in part | `addendum_2026-12-25_R0003637_00201-00249/` | #3896 |
| R0003637_00248 | 1742-05-21 | 95 of 104 (91.3%) | read in part | `addendum_2026-12-25_R0003637_00201-00249/` | #3896 |
| R0003637_00249 | 1742-05-21 | 17 of 18 (94.4%) | read (short-text floor) | `addendum_2026-12-25_R0003637_00201-00249/` | #3896 |
| R0003637_00188 | 1742-06-29 | 32 of 34 (94.1%) | read (short-text floor) | `addendum_2026-12-25_R0003637_00188-00373/` | #3911 |
| R0003637_00371 | 1742-07-21 | 135 of 141 (95.7%) | read | `addendum_2026-12-25_R0003637_00188-00373/` | #3911 |
| R0003637_00372 | 1742-07-21 | 111 of 120 (92.5%) | read in part | `addendum_2026-12-25_R0003637_00188-00373/` | #3911 |
| R0003637_00373 | 1742-07-21 | 76 of 84 (90.5%) | read in part | `addendum_2026-12-25_R0003637_00188-00373/` | #3911 |

The signs were not compared with the scans in the review: the Riksarkivet image server answered 503. Team CIARA (Claude Opus 5.5, no person; issue #4129, 26 Dec 2026) then copied the first 40 groups of image 00371 and the first 40 of 00372 from the scans before opening this folder: 79 of 80 agree. At 372L03, group 14, that copy has 1508 with 1502 as second reading; on a second look 1502 stands. No other group was compared. The transcription doubts are in the NOTES of each addendum.

### Remaining gaps on the images added on 25 December

- R0003637_00199: 16 word(s) with an open code or not read as the key gives them - blocker: open-codes; See `addendum_2026-12-25_R0003637_00199/NOTES.md`.
- R0003637_00200: 8 word(s) with an open code or not read as the key gives them - blocker: open-codes; 5 bracketed words and the three words of 'et dehl timat', which the contributor marks as conjecture and which give no sense. See `addendum_2026-12-25_R0003637_00200/NOTES.md`.
- R0003637_00247: 10 word(s) with an open code or not read as the key gives them - blocker: open-codes; See `addendum_2026-12-25_R0003637_00247/NOTES.md`.
- R0003637_00201: 7 word(s) with an open code or not read as the key gives them - blocker: open-codes; 3 bracketed words and bode, ngerska, ngern, dessengf, which are not words as the key gives them. See `addendum_2026-12-25_R0003637_00201-00249/NOTES.md`.
- R0003637_00202: 4 word(s) with an open code or not read as the key gives them - blocker: open-codes; 1 bracketed word and apyiera, mier, obl, which are not words as the key gives them. See `addendum_2026-12-25_R0003637_00201-00249/NOTES.md`.
- R0003637_00248: 9 word(s) with an open code or not read as the key gives them - blocker: open-codes; 5 bracketed words and audiencenrna, ngerska, ngerns and 'n' (in 'den sida n'), which are not words as the key gives them. Three digits of this page were changed with the key in view (contributor's NOTES). See `addendum_2026-12-25_R0003637_00201-00249/NOTES.md`.
- R0003637_00249: 1 word(s) with an open code or not read as the key gives them - blocker: open-codes; igvisera is not a word as the key gives it. Short-text floor used. See `addendum_2026-12-25_R0003637_00201-00249/NOTES.md`.
- R0003637_00188: 2 word(s) with an open code or not read as the key gives them - blocker: open-codes; Short-text floor used. See `addendum_2026-12-25_R0003637_00188-00373/NOTES.md`.
- R0003637_00371: 6 word(s) with an open code or not read as the key gives them - blocker: open-codes; See `addendum_2026-12-25_R0003637_00188-00373/NOTES.md`.
- R0003637_00372: 9 word(s) with an open code or not read as the key gives them - blocker: open-codes; See `addendum_2026-12-25_R0003637_00188-00373/NOTES.md`.
- R0003637_00373: 8 word(s) with an open code or not read as the key gives them - blocker: open-codes; 5 bracketed words and sor, entretipareraden, redeclareratsig, which are not words as the key gives them. See `addendum_2026-12-25_R0003637_00188-00373/NOTES.md`.

## Added spreads of vol. I/9/28, R0003637, Despatch no. 9 (catalogue 2244, F.-Y. Wang / agp1p7, 25 Dec 2026)

Four bare (unglossed) spreads of Edvard Carlson's Constantinople Despatch no. 9 (`Doublette`, `10/21 May 1742`, preceding `00246`), read with `key.tsv` of this folder unchanged (`uppla`, PR #1428). Files live in `addendum_2026-12-25_R0003637_00231-00244/`.

| image | date | groups | words read | state | what it says |
|---|---|---|---|---|---|
| 00231 | 10/21 May 1742, despatch no. 9 | 183 | 83 of 86 (96.5 %) | read | The Khan presses the Porte to honor the Swedish alliance; the Grand Vizier pleads the Persian crisis; when alone with the Sultan, the Khan warns against the Vizier's conduct, leading to the Vizier's sudden deposition, exile to Rhodes, and the recall of Ali Pasha; Carlson compliments the Kaymakam and asks him to safeguard Swedish interests. |
| 00236 | 10/21 May 1742, despatch no. 9 | 224 | 106 of 113 (93.8 %) | read in part | The Khan refuses to strip his own lands to watch Shah Nadir, distrusts Russia, and promises to create occasions for a Porte-Russia rupture; Carlson takes leave of the Khan (receiving a horse); Ali Pasha enters Constantinople and tells Carlson's dragoman that the Swedish friendship is his own handiwork. |
| 00240 | 10/21 May 1742, despatch no. 9 | 292 | 129 of 142 (90.8 %) | read in part | Carlson informs the French Ambassador of Kalmyk/Cossack orders for Finland; the Ambassador's first audience with Ali Pasha is cut short by the Reis Effendi as purely congratulatory; Carlson reassures him this is rather a good than a bad sign of the Vizier's secrecy, and sounds out his friends before his own audience on the 5th. |
| 00244 | 10/21 May 1742, despatch no. 9 | 85 | 28 of 33 (84.8 %) | read in part | Assessment of Shah Nadir's designs and Ali Pasha's cautious handling of the Persian frontier, counter-ordering European troops and relying on Asiatic forces while Shah Nadir pushes into Dagestan toward the Black Sea. |

Every word containing brackets counts as not read. All 20 places where the initial reading departed from literal key output were re-checked against the 3000 px scans (`addendum_2026-12-25_R0003637_00231-00244/NOTES.md` lists the 7 scan/segmentation fixes and the 12 places where the scan confirms the digits and the literal key output is kept in brackets with explicit guesses). Replay reproduces: `python3 docs/_replay.py hopken1740_code3/addendum_2026-12-25_R0003637_00231-00244 --check` (`0.0%` unmarked, `768/768` mapped units exact). Control (`control.py`, 5,000 trials against `lang/lexicons/sv.json.gz`, `seed=17420521`): `z = +3.972`, `0/5,000` exceedances (`p = 0.0002`). `outcome.fraction_read` of this target is left unchanged.

For the owner of the key: `2250` has single-gloss value `baschare` in `key.tsv`; on `244L05` (`[1164: ?]li [baschare] anser`) it fits `bascha` alone. `key.tsv` is not changed.

The signs were not compared with the scans in the review of #3921: the Riksarkivet image server answered 503. The scan checks named here are the contributor's.

### Remaining gaps on these four images

- R0003637_00231, 00236, 00240, 00244: 3, 7, 13 and 5 words with an open code or not read as the key gives them - blocker: open-codes; See `addendum_2026-12-25_R0003637_00231-00244/NOTES.md`.
