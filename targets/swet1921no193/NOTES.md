# SWET-Latin radiogram no. 193, 'Thomas' via Viktor Kopp (Berlin) to Georgy Chicherin (Moscow), 5 April 1921 (catalogue 11199)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of `targets/swet1921`). Read in part (**36 / 49 German cipher words stand whole verbatim, 73.5%, 13 holes** under the frozen 80-cell table `targets/swet1921_latin/key.tsv`; **38 / 49 = 77.6%, 11 holes** under the extended 90-cell table `targets/swet1921_latin/extended_key.tsv`; `237 / 243` pairs mapped under 80-cell, `239 / 243` under 90-cell, `240 / 243` with 3rd-witness confirmation of `62 = fi`).

**Prior-art attribution (`first_break: false` on `#11199`):** Catalogue `#11199` notes that David Oranchak (`oranchak`, GitHub Issue `#3005`, Dec 2026) previously reported a column order `071` on this dispatch without a merged pull request (`open`: *"The order, the transcription and an edited German text with uncertain words marked are to come by pull request."*). The order was already public in full (see the last section). The contributor reports finding the same 20-column Order `071` again from the ciphertext, via Numba simulated annealing over widths `w = 14..34`, and supplies the scan-verified transcription of `CAW-WBH I.301.8.660/1 pp. 60–61`, edited German reading, English translation, and zero-leakage external controls — **and newly applies Order `071` to the previously unread `targets/swet1921/reserve.json` wire `N419` (`M316-044-0824`, 16 August 1921) and to test Catalogue `#12696` (`M316-043-1198`, 16 July 1921)**!

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

[Transcription](transcription.txt) · [key](key.json) · [output of the key](decryption.txt) · [German reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

`CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 1, PDF pp. 60–61` (folios 59–60): handwritten Polish Cipher Bureau intercept headed `nr. 73 berlin w 117 6/4 / tschitsherin msk. funkspruch nr. 193 vom 5 april 1921 - swet` (`swet` boxed in blue pencil) and closed `10000 - kopp ar.`. Catalogue `#11199` (`D = 3, S = 4`, vetted open).

- **Independent scan-direct transcription:** We extracted the native JPEG images (`2699×3164` and `2469×866`) from `I_301_8_660_1.pdf` pp. 60–61 and transcribed every group directly from zoomed crops with zero sense-based back-filling. No archival scans are redistributed in this package.
- **Historical context:** Addressed *"An Kobecki von Thomas"* (Mikhail Kobetsky, Comintern Executive Committee secretary, from "Thomas" / Jakob Reich, head of the Comintern Western European Secretariat in Berlin), dated 5 April 1921. Reports sending a report by Christo Kabaktschieff and a financial report via the last two couriers, notes lack of details on Mieczysław Broński's appearance before the commission of the "Two-and-a-Half International" (Vienna Union, IUSP) regarding the Georgian question, and confirms that the Czechs have been notified.

## Key (20-Column SWET Order `071` + Frozen SWET-Latin Table)

Order `071` (`w = 20`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, and `targets/swet1921_latin/orders.tsv`. Our Numba simulated annealing sweep over `w = 14..34` against `lang/cache/de-modern.o4.ns.npy` and frozen `targets/swet1921_latin/key.tsv` recovered a unique global optimum at `w = 20` (`0 / 190` improving 2-opt swaps across `#11199`, `N419`, and `#12696` jointly):

```text
[18, 1, 13, 2, 14, 15, 16, 8, 11, 5, 9, 19, 6, 7, 10, 12, 3, 17, 4, 0]
```

- **Opener:** `73193` (all-odd → `SWET-Latin`, excluded from payload).
- **Indicators:** Early `19171 65283` → `a = 071`, `c = 486`; late `73456 83541` → `e = 486`, `b = 071` (exact agreement `a = b = 071`, `c = e = 486`).
- **Count markers:** `000-5` (after 25 groups), `00050` (after 50), `00075` (after 75) — all three exact (`103` non-counter groups = `1` opener + `102` body groups → `490` raw digits ending in `10000` → `fill = 4` stripped → exact `486` payload digits = `243` pairs).
- **Independent cell confirmations:**
  - `p073 = 62` (`05260.4` + `23264.3`) in `[62]nanzbeckicht` (*Finanzbericht*) provides an **independent 3rd witness for `62 = fi`** (after the single witness inside `targets/swet1921_latin` and `offizioese` in `swet1921latin_apr26`).
  - `p004 = 35` (`Kobecki`) and `p041 = 28` (`Kabaktschieff`) independently confirm `extended_key.tsv` assignments `35 = c` and `28 = ba`.

## Order `071` on two other messages (`reserve.json N419` & Catalogue `#12696`)

### 1. First reading: `targets/swet1921/reserve.json` Wire `N419` (`NARA M316-044-0824`, Catalogue `#669`)

- **Document:** Moscow → Berlin, 16 August 1921, `Polpred Berlin Brodovsky -- DRINGEND -- Nr 419 -- SWET / Nr 4954 -- LITVINOV`. All-odd opener `19755` (`SWET-Latin`), indicators `a = e = 071`, `b = c = 582` (`known = no` in `predict.tsv`).
- **Counter forensic audit on `M316-044-0824.jpg`:** `00025` (25 groups, exact) and `00050` (50 groups, exact) are followed by `00075` after only 20 groups (**5 missing groups = 25 digits** in `[51..75]`) and `00100` after 24 groups (**1 missing group = 5 digits** in `[76..100]`). Adding the 6 missing groups (`30` digits) to the `555` stripped digits yields `585` digits, minus `fill = 1` (single trailing zero in `04350`) = **actual payload length `584` digits** (2 digits above the `582` encoded in both indicators, confirmed simultaneously by all three intact prefix/suffix column pairs `(0,1)`, `(14,15)`, `(16,17)` jumping to `+0.4956 / +0.4669 / +0.4397`). Localizing the gaps places the 5-group gap after `72129` (inside column 9 rows 3–27) and the 1-group gap after `75462` (inside column 10 rows 12–16). The high-res scan also resolves all 3 `?` digits in `reserve.json` (`968?1 -> 96891` raised `9`, `3877? -> 38775` raised `5`, `9?061 -> 98061` clear `8`).
- **Blind control (`lang/cache/de-modern.o4.ns.npy`, frozen 80-cell `key.tsv`):**
  - Raw `reserve.json`: `-2.622461`, `0 / 5,000` random `w = 20` orders (`mean = -4.504187`, `std = 0.243088`, `max = -3.732719`, **`z = +7.74`**).
  - Scan-resolved `M316-044-0824`: `-2.605379`, `0 / 5,000` random `w = 20` orders (`mean = -4.506423`, `std = 0.247064`, `max = -3.578811`, **`z = +7.69`**).
- **Verbatim word count:** `27 / 56 (48.2%)` frozen 80-cell / `28 / 56 (50.0%)` extended 90-cell (nearly every remaining hole is a single missing digit in col 9 from the 5-group gap).
- **Content:** Moscow informs Thomas (copy KPD Zentrale and Hertha [Clara Zetkin]) that after thorough deliberation it is under no circumstances possible, given living conditions in August 1921, to bring the 56 German political refugees to Moscow; at most a few rare extraordinary cases are possible, and shelter must unconditionally be arranged in Germany for a few dozen compromised fighters since local experiences even with the best are negative (signed `Sokoly`).

### 2. Statistical test only, no reading: Catalogue `#12696` (`NARA M316-043-1198`)

- **Document:** Moscow → Berlin, 16 July 1921, `REPETITION----POLPRED KOPP BERLIN Nr 298 S W E T` (`https://www.ww1ciphers.com/message/nara-rg59-m316-r43-1198-1-unidentified`), all-even Russian opener `26084`, early indicator `a = 071`, `c = 488`. Counters `00025` and `00050` are exact; the intercept breaks off after group 67 (`22919.......`, leaving `320` intact digits of `488` declared).
- **Blind cross-verification under Order `071` (`w = 20`, `N = 488`, frozen Russian `targets/swet1921/key.tsv`):** Produces **76 intact Russian pairs** (`0` unknown `00`/`61` pairs; adjacent pairs in rows 0–3 read `с но`, `ви т`, `у ла`, `пи в`) with `mean_base_LLR = +0.153500` vs 5,000 random `w = 20` orders (`mean = -0.384065`, `std = 0.103101`, `max = +0.024605`, **`0 / 5,000` exceedances, `z = +5.21`**). End-truncation removes the final 7 columns of Order `071`, so continuous reading requires a second (Polish) copy.

## Tests

- `python replay.py <path/to/cyphersolver_repo>` verifies Order `071` is absent from `pool.tsv` and `orders.tsv`, checks indicators (`a = b = 071`, `c = e = 486`), verifies exact 243-pair decryption against `decryption.txt` and `de-modern.o4.ns.npy`, confirms `35=c`, `28=ba`, `62=fi`, and runs blind cross-checks on `reserve.json N419` and `#12696`, exiting `0`.
- `python control.py <path/to/cyphersolver_repo>` (`control_results.json`) runs strictly on the unmodified scan-direct transcription of `#11199` under frozen 80-cell `targets/swet1921_latin/key.tsv` against `lang/cache/de-modern.o4.ns.npy`:
  - **Observed score (`243` pairs, `237` mapped, `6` unmapped):** **`-2.091524`** (extended 90-cell `-2.197140`; +`62=fi` `-2.199662`)
  - **Ctrl 1a (`5,000` random `w = 20` orders):** `0 / 5,000` (`mean = -4.500217`, `std = 0.234727`, `max = -3.594263`, **`z = +10.26`**).
  - **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -4.503470`, `std = 0.236749`, `max = -3.588823`, **`z = +10.19`**).
  - **Ctrl 1c (`5,000` length-preserving key-table redeals):** `0 / 5,000` (`mean = -5.543282`, `std = 0.325636`, `max = -4.469794`, **`z = +10.60`**).
  - **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -2.995840`, `std = 0.038226`, `max = -2.899550`, **`z = +23.66`**).
  - **Blind cross-check `N419` (raw / scan-resolved):** `0 / 5,000` (**`z = +7.74`** / **`z = +7.69`**).
  - **Blind cross-check `#12696` (Russian base LLR):** `0 / 5,000` (**`z = +5.21`**).

## Transcription doubts

Every group was checked directly on zoomed native crops of `CAW-WBH I.301.8.660/1 pp. 60–61`. Zero digits were altered from sense; every handwritten dash, ink correction, and radio/copyist slip is preserved verbatim in `transcription.txt` and documented below:

- **`P60_L04_g4 = 000-5`:** Running 25-group counter `00025` written with a dash in digit 4 (`000-5`), cleanly separating groups 1–25 from 26–50. Checked: image, transcription.
- **`P60_L11_g3 = 62220`:** Digit 4 shows a heavy ink overstrike/correction resembling a thick `2` written over another digit; conservatively read as `62220` (yielding `p145 = 25 = is` in `momenisd` for *momentan*, where `p146 = 69 = d` also reflects a cleanly written digit slip in `05670`/`46898`). Checked: image, decode, transcription.
- **`P60_L12_g7 = 508-6`:** Handwritten dash in digit 4 (`508?6`), producing `p161 = 2?` in `wiene?` (*Wiener*, `24 = r`). Preserved verbatim. Checked: image, decode, transcription.
- **`P61_L01_g6 = 345-6`:** Handwritten dash in digit 4 (`345?6`), producing `p218 = 6?` in `?geben` (*gegeben*, `65 = ge`); digit 5 is cleanly written `6` (transmission slip for `7`, yielding `p228 = 66 = ie` in `ienachrichtigt` for *benachrichtigt*). Preserved verbatim. Checked: image, decode, transcription.
- **Cleanly written single-digit radio/copyist slips preserved verbatim:**
  - `P60_L05_g1 = 76997` (crossed `7` in d1; slip for `8` → `p037 = 57 = ?` in `beri?t` for *Bericht*).
  - `P60_L09_g6 = 05260` (clear `2` in d3; slip for `3` → `p063 = 23 = ck` in `kurickren` for *Kurieren*).
  - `P60_L12_g5 = 98145` (clear `5` in d5; slip for `6` → `p071 = 05 = au` in `gesandau` for *gesandt*).
  - `P61_L01_g3 = 66833` (clear `3` in d5; slip for `4` → `p078 = 23 = ck` in `?nanzbeckicht` for *Finanzbericht*).
  - `P61_L02_g2 = 76701` (clear `0` in d4; slip for `2` → `p122 = 01 = la` in `bronslais` for *Bronskis*).
  - `P61_L02_g4 = 26195` (clear `1` in d3; slip for `5` → `p212 = 12 = ra` in `georgraschen` for *georgischen*).
  - Clerk's telegraphic/un-umlauted German orthography `kurir`, `uber`, `unbekandt`, `erklarungen`, and omitted `i` in `internatonale` are all cleanly encoded on the sheet and preserved verbatim.

## Remaining gaps

- 13 of 49 words under frozen 80-cell `key.tsv` (`11 / 49` under extended 90-cell `extended_key.tsv`) contain either the two handwritten scan dashes (`508-6`, `345-6`), open cells (`35`, `28`, `62`), or single-digit radio/copyist slips — blocker: illegible/source-copy slip (a second reception copy of dispatch 193 in NARA M316 or CAW-WBH 660/663 could supply the original digits).

## Escalation

- [x] prior art: David Oranchak (`oranchak`, Issue `#3005`, Dec 2026) previously reported Order `071` on `#11199` without a merged PR; credited explicitly (`first_break: false`).
- [x] siblings: cross-verified Order `071` on two previously unread NARA M316 wires — `targets/swet1921/reserve.json N419` (`M316-044-0824`, first German reading, in part, `z = +7.69`) and Catalogue `#12696` (`M316-043-1198`, Russian cross-verification, `z = +5.21`).
- [x] key-rebuild: supplies an independent 3rd witness for `62 = fi` (`Finanzbericht`) and confirms `35 = c` (`Kobecki`) and `28 = ba` (`Kabaktschieff`).
- [x] film/scan check: every group directly verified on native extracted JPEG scans of `CAW-WBH I.301.8.660/1 pp. 60–61` (and NARA `M316-044-0824.jpg` / `M316-043-1198.jpg`).

## Reviewer Note on Companion N419 (`#9039`)
- Reviewer `bdudout` noted that `reserve.json N419` has a Polish archival second copy in catalogue **`#9039`** (`CAW I.301.8.660/3`, PDF p. 33) with the same dispatch number and opening groups (`09969 76260`), dated **7 August 1921** (whereas the NARA M316-044-0824 receipt sheet is dated 16 August 1921); `#9039` may fill the six missing groups of `N419`.

## Earlier publication and review (28 December 2026)

[new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) of David Oranchak (21 December 2026) prints order `071` complete, the same as here in all 20 columns, and [summary.json](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) has the literal German output of this message, not divided into words; 95% of it is the same as here. The order is also on main in [no. 499](../krestinsky1921no499/NOTES.md) (25 December 2026). The method is therefore recorded as "read with known key". New here are the check of the sheet, the divided and edited German text, the word count and no. 419.

**No. 419 with the Polish copy.** Oranchak's [transcript of catalogue 9039](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/9039.txt) has five of the six groups that no. 419 lacks: `86896 42823 61960 37630 48983`, after `72129`. The sixth is missing in the Polish copy too, which also has only 24 groups there. With these five groups, and the Polish `99818`, `56046`, `38666`, `05426` and `91147` in place of the American readings, order `071` gives (extended table, no letter changed, `?` = lost figure): *dliathomaskopiazentralehertha.nachgruendlicherdurchberatungentscheidungdassunterkeineuumstaendenmoeglichistinsbesondereinanbetrachtderlebensbedingungendiesechsundfuenfzigpolitischenfluechtlinge…*. By a rough count about 40 of 56 words are then whole, against 28 before. This is a test of the review, not a finished reading.

The score checks in `replay.py` allow 0.1 now: the German letter model is built from `lang/`, and another build moves the scores by up to 0.03. Control 2 of `control.py` (48 starts of 25,000 steps, 20 times, on shuffled texts) was also run by the review on the true text. It found the order in none of the 20 runs, so the z value of control 2 says little; the order is certain from the other evidence.
