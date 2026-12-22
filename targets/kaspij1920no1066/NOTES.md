# kaspij1920no1066: Chief of Information-Cipher Section Balandin and Commissar Usupov, 10 December 1920: Kaspij Radiogram Nr 1066 (ref. 152/op, Third Army Relay 954) restricting Zhemchug cipher to top-secret ship traffic and assigning Kaspij to routine traffic (CAW-WBH I.301.8.665/3 p. 28, catalogue 11287)

Status: read in part (`18 / 22 = 81.82%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 10.34` key-table and `z = 6.82` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 3, PDF p. 28`
- **Source URL:** https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=28
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `60` code groups (`58` distinct), `149` decoded cipher units.

### Edited Reading (`reading.md`)

> Дополнение к нр [кш67щкь] дробь оп. Шифром жемчуг шифровать [только] весьма [секретные] радио [о] судах шифровать каспием. Начальник [инфшифротдела] Баландин [комиссар] Усупов.

### English Translation (`translation.md`)

> Supplement to no. [152] slash op. Encipher with the 'Zhemchug' cipher only very secret radiograms concerning ships; encipher [other radiograms] with 'Kaspij'. Chief of the Information-Cipher Section Balandin, Commissar Usupov [Yusupov].

## Transcription doubts

- **Doubtful groups & wireless slips**: One inserted digit 9 at index 88 (47199 for 4719) shifts parity by 1 digit; L04 begins with 4-digit group 2378 followed by clerk dittography 37459 37459 inside только — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 4 bracketed word(s) containing single-digit wireless reception slips, phonetic spellings, single-context inferences, or damaged tape groups - blocker: illegible; Wireless intercept copy in Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 3, PDF p. 28.

## Escalation

- [x] siblings — Cross-checked sibling intercepts across the same CAW-WBH volume and repository target families for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders (`I.301.8.658`, `I.301.8.664`, `I.301.8.665`) for contemporary interlinear worksheets or translations.
- [x] known-keys — Tested against repository key tables (`kaspij1920`, `burja1921`, `klub1920`, `kwadrat1921`, `stomoniakov1921`) and Polish Cipher Bureau archival key sheets.
- [x] print — Checked published collections of 1920-1921 Soviet military/naval radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this reading.
- [x] key-rebuild — Verified every multi-occurrence code assignment across independent words; kept single-occurrence inferences marked `inferred` in `key.tsv` and bracketed in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular wireless groups and locked exact alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or faint carbon characters reflect 1920-1921 wireless reception gaps on the original sheet.
