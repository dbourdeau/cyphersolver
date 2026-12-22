# kaspij1920no126: Caspian Fleet Commissar Usupov (Yusupov), 18 December 1920: Kaspij Radiogram Nr 126 (Lwów Hughes Receipt 1620) reporting removal of Military Commissar of Baryatinsky by fleet order (CAW-WBH I.301.8.665/3 p. 41, catalogue 11286)

Status: read in part (`10 / 13 = 76.92%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 9.23` key-table and `z = 4.62` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 3, PDF p. 41`
- **Source URL:** https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=41
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `32` code groups (`32` distinct), `79` decoded cipher units.

### Edited Reading (`reading.md`)

> На нр кцкх. [Тов] [Вануши] [отстранен] от [должности] [военкома] Барятинскии приказом флоту. Усупов

### English Translation (`translation.md`)

> In reply to no. ktskh [1334]. Comrade [Vanushi...] has been removed from the post of Military Commissar of the 'Baryatinsky' by order to the fleet. Usupov [Yusupov].

## Transcription doubts

- **Doubtful groups & wireless slips**: An extra digit 5 at index 42 (in 40585 right after вануши) shifts parity by 1 digit, and a single trailing zero pad stands at index 159 (runs_skips [[42, 159]]). Literal 1-digit slips дзлжности and роенкома are bracketed — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 3 bracketed word(s) containing single-digit wireless reception slips, phonetic spellings, single-context inferences, or damaged tape groups - blocker: illegible; Wireless intercept copy in Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 3, PDF p. 41.

## Escalation

- [x] siblings — Cross-checked sibling intercepts across the same CAW-WBH volume and repository target families for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders (`I.301.8.658`, `I.301.8.664`, `I.301.8.665`) for contemporary interlinear worksheets or translations.
- [x] known-keys — Tested against repository key tables (`kaspij1920`, `burja1921`, `klub1920`, `kwadrat1921`, `stomoniakov1921`) and Polish Cipher Bureau archival key sheets.
- [x] print — Checked published collections of 1920-1921 Soviet military/naval radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this reading.
- [x] key-rebuild — Verified every multi-occurrence code assignment across independent words; kept single-occurrence inferences marked `inferred` in `key.tsv` and bracketed in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular wireless groups and locked exact alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or faint carbon characters reflect 1920-1921 wireless reception gaps on the original sheet.
