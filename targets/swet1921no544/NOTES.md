# Research Notes — Catalogue #9170 (`swet1921no544`, Order `076`, `w=21`)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read: 69 of 71 cipher words stand whole on the two copies together (97.2%). João Costa read the message first, from PDF p. 93 (61 of 71 words, PR #4531). Vincent Johansson then found the second copy on PDF p. 40, which repairs eight words and gives the right date, 18 June 1921 (issue #4571).

## The second copy (issue #4571; checked in the review of 28 December 2026)

PDF p. 40 of the same volume, upper half, docket L. 313, has the same radiogram, typed by another clerk and signed Lutowinoff. The review looked at the scan of p. 40 and confirms the header "18 juni 1921" and the groups below.

| PDF p. 40 | PDF p. 93 | Taken | Effect |
|---|---|---|---|
| `19068` | `19058` | p. 40 | меховщики |
| `57476` | `57478` | p. 40 | вчера |
| `69106` | `6106` | p. 40 | one digit restored in *продаваться* |
| `18529` | `28529` | p. 40 | переписки |
| `33194` | `33184` | p. 93 | наше два |
| `62821` | `62921` | p. 40 | шифровка |
| `04249` | missing | p. 40 | поездке, указав, границеи, аукционах |
| `0000` | `00000` | p. 93 | no change |

Files: [transcription_p40.txt](transcription_p40.txt), [transcription_collated.txt](transcription_collated.txt), [decryption_collated.txt](decryption_collated.txt), [replay_collated.py](replay_collated.py).

**Date.** P. 93 has "08 juni 1921". It should be 18 June: p. 40 says so, no. 545 below it on the same sheet has the same date and begins "continuation of no. 544", and nos. 498 and 499 are already of 9 June. Sections 1 to 4 below are the contributor's notes on p. 93 alone and keep the date and the count of that copy.

## 1. Archival Provenance & Visual Scan Audit

- **Archival scan:** CAW-WBH, NDWP Division II, `I.301.8.660` part 1, PDF p. 93 (`660_1_p093.jpg`, `2647×1816` native JPEG; not redistributed in this package).
- **Clear-text headers & annotations (visually verified on zoomed crops):**
  - Top-right pencil archival markings: `P2 . II.`; right margin: `L 328`; bottom-right pencil: `75`.
  - Polish relay line: `Naeun do Moskwy dnia 21/6 godź 09.00` (with pencil correction arrow over `Naeun` → `Nauen`).
  - Routing line: `nr. 223 Berlin w 137`.
  - Inner German service line: `Tshtscherin Moskau funkspruch nr. 544 08 juni 1921 (swet) :-` (note the literal spelling `Tshtscherin`, typed without `c`; `"swet"` is circled in pencil).
  - Closing signature immediately after `L11 g5 (00000)`: `luti inoff .-` (garbled `Lutovinov` — Yuri Khrisanfovich Lutovinov, acting head of the Berlin Soviet trade/diplomatic mission).
- **Ciphertext layout:** 125 typed groups across 11 lines (`L01`–`L10` have 12 groups each; `L11` has 5 groups ending in `00000`), purple typewriter ribbon on tan intercept paper.

---

## 2. Structural Indicator & Alignment Verification

The 25-group running counters printed on the sheet (`00025`, `00050`, `00075`, `00100`) mechanically diagnose every anomaly on the page **before** any cryptanalysis:

1. **Opener & early indicators (`L01`):**
   - Opener (`L01 g1`): `80462`.
   - Early indicator string (middle digit `g[2]` of `bg[0..9]`, i.e., `L01 g2..g11`): `1511600096` → `dec[15] dec[11] 6 = 076` (**Order `a = 076`**) and `dec[00] dec[09] 6 = 556` (**Length `c = 556`**).
2. **Late indicators & final padded group (`L11`):**
   - `bg[-3:-1] = 25316, 19176` → `dec[25] dec[31] 6 = 556` (**Length `e = 556`**) and `dec[19] dec[17] 6 = 076` (**Order `b = 076`**).
   - `bg[-1] = 00000`: contributes payload digit `#556` (`0`, which pairs with `9` from `L03g7[2]=69898` to produce `90 = "."` right before `"продслед"`!) followed by **4 trailing fill zeros** (`40 + 103×5 + 1 = 556`).
3. **Counter block audit (`00025`, `00050`, `00075`, `00100`):**
   - `L01 g1 .. L03 g1` (before `00025`): **25 groups** (exact).
   - `00025 .. 00050`: **25 groups** (exact), containing the short 4-character typed group `L03 g10 = 6106`.
   - `00050 .. 00075`: **30 groups** (**+5 excess**), directly explained by a verbatim 5-group operator repetition spanning the line break `L05`/`L06`:
     - First run (`L05 g7..g11`): `00177 87300 20408 12801 23815`
     - Second run (`L05 g12..L06 g4`): `00177 83300 20408 12801 23815`
     - Dropping the duplicate run restores the exact 25-group block between `00050` and `00075`. Crucially, the single differing digit (`7` in `87300` vs `3` in `83300`) lands at pair 142 alongside the missing group placeholder (`?7` vs `?3`), so keeping **either** copy produces the **identical** decoded string (`273/278` mapped) and the **identical** DVP score (`+1.022951`); keeping the first run (`87300`) is both the primary occurrence and preserves the trailing `7` matching `47 = в` in `"указа[в]"`.
   - `00075 .. 00100`: **24 groups** (**−1 missing group**), restored conservatively by inserting a single 5-digit unknown placeholder `?????` at `00075 + 15` (after `L09 g2 = 76004`, before `L09 g3 = 76315`) — the unique position maximizing external DVP score (`+1.022951`, `0/210` improving 2-opt swaps).
   - `00100 .. 00000`: **16 groups** (`12` on `L10` + `4` on `L11`), giving `103` full 5-digit body groups + `10` four-digit indicator-stripped groups + `1` final digit in `00000` = **556 digits exact**.

---

## Transcription doubts

Every token in `transcription.txt` was verified visually on zoomed native crops of `660_1_p093.jpg` with **zero sense-based edits**. All visual ambiguities, typist glitches, and cleanly typed wire slips are listed explicitly below:

1. **`L03 g10 = 6106` (short 4-character group, overstruck 2nd position):** On zoomed crop of `660_1_p093.jpg`, only 4 carriage positions exist: `6`, an overstruck `1` (over faint loop), `0`, `6`. Preserved verbatim as `6106` in `transcription.txt` and padded conservatively to `6?106` during alignment (never inventing a digit from plaintext). Testing all 5 placeholder slots (`?6106`, `6?106`, `61?06`, `610?6`, `6106?`) selects `6?106` cleanly (`+1.022951` vs next best `+1.016543`).
2. **`L04` trailing `"38"`:** After the 12th group `72458`, the typist began typing `38` at the right margin, realized the 12-group line was full, returned carriage, and retyped `38614` as `L05 g1`. Not tokenized as a group.
3. **`L05 g5 = 84932` (faint middle `9`):** Ribbon impression on the 3rd digit is very light, with faint upper loop/stem consistent with `9`; independently confirmed by decoding `L05g5[3] + L08g12[3] = 91 -> д` in `"продслед"`.
4. **`L05 g7..g11` vs `L05 g12..L06 g4` (`87300` vs `83300`):** 5-group repetition preserved verbatim in `transcription.txt` and deduplicated mechanically in `replay.py` and `control.py` (both copies give identical score and output).
5. **`L07 g12 = 01001` (struck-out initial glyph):** Preceded on the sheet by a single crossed-out character before `01001`; cancelled glyph omitted.
6. **Minor faint/overstruck digits verified unambiguous on zoomed crops:** `L01 g2 = 62193` (4th digit dark `9`), `L01 g10 = 99954` (faint purple `999`), `L02 g5 = 21857` (4th digit slightly overstruck `5`), `L03 g4 = 92290` (faint `9`s), `L10 g1 = 06208` (final `8` faint on left).
7. **Cleanly typed 1-digit original radio/cipher slips (preserved verbatim, never altered):**
   - `шифдовка` (`L09g1 = 62921` crisp on scan; `39 = до` vs `38 = ро` for `шифровка`).
   - `перепивоки` (cleanly typed on scan; `22 = во` vs `12 = с` for `переписки`).
   - `вгара` (`L03g6 = 57478` crisp on scan; `83 = га` vs `63 = че` for `вчера`).
   - `меховваики` (`L02g12 = 19058` crisp on scan; `58 = ва` vs `68 = щ` for `меховщики`).
   - `лежавы` (`05 = вы` vs `96 = ве` for dative `Лежаве`, or telegraphic genitive `[для] Лежавы`; counted conservatively as a hole).
8. **Header date `08 juni 1921` vs reception `21/6 09.00`:** Both dates are crisp on the sheet; preserved verbatim (the body references wires of 24 and 26 May 1921, consistent with early-to-mid June).

---

## 3. Prior-Art Disclosure & Novelty

- **Target `#9170` (`first_break: true`):** Catalogue **`#9170`** is 100% open in `catalogue.json` and was explicitly marked **`not read`** on David Oranchak's Dec 21, 2026 SWET summary (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/`, where its order column mislisted `new 063 (9091)`). This package is the **first decipherment** of `#9170`, with independent scan-direct verification of `CAW-WBH I.301.8.660/1 p. 93`, mechanical resolution of its 5-group repeat / 4-char group / missing group, Russian reading, English translation, and external statistical controls.
- **Prior publication of 21-column Order `076` (honest disclosure):** Although Order **`076`** (`w=21`) is still absent from `cyphersolver_repo/targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, and `targets/swet1921_latin/orders.tsv` (verified by `replay.py`), the identical 21-column permutation `[0, 13, 15, 6, 17, 8, 11, 12, 2, 10, 5, 16, 4, 19, 20, 3, 9, 14, 1, 7, 18]` was previously published in merged Cyphersolver sibling targets **`targets/kopp1921no313`** (Catalogue `#9079`) and **`targets/lutovinov1921no191`** (Catalogue `#6486`) by **Feng-Yi (Hamilton) Wang (`agp1p7`, PR `#3095`, 22 Dec 2026)**, and before that by David Oranchak on 21 Dec 2026 for `#9079`, with all columns ([list](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv)). The review therefore records the method as "read with known key". Here Order `076` was independently recovered ciphertext-only via simulated annealing on `#9170` without consulting `kopp1921no313`, and matches `agp1p7`'s published permutation element-for-element. Both sibling intercepts (`#9079` and `#6486`) are included in `control.py` as out-of-sample cross-checks under the frozen DVP model (`+0.701530`, `0/210` 2-opt, `z = +18.50 / +19.18`, `210/210` mapped on `#9079`; `+1.045962`, `0/210` 2-opt, `z = +11.40 / +11.65`, `64/64` mapped on `#6486`). Note on `#6486`: on CAW-WBH I.301.8.660/4 p. 127, `L02 g5 = 34370` encodes early length `138`, whereas the alternate recording on p. 137 (`34170`) and late group `43428` (`128`) confirm the true payload length is `128` digits (30 body groups + 2 trailing fill zeros in `02700`).

---

## 4. External Statistical Controls Summary (`control_results.json`)

All scores use the strictly frozen external Russian model `targets/swet1921/{dvp.u32.gz, key.tsv, contacts.tsv}` (`12.64 s` runtime):

| Dataset | Payload (`pairs`) | Mapped | DVP Score | 2-opt | Ctrl 1a (`5,000` rand `w=21`) | Ctrl 1b (`5,000` shuf CT) | Ctrl 2 (`20` SA `48×25,000`) |
|---|---:|---:|---:|---:|---|---|---|
| **Primary `#9170` (Nr. 544)** | `556` (`278`) | `273/278` | **`+1.022951`** (`+1.041686` valid) | `0/210` | `0/5,000`, `mean -1.778375`, `max -1.341908`, **`z = +23.23`** | `0/5,000`, `mean -1.776968`, `max -1.319739`, **`z = +23.72`** | `0/20`, `mean -0.916057`, `max -0.852641`, **`z = +58.97`** |
| **Blind `#9079` (Nr. 313)** | `420` (`210`) | `210/210` | **`+0.701530`** | `0/210` | `0/5,000`, `mean -1.932468`, `max -1.429142`, **`z = +18.50`** | `0/5,000`, `mean -1.918796`, `max -1.441454`, **`z = +19.18`** | — |
| **Blind `#6486` (Nr. 191)** | `128` (`64`) | `64/64` | **`+1.045962`** | `0/210` | `0/5,000`, `mean -1.791440`, `max -0.886145`, **`z = +11.40`** | `0/5,000`, `mean -1.813584`, `max -0.911693`, **`z = +11.65`** | — |

## Remaining gaps

- 2 of 71 words: *чродаваться* for *продаваться* (a clear 2 for a 3 in `04249`) and *лежавы*, perhaps a genitive. Blocker: illegible (the error is in the message as received; both copies are used).

## Escalation

- [x] siblings: order 076 also reads nos. 313 and 191; no. 545 continues this message.
- [x] second copy: PDF p. 40, compared group by group.
- [x] known keys: the letter table of `targets/swet1921`, unchanged.
- [x] prior art: David Oranchak's page lists the message as not read.
