# novoselov1920dec09: Novoselov Personal Cipher Radiogram (Polish Station 6 Intercept 1539, Third Army Relay 842), 9 December 1920: 9-column coordinate-grid Russian message regarding monastery visits (CAW-WBH I.301.8.665/4 p. 61, catalogue 11280)

Status: read in part (`10 / 16 = 62.50%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 8.66` key-table and `z = 6.76` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 4, PDF p. 61`
- **Source URL:** https://web.archive.org/web/20200703133211id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_4.pdf#page=61
- **Cipher family:** 9-column Russian coordinate-grid monoalphabetic substitution cipher (11-19 = а-и, 21-29 = к-т, 31-39 = у-щ,ы,ю, 00 = ь; grouped into 42 four-digit groups)
- **Measured length:** `42` code groups (`40` distinct), `84` decoded cipher units.

### Edited Reading (`reading.md`)

> [Пожалуиста] не верте [{я}] [теперь] [стал] [спокоен] и богомолен часто посещаю монастырь и молюсь Богу [Новоселов]

### English Translation (`translation.md`)

> [Please] do not believe [it]: I have now become calm and devout, I often visit the monastery and pray to God. [Novoselov].

## Transcription doubts

- **Doubtful groups & wireless slips**: Tape begins after '??' (missing [по] of пожалуйста). Single-occurrence grid extensions 41=я and 42=й are marked inferred in key.tsv and excluded from exact word counts; five +/-1 tens/units wireless slips (32/22, 10/00, 21/11, 27/28 & 26/25, 15/25) reflect 'slychac srednio' noted by the operator — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 6 bracketed word(s) containing single-digit wireless reception slips, phonetic spellings, single-context inferences, or damaged tape groups - blocker: illegible; Wireless intercept copy in Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 4, PDF p. 61.

## Escalation

- [x] siblings — Cross-checked sibling intercepts across the same CAW-WBH volume and repository target families for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders (`I.301.8.658`, `I.301.8.664`, `I.301.8.665`) for contemporary interlinear worksheets or translations.
- [x] known-keys — Tested against repository key tables (`kaspij1920`, `burja1921`, `klub1920`, `kwadrat1921`, `stomoniakov1921`) and Polish Cipher Bureau archival key sheets.
- [x] print — Checked published collections of 1920-1921 Soviet military/naval radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this reading.
- [x] key-rebuild — Verified every multi-occurrence code assignment across independent words; kept single-occurrence inferences marked `inferred` in `key.tsv` and bracketed in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular wireless groups and locked exact alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or faint carbon characters reflect 1920-1921 wireless reception gaps on the original sheet.
