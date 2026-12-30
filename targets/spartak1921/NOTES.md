# 1921 SPARTAK: Seven Persian Red Army Radiograms (CAW-WBH I.301.8.660/8, pp. 55–78), January–March 1921

- **Status:** read in part (`45` of `66` strict unedited words read, `68.18%`, across the `2` counted radiograms reaching `>= 60%`: no. `716` `11/13 = 84.62%` and no. `1238` `34/53 = 64.15%`, using strictly the `87` written cells of the Polish Cipher Bureau's table; `43/66 = 65.15%` under strictly the `84` dark-ink cells of p. 60). Five radiograms under `60%` (nos. `447`, `586`, `717`, `828`, `1243`) are marked `decoded, not read` (`not read`) and stand outside the folder total (`120/245 = 48.98%` across all `7` wires combined). Key: `partial`.
- **Method:** `read with known key` (outside archival key: the Polish Cipher Bureau's own `10×10` table on [CAW-WBH I.301.8.660/8 p. 60](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=60) and [p. 72](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=72))
- **Archive:** Central Military Archive – Military Historical Bureau (`CAW-WBH`, Warsaw), Oddział II NDWP, `I.301.8.660`, part 8, PDF pp. 55–78 (folios 1035–1058). Scans are linked, not copied.
- **Not the 1920 SPARTAK system:** This is **NOT** the SPARTAK no. 20 cipher of January–February 1920 (`targets/spartak1920`, read by Lance Skarada, issue `#4758`, Catalogue `12231`, `CAW I.301.8.654/4` pp. 36 & 63, using Kowalewski's two alternating non-alphabetical tables on `I.301.8.631/5` p. 16 without a four-group coordinate header). Both the review and Lance Skarada noted in `targets/spartak1920` that `I.301.8.660/8` pp. 55–78 holds a later 1921 Baku–Persia alphabetical table.
- **Correspondents:** Sergo Ordzhonikidze (Tiflis), 11th Red Army Staff / Operations / Inspection / Cipher departments (Baku: Biryukov, Selikhov, Mayorov, Belyaev, Kuznetsov, Bron, Chistyakov) → Ehsanullah Khan (Resht), Persian Red Army Commander Nikolai Gikalo, Persian Red Army Staff, and the Azerbaijani Rifle / Composite Brigade (Enzeli).

[Key table](key.tsv) · [Per-wire headers](key.json) · [Replay script](replay.py) · [Word ledger](words.tsv) · [Catalogue summary](catalogue.tsv) · [Controls](controls.tsv) · [Alternatives](alternatives.tsv) · [Prior art](PRIOR_ART.md)

---

## 1. Outside key, written vs pencil cells, and blank-cell discipline

This target uses an **outside archival key**, not a ciphertext-only break. The Polish Cipher Bureau recorded the `10×10` alphabetical Russian syllabary twice inside the dossier itself:

- **[CAW-WBH I.301.8.660/8, p. 60](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=60)** (folio 1040): **87 written cells** and **13 blank cells** — specifically **84 cells in dark ink** plus **3 cells added in pencil**: **`за`** (`R3C8` / `r2c7`), **`ц`** (`R9C3` / `r8c2`), and **`чи`** (`R9C8` / `r8c7`). Three row/column key pairs stand around the borders (Key A in pencil = no. 1244; Key B in dark ink = no. 1238; Key C in dark ink = p. 70 Rows 2/10).
- **[CAW-WBH I.301.8.660/8, p. 72](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=72)** (folio 1052): the exact same **87 written cells** and **13 blank cells**, with **86 cells in ink** (`за` and `чи` are in ink here) and **1 cell in lighter pencil** (`ц` at `R9C3`). Three further row/column key pairs stand around the borders (Key D = unidentified; Key E = Bureau repair of no. 447; Key F = p. 70 Row 5).

**Usage rule (`key.json`):** The first four five-digit groups of each telegram specify the `10` row digits (`g1 + g2`, mapping rows `1..10`) and the `10` column digits (`g3 + g4`, mapping columns `1..10`). The remaining body digits are read continuously in two-digit `(row_digit, col_digit)` pairs across five-digit group boundaries (`й` encoded as `и`, `ё` as `е`; no `ъ` or `э`). Trailing zeros pad the final five-digit group (`3` zeros on no. `586`, `1` on no. `716`, `3` on no. `1238`, `4` on no. `828`). Applying strictly the 84 dark-ink cells of p. 60 directly to the Bureau's fully deciphered wire no. `1244` ([p. 74](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=74), `45698 73201 | 12398 45607`) reproduces the Bureau's full 1921 interlinear gloss syllable for syllable (`84/89` pairs; `87/89` with the 3 pencil cells).

**Strict counting rule:** All counts in `words.tsv`, `catalogue.tsv`, `replay.py`, and `profile.json` use **strictly the 87 Bureau written cells only** (`key.tsv` column `value`). All 13 blank cells (`R1C7, R3C6, R5C4, R5C10, R6C3, R6C4, R8C7, R8C10, R9C2, R9C4, R10C3, R10C4, R10C5`) stay empty in `replay.py`. The **five filled blank cells proposed by us** (`R5C10 = ны` [4 wires], `R6C4 = от` [6 wires], `R9C2 = хо` [3 wires], `R9C4 = ца/це` [unresolved vowel conflict: `p. 74` `одинад[09]ть` wants `ца`, `p. 61` `[52]нтросоюз` wants `це`], `R10C5 = ще` [2 wires]), together with four further blank proposals noted during review (`R1C7 = бу`, `R3C6 = же`, `R8C7 = ты`, `R10C4 = ща`), are recorded as ours in `key.tsv` column `proposed_blank_uncounted` and are **never counted**. Using strictly the 84 dark-ink cells of p. 60 (dropping pencil `за`, `ц`, `чи`) changes `no. 1238` from `34/53` (`64.2%`) to `32/53` (`60.4%`), `no. 828` from `15/33` (`45.5%`) to `10/33` (`30.3%`), and the counted total from `45/66` (`68.2%`) to `43/66` (`65.2%`).

---

## 2. Summary of the seven radiograms (and other items in 660/8 pp. 55–78)

| Doc | PDF page(s) | Date (1921) | Bureau gloss | Strict words (87 written) | 84 p. 60 ink only | State | Counted? |
|---|---|---|---|---:|---:|---|---|
| **716** | [p. 58](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=58) | 9 Feb (11:15) | none | **11 / 13 (84.6%)** | 11 / 13 (84.6%) | `read in part` | **Yes** |
| **1238** | [pp. 61–62](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=61), [66–68](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=66) | 15 Mar (text 14 Mar) | opening 15 body groups (6 words) | **34 / 53 (64.2%)** | 32 / 53 (60.4%) | `read in part` | **Yes** |
| *Counted total* | *2 of 7 wires* | | | **45 / 66 (68.2%)** | *43 / 66 (65.2%)* | *`read in part`* | |
| **586** | [p. 56](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=56) | 9 Feb (01:30) | none | 9 / 16 (56.2%) | 9 / 16 (56.2%) | `decoded, not read` | No |
| **717** | [p. 73](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=73) (p. 1 only) | 9 Feb (11:15) | none | 15 / 31 (48.4%) | 15 / 31 (48.4%) | `decoded, not read` | No |
| **828** | [pp. 76–78](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=76) | 15 Feb (12:30) | none (wrong-key trials) | 15 / 33 (45.5%) | 10 / 33 (30.3%) | `decoded, not read` | No |
| **447** | [p. 69](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=69) | 25 Jan (20:30) | opening 14 body groups (8 words) + crib `военком` | 24 / 53 (45.3%) | 24 / 53 (45.3%) | `decoded, not read` | No |
| **1243** | [pp. 63–64](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=63), [65](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=65) | 15 Mar (22:50) | none (wrong-key `персидскии`) | 12 / 46 (26.1%) | 12 / 46 (26.1%) | `decoded, not read` | No |

**Other pages in `CAW-WBH I.301.8.660/8` pp. 55–78 (outside the 7 target wires):**
- **[p. 74](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=74)** (Baku no. `1244`, 15 Mar 1921, 22:05; copies pp. 71, 75): **already deciphered in full by the Polish Cipher Bureau in 1921** (excluded from the 7 wires; used to verify the 84-ink-cell rule and supplies the shared circuit key for consecutive no. `1243`).
- **[p. 55 / p. 59](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=55)** (Persarmia `na nr 66`, 9 Feb 1921, `brak nagłówka`, 30 groups): flat digit distribution; fails all 11 1921 SPARTAK keys and 1920 SPARTAK no. 20 (negative).
- **[p. 70](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=70)** (`Początki:` worksheet): tabulates the first 8 groups (`4 key | 4 body`) of ten wires, including three 4-group openings whose full sheets are absent from `660/8` and were not found in our local CAW archive search: Rows 2/10 (`p. 60` Key C -> `повторите номер два...`), Row 5 (`p. 72` Key F -> `наштабригу азе[...]`), and Row 7 (`доклад у нас о так в...`).

---

## 3. Prior Bureau gloss and 17-group loss in no. 1238 (pp. 61–62 / 66–68)

- **What the Polish Cipher Bureau already glossed on p. 61:** Under strips 2–3 of the Hughes tape ([p. 61](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=61)), the Bureau wrote an interlinear Russian gloss across the opening `15` body groups (`g04..g18`, `6` words) and stopped at a purple slash `/`: **`решт представителю перс правительства е[а/с]хнулахану копия`** (`5` of those `6` words are exact in the figures; `есхнулахану` is a sender slip for Ehsanullah Khan). Groups `g19..g97` carry no gloss on p. 61 or p. 62, and the handwritten reception sheet ([pp. 66–68](https://web.archive.org/web/20200705014909id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_8.pdf#page=66)) carries no gloss anywhere. Excluding the `6` Bureau-glossed opening words, the unglossed body reads **`29 / 47` (`61.7%`)**.
- **17 lost cipher groups counted in the denominator (`53` words):** Stated length `120 gr` minus `5` clear body/date words (`aka`, `spartak`, `14`, `marta`, `21g`) and `98` surviving cipher tokens proves **`17` cipher groups (`85` digits)** were lost in Tokarski's single reception:
  1. **14 groups (two 7-group lines = 70 digits)** dropped between `g70` (`94166`, end of p. 67 line 4) and `g71` (`64801`, start of p. 67 line 5): trailing `<6>` of `94166` starts `69=ше` (`[?Покорнейше]`), leading `<6>` of `64801` ends `26=м` (`[?подведомственным]`), and the remaining `60` interior digits (`30` syllable pairs, at the wire's empirical `4.82` pairs/word) stand in the denominator as **`6` lost words (`[…]` × 6)**. Neither *"we request"* nor any word inside the gap survives in the figures.
  2. **3 groups lost inside damaged `g85..g86` (`102222 60.63`)**, spanning `5` original groups (`25` digits) to restore `off=0` parity at `g87` (`48291` -> `[?Товарищеский] привет`): includes **`1` lost word (`[?тчк]`)** in the denominator.
- **Names and damaged words:** `Гикало` (`g25..g26`) and `Орджоникидзе` (`g91..g95`) are 100% literal in the 84 dark-ink cells; `есхнулахану` (`[?Эхсанулла-хану]`), `порализуются` (`[?парализуется]`), `опечатан` (`[?опечатаны]`), `предс[33]витекоя`, and blank-cell words `сооб[68]нию`, `[52]нтросоюз`, `[32]дель[90]х` are all withheld as holes.

---

## 4. Statistical controls and blind holdout verification

Every wire was tested against **200 random `(row_key, col_key)` permutations** and **200 shuffled-group ciphertexts** on both 84 p. 60 dark-ink cells and 87 written cells (`controls.tsv`), with final thirds sealed before decoding newly found wires (`447`, `586`, `716`, `717`) and key repairs fitted strictly on train slices:

- **Counted wire `716` (p. 58, zero header repairs):** Full body (`84` p. 60 dark-ink) `ll4 z = +4.03` (`0/200` random keys), `comb z = +5.04` (`0/200`); Train `b00..b14` `ll4 z = +4.40` (`0/200`); Sealed holdout `b15..b22` `comb z = +2.75` (`0/200`), `100%` dark-ink cell coverage (`19/19`).
- **Counted wire `1238` (pp. 61–62, zero header repairs):** Full body (`84` ink) `ll4 z = +9.36` (`0/200`), shuffle `comb z = +14.47` (`0/200`); Train `g04..g65` `ll4 z = +9.92` (`0/200`); Sealed `g66..g97` `ll4 z = +6.51` (`0/200`), `comb z = +5.86` (`0/200`).
- **Uncounted (`decoded, not read`) wires (`84` p. 60 dark-ink):** Every full body passes `0/200` random-key and `0/200` shuffled-group combined controls, and sealed final thirds confirm every key repair without overfitting: `447` (sealed `b52..b77` `ll4 z = +2.95`, `comb z = +3.95`, `0/200`), `586` (sealed `b18..b26` `22/22` coverage, `comb z = +2.38`, `3/200`; full `comb z = +3.58`, `0/200`), `717` (sealed `g33..g49` `ll4 z = +5.13`, `comb z = +6.03`, `0/200`), `828` (sealed `g40..g60` at fixed stream `off=1` `comb z = +2.98`, `0/200`, and Repair 4 beats Repairs 1–3 with `7` exact words vs `0, 2, 2`), and `1243` (sealed `g57..g85` `comb z = +4.13`, `0/200`).
- **Whole-text `docs/_validate.py` (`ru_validate.py`):** Passes across all `921` canonical table cells (`score = -3.074`, `z = 14.3` vs 200 random keys, `z = 14.4` vs 6 shuffled refits); negative `--control` returns `underdetermined` (`-3.733`).

---

## Transcription doubts

- `p. 60 R3C8 (за), R9C3 (ц), R9C8 (чи)` (key sheets pp. 60 & 72) - read: `за`, `ц`, `чи`; checked: image, decode; native scans show all three in pencil on p. 60 and `за`, `чи` in ink + `ц` in pencil on p. 72 (both 87-written and 84-dark-ink counts reported in `alternatives.tsv`).
- `g78 (384131 vs 38413)` (`1238`, p. 61 strip 9 vs p. 67 line 6) - read: `38413`; checked: image, decode, transcription; Hughes tape p. 61 printed trailing `1` (bracketed by Bureau), while Tokarski's handwritten reception sheet p. 67 writes clean 5-digit `38413` (`препятствий`).
- `g95 (14130 repeated)` (`1238`, p. 62 strip 11 vs p. 68 line 2) - read: single `14130`; checked: image, decode, transcription; Hughes tape p. 62 pasted `14130` twice and struck the duplicate in pencil; p. 68 writes `14130` once.
- `g05 (72186) and g13 (63907)` (`1243`, p. 63 strip 4 vs p. 65) - read: `72186` and `63907`; checked: image, decode, transcription; 6x native-scan zoom on p. 63 and the Bureau's retyping on p. 65 both confirm `6` rather than `5`, restoring `сводкой` and `экземплярах`.
- `g54 (83859 vs 88359)` (`828`, p. 77 line 7 vs p. 78 strip 6) - read: `83859` (primary p. 77); checked: image, decode, transcription; 6x zoom confirms `83859` (`кузгоцов`) on p. 77 and `88359` (`куз[83]цов`) on p. 78; intended `88859` (`Кузнецов`) is kept uncredited as a hole.
- `g01 (40746 with pencil 5)` (`828`, p. 76 vs p. 78 strip 1) - read: `40746` (header repaired -> `40756`); checked: image, decode, transcription; both sheets print `40746`, and p. 78 carries a contemporary pencil `5` above the second `4`.
- `b65 (90296 vs 90292 + marginal 6)` (`447`, p. 69 line 10) - read: `90296`; checked: image, decode; ink overstrike with marginal pencil `6` gives exact `два один` (`21`).
- `g56..g57 (07781 60052)` (`1243`, p. 63 strip 9) - read: `рмеи` (`77=р, 81=ме, 60=и`); checked: image, decode; strictly contiguous replay assigns `60=и` once to `[?армии]` rather than counting it twice (`12/46` vs `13/47`).

## Remaining gaps

- `13 blank cells on the Polish Cipher Bureau's 10x10 tables (pp. 60 and 72)` - blocker: no-key-material; all 13 empty cells stay blank in `key.tsv`/`replay.py`, and our 5 proposed blank fills (ны, от, хо, ца/це [vowel conflict], ще) plus 4 review proposals stay uncounted.
- `No. 1238 (pp. 61-62 / 66-68), 17 lost cipher groups and single-reception slips` - blocker: needs-physical-access; both copies derive from Tokarski's single reception and share the 14-group omission (`6` lost words) and `g85..g86` damage (`1` lost word) plus sender/reception slips; no independent second copy was found in local CAW files.
- `No. 716 (p. 58), omitted telegraphic preposition [?в] and nominative 'бригада'` - blocker: illegible; sole surviving intercept omits `[в]` before `Баку` and writes `бригада` for `бригады`.
- `No. 717 (p. 73), unfiled page 2 (~29 of 88 groups), opening 2-group lacuna, and 4-digit 3537` - blocker: needs-physical-access; page 2 is absent from `CAW I.301.8.660/8` and was not found in local CAW volumes.
- `Nos. 447 (p. 69), 586 (p. 56), 828 (pp. 76-78), and 1243 (pp. 63-64), interference and reception slips under 60%` - blocker: illegible; recurring copyist `6->0` slips (`447`), Morse slips (`586`), dropped group `[79162]` and `1393` (`828`), and heavy `przeszkoda` interference (`1243`) keep all four below 60% with no cleaner local CAW copy.

## Escalation

- [x] siblings — Inspected all 115 pages of `CAW-WBH I.301.8.660/8` by eye (isolating the full SPARTAK dossier on pp. 55–78), collated parallel copies of nos. `1238`, `828`, and `1243`, confirmed no. `1244` (p. 74) is already fully glossed and `p. 55` (`na nr 66`) is a different system, and searched `98,218` local CAW transcription/OCR/index files plus `2,063` newly OCR-scanned pages across `15` CAW PDF volumes (`632_2, 654_1, 654_4, 654_5, 654_6, 658_1, 658_2, 658_3, 663_1, 663_2, 664_2, 665_1, 665_2, 665_3, 665_4`) for second copies or full sheets of the three `p. 70` openings (zero found outside `660/8` pp. 55–78).
- [x] clear-pages — Checked all surrounding sheets of `660/8` pp. 55–78 (recording exact Bureau glosses on pp. 61, 69, 74 and trial marks on pp. 55, 63, 77, 78) and scanned all `130` pages of Polish Cipher Bureau February 1921 translations in `CAW-WBH I.301.8.632/7` (zero matches to any of the seven wires; Baku–Enzeli p. 35 no. 1533 is a separate naval wire signed Djakow/Panikow).
- [x] known-keys — Applied the Polish Cipher Bureau's own 87-cell `10×10` table on `660/8` pp. 60 and 72 and confirmed it is unrelated to 1920 SPARTAK no. 20 (`targets/spartak1920`, `631/5` p. 16).
- [x] print — Checked published Soviet diplomatic collections (*DVP SSSR* vols. II–VI), Nowik/Pepłoński studies, and Russian/Polish phrase searches for all seven wires; no published decipherment or printed edition was found.
- [x] key-rebuild — Audited all 100 table cells across pp. 60 and 72; per strict outside-key rules, the 13 blank cells are left empty and uncounted (with our proposed blank fills documented separately in `key.tsv`).
- [x] retry — Verified every disputed digit at 6x native zoom (fixing `72186` and `63907` on `1243` and confirming `83859`/`88359` on `828`), removed the 1-cell overlap on `1243` (`g57=60052`), and verified 100% contiguous replay via `replay.py` and `docs/_replay.py --check`.

## Reproduction and disclosure

Run from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 targets/spartak1921/replay.py
PYTHONDONTWRITEBYTECODE=1 python3 docs/_replay.py spartak1921 --check
PYTHONDONTWRITEBYTECODE=1 python3 targets/spartak1921/ru_validate.py
PYTHONDONTWRITEBYTECODE=1 python3 targets/spartak1921/ru_validate.py --control
PYTHONDONTWRITEBYTECODE=1 python3 docs/_check_profile.py spartak1921
PYTHONDONTWRITEBYTECODE=1 python3 docs/_check_reading.py spartak1921
```

AI disclosure: AI models (Claude, Gemini) were used for blind native-scan transcription, internal second-model blind review, header disambiguation on train slices, statistical controls, archival OCR searching, and packaging under Craig Vander Galien's direction. No person has checked the readings.
Credits: Polish Cipher Bureau (`polish-cipher-bureau-1920`, 1921 `10×10` table on pp. 60 & 72, full gloss of no. 1244, opening glosses of nos. 1238 and 447, and Key E repair); Craig Vander Galien (`vandergalien`, transcription and packaging); Lance Skarada (`lskarada`, `targets/spartak1920` pointer noting `660/8` pp. 55–78 as a separate 1921 alphabetical table).
