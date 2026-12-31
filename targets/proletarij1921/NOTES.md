# Odessa–Sevastopol–Moscow Five-Figure Cipher `13130` / `Proletarij` Base (Catalogue `12057`), May 1921

- **Status:** read in part (`30` of `42` strict unedited cipher words read, `71.43%`, across `2` radiograms: `042-0868` `16/19 = 84.21%`, `660-5-p29` `14/23 = 60.87%`; key `partial`)
- **Method:** `read after matching with key from external sources` (Polish Cipher Bureau solved-key sheets of 23 July 1921: [CAW-WBH I.301.8.631/4 p. 86](https://web.archive.org/web/20200703131815id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_4.pdf#page=86) and [I.301.8.631/3 p. 52](https://web.archive.org/web/20200703141720id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_3.pdf#page=52))
- **Archive:** NARA RG 59, microfilm `M316` Roll `042`, Frame `0868` (Nr `70`, c. 20 May 1921) and [CAW-WBH I.301.8.660/5 p. 29](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=29) (folio `588`, blue `3470`, Toruń Nr `780`, 19 May 1921)
- **Correspondents:** Mikhailov / Leonidov (Odessa / Sevastopol) → Berg (`Denezhny 5`, Moscow) and station `rez`

---

## 1. Outside key and cipher mechanism

This target is **solved with an outside archival key**, not broken ciphertext-only. The Polish Cipher Bureau solved table **`13130`** by `23 July 1921` and entered it twice in its solved-key books (adding a pencil note on `631/4` p. 86: *"Baza — szyfru „Proletarij” używania w lutym 1921 r."*, "Base — of the cipher 'Proletarij' used in February 1921"):

- **Copy A:** [CAW-WBH I.301.8.631/4, p. 86](https://web.archive.org/web/20200703131815id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_4.pdf#page=86) (folio `386`, headed `„13130”` / `~~Proletarij~~`, `23/VII.`): *"1. Początkowa grupa „13130” oznacza godło i wskaźnik szyfru. 2. Wyrzuca się liczbę 4-tą każdej grupy. 3. Dla czytania zestawia się po-kolei grupy, jak następuje npr: 501[7]1 = 51 01 i t. d."*
- **Copy B:** [CAW-WBH I.301.8.631/3, p. 52](https://web.archive.org/web/20200703141720id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_3.pdf#page=52) (folio `252`, entry `19.`, `Godło Szyfru 13130`): *"1) Grupa na początku 13130 oznacza godło szyfru. 2) Wyrzuca się liczbę 4 każdej grupy. 3) Dla czytania zestawiają liczby pierwsza z piątą i druga z trzecią każdej grupy."*

Every five-figure group `d1 d2 d3 d4 d5` drops null `d4` and extracts two two-digit coordinates `(d1 d5)` and `(d2 d3)` into the 10×10 Russian syllabic/letter grid (`key.tsv`, `86` active cells across the two sheets; cell `41` `~~ва~~` struck out on `631/4` p. 86 and blank on `631/3` p. 52; thirteen cells including `33` blank on both sheets).

Key cell audits against 4x native scans:
- Cell **`46`** reads single-letter **`ж`** on **both** `631/4` p. 86 and `631/3` p. 52 (not `же`), validating strict `нуждаемся`, `распоряжение` (`042-0868`), and `может` (`660-5-p29`).
- Cell **`68`** reads **`не`** on `631/4` p. 86 (`че` on `631/3` p. 52), validating strict `мне` and `денег` in `042-0868`.
- Cell **`77`** on `631/4` p. 86 has the trailing `а` of `ша` cancelled with vertical strokes leaving **`ш`** (`щ` on `631/3` p. 52), validating strict `прошу` and `нашей`.
- Cell **`26`** has pencil **`он`** on `631/4` p. 86 (blank on `631/3` p. 52), validating strict `он` in `660-5-p29`.

---

## 2. Historical notes and translation cautions

- **Outside knowledge vs cipher figures:** That **`Denezhny 5`** (Moscow, address of `042-0868`) was the house of the **Communist International** (former Berg mansion / OMS) comes from outside historical knowledge, not from the cipher figures of these two wires. In `042-0868` and `660-5-p29`, the decoded names **`Михайлов`**, **`Казимиру`** (shared with `odessa1921` wire `042-1262`), **`Мальвину`**, and **`Наркоминделу`** stand directly in the figures.
- **Ambiguity in `660-5-p29`:** `просит Мальвину передать им` can be parsed either as *"asks to hand Malvina over to them"* (matching `передать Наркоминделу: он ... может оказать нам ... услу[г]у`) or *"asks Malvina to convey [something] to them"*. Group `65747 63171` (`с луей стороны`) is a single-stroke copying slip (`7` for `1` in `65147`, `51=мо`) for `с [мо]ей стороны` (*"on [my] part"*), not Russian *"on her part"*.

---

## Transcription doubts

- `40217` (`042-0868`, M316 L01 g02) - read: `40217` (interlinear `17` over `71` of typed `40271`); checked: image, decode; 4x zoom on the M316 scan confirms the typist typed interlinear `I7` directly over digits 4–5 (`71`) of `40271`. As pointed out in the maintainers' review of PR #5369, `40217` gives `ко-ра-и-не` = *крайне* (`[?крайне] нуждаемся в [?средствах]`, "we are in extreme need of funds"), merging the first two guessed words into one; it stays open as a hole because of the extra `о` (raw `40271` recorded in `alternatives.tsv`).
- `d5 of 62931` (`660-5-p29`, L06 g03) - read: `1`; checked: image, decode; 4x native RGB zoom shows `d5` has no horizontal crossbar (matching uncrossed `1` in `46126`, `06941` and unlike every crossed `7` on the same line: `54671`, `72374`, `09174`, `85971`), giving `61=е, 29=т` (`может`; reading `7` would give `можст` and `13/23 = 56.5%`).
- `d3 of 08?72` (`660-5-p29`, L07 g08) - read: `?`; checked: image, decode; handwritten `3` and `5` superimposed (`08372` = `рабо`, `08572` = `рани`), kept masked as `?` and counted as a hole (`[?работе]`).
- `d1 of ?3342` (`660-5-p29`, L08 g01) - read: `?`; checked: image, decode; marginal digit is a vertical stroke with bottom hook (`1/5`), kept masked as `?`; cell `33` is blank on both Bureau sheets so `[?Михайлов]` stays a hole either way.
- `7593` (`660-5-p29`, L02 g01) - read: `7593`; checked: image, decode; written clearly as a 4-figure group in Corporal Zymanski's hand inside `[?Наркоминдел]`.

## Remaining gaps

- `Bureau table 13130 blank cell 33` - blocker: no-key-material; cell `33` is blank on both `631/4` p. 86 and `631/3` p. 52, leaving `[?Михайлов]` (`660-5-p29`) incomplete (cell `41`, struck on `631/4` p. 86, is no longer entered once interlinear `17` corrects `40271` to `40217`).
- `042-0868, opening 40217 36821 (кораине for крайне), missing т in средс[т]вах, and trailing group 76778 (ус)` - blocker: illegible; extra `о` in `ко-ра-и-не` (`[?крайне]`), omitted `т`, and trailing `ус` on the unique M316 intercept leave 3 holes with no duplicate copy found in CAW.
- `660-5-p29, 4-digit group 7593, copying slips, two unparsed stretches (лужетна, халкешдое), and overstrikes 08?72 and ?3342` - blocker: illegible; unique handwritten Toruń intercept sheet carries multiple copying corruptions and no second reception was found in CAW.

## Escalation

- [x] siblings — Separated Table `21845` wires of Catalogue `12057` into `odessa1921`, searched 78,968 local CAW OCR and transcription files for shared five-figure groups (zero duplicate receptions of `042-0868` or `660-5-p29`), and tested two further Nikolaev–Denezhny 5 wires (`M316-044-0195` and `M316-045-0244`) on blind train slices under both tables and all 120 drop-1-of-5 rules (clean negative).
- [x] clear-pages — Inspected `CAW 660/5` pp. 27–31 (Toruń SWET intercepts, no translation of Nr 780), `631/3` pp. 51–54, `631/4` pp. 84–87, and `658/2` pp. 4–12 (only Wire no. 67 of table `21845`); no period translation found for either wire.
- [x] known-keys — Matched directly to both Polish Cipher Bureau sheets for `13130` (`631/4` p. 86 and `631/3` p. 52).
- [x] print — Searched Polish and Russian diplomatic editions, `PRINT_INDEX.tsv`, and exact Russian phrase queries; neither radiogram was found in print.
- [x] key-rebuild — Audited all 100 cells across both Bureau sheets (confirming `46=ж`, `68=не/че`, `77=ш/щ`, `26=он`, `41` struck, `33` blank); unattested cells are left blank per strict outside-key rules.
- [x] retry — Re-audited every disputed digit and stroke on 4x native RGB scan crops and verified contiguous cell-to-word alignment via `replay.py` and `docs/_replay.py --check`.

## Reproduction and disclosure

Run from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 targets/proletarij1921/replay.py
PYTHONDONTWRITEBYTECODE=1 python3 docs/_replay.py proletarij1921 --check
PYTHONDONTWRITEBYTECODE=1 python3 targets/proletarij1921/ru_validate.py
PYTHONDONTWRITEBYTECODE=1 python3 targets/proletarij1921/ru_validate.py --control
PYTHONDONTWRITEBYTECODE=1 python3 docs/_check_profile.py proletarij1921
PYTHONDONTWRITEBYTECODE=1 python3 docs/_check_reading.py proletarij1921
```

AI disclosure: AI models (Claude, Gemini) were used for blind double-pass scan transcription, internal review, statistical controls, and packaging. Credits: Polish Cipher Bureau (`polish-cipher-bureau-1920`, July 1921 key table `13130` / `Proletarij` base); Craig Vander Galien (`vandergalien`, transcription and packaging); Daniel Bourdeau (`bourdeau`, Catalogue `12057` and `wbh_x3` key-book cross-reference); maintainers' review of PR #5369 (identifying `40217` + `36821` -> `ко-ра-и-не` = *крайне* in `042-0868`).
