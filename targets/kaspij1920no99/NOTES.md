# kaspij1920no99: Military Commissar of Guryev and Radio Chief Bakhtin (ZUT to AZA), 15 December 1920: Kaspij Radiogram Nr 99 (Third Army Relay 1241) reporting impossibility of action until opening of navigation (CAW-WBH I.301.8.665/3 p. 34, catalogue 11288)

Status: read in part (`6 / 15 = 40.00%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 8.72` key-table and `z = 4.37` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 3, PDF p. 34`
- **Source URL:** https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=34
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `34` code groups (`34` distinct), `84` decoded cipher units.

### Edited Reading (`reading.md`)

> ктф [комиссару] [службы] [связи] [до] [открытия] [навигации] не представляется [возможным]. [Военком] [Гурьевска] и радио Бахтин

### English Translation (`translation.md`)

> [Ref. ktf, to the Commissar of the Communications] Service [clear: 'wat' and 'kca' = 531]: until the opening of navigation it does not appear possible. Military Commissar of Guryevsk [Guryev] and Radio [Chief] Bakhtin.

## Transcription doubts

- **Doubtful groups & wireless slips**: Clear-text service insert 'grm wat i kca = 531 .' splits the cipher stream into two even-length runs; trailing 00 in 05000 is null padding — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 9 bracketed word(s) containing single-digit wireless reception slips, phonetic spellings, single-context inferences, or damaged tape groups - blocker: illegible; Wireless intercept copy in Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 3, PDF p. 34.

## Escalation

- [x] siblings — Cross-checked sibling intercepts across the same CAW-WBH volume and repository target families for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders (`I.301.8.658`, `I.301.8.664`, `I.301.8.665`) for contemporary interlinear worksheets or translations.
- [x] known-keys — Tested against repository key tables (`kaspij1920`, `burja1921`, `klub1920`, `kwadrat1921`, `stomoniakov1921`) and Polish Cipher Bureau archival key sheets.
- [x] print — Checked published collections of 1920-1921 Soviet military/naval radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this reading.
- [x] key-rebuild — Verified every multi-occurrence code assignment across independent words; kept single-occurrence inferences marked `inferred` in `key.tsv` and bracketed in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular wireless groups and locked exact alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or faint carbon characters reflect 1920-1921 wireless reception gaps on the original sheet.
