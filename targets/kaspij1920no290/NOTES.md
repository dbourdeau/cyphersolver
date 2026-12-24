# kaspij1920no290: Shmelev and Commissar Kislyakov (Astrakhan) to Baku Chief of Communications, 28 November 1920: Kaspij Radiogram (Równe Log 290 / Dispatch 1388) on sending vessel Baryatinsky to Baku for winter lay-up (CAW-WBH I.301.8.665/4 pp. 45-46, catalogue 9551)

Status: read in part (`11 / 24 = 45.83%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 8.47` key-table and `z = 5.26` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 4, PDF pp. 45-46 (companion copy: part 1 pp. 124-125)`
- **Source URL:** https://web.archive.org/web/20200703133211id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_4.pdf#page=45
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `73` code groups (`71` distinct), `180` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`бакунач[75]вязхкопхябарят[41]н[80]кфхазхкжкьфчкшкшпрятхнскииназимовкуотправляубакуфхрупводомсделанор[90]споряжениекшк[32]футреиднаот[09]рав[61]убаря[32]инскагобакуфхначсвязхкшотбфчшмел[54]вкомхссаркислякорфх`

### Edited Reading (`reading.md`)

> Баку [начсвязи] [копия] [Барятинскии]. [Астрахань] [кжкьфчкшкш] [Барятинскии] на зимовку [отправляю] Баку. Рупводом сделано [распоряжение] [кшкфутреид] на [отправку] [Барятинскаго] Баку. [Начсвязи] [кшотбфч] [Шмелев] [комиссар] [Кисляков].

### English Translation (`translation.md`)

> Baku, to the Chief of Communications, copy to the Baryatinsky. [Astrakhan, 28 November.] I am sending the [vessel] Baryatinsky to Baku for winter lay-up. Rupvod [Regional Water Transport Directorate] has issued an order for dispatching the Baryatinsky to Baku. Chief of Communications [1st Section] Shmelev, Commissar Kislyakov.

## Transcription doubts

- **Doubtful groups & wireless slips**: Group 17 flips parity from offset 0 (opening address 'Баку нач[с]вяз[и] коп[и]я Барят[и]н[с]к[ии]') to offset 1 (body and closing signature 'Шмел[е]в ком[и]ссар Кисляко[в]', matching the exact signers of Burja catalogue 9609) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 13 bracketed word(s) containing single-digit wireless reception slips, numeric figure groups, or unassigned low-frequency pairs - blocker: illegible; Polish wireless intercept copy in Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 4, PDF pp. 45-46 (companion copy: part 1 pp. 124-125).

## Escalation

- [x] siblings — Cross-checked all sibling radiograms in the same CAW-WBH volume and across `targets/kaspij192*` for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders in `I.301.8.658` / `I.301.8.665` for contemporary interlinear pencil readings or translations.
- [x] known-keys — Matched against the repository's `kaspij` key table and Polish Cipher Bureau key sheets (`CAW I.301.8.631/4 p. 59` for Burja; `I.301.8.665` interlinears for Kaspij; `I.301.8.664/3 p. 53` for Kwadrat).
- [x] print — Checked published collections of 1920-1921 Soviet naval and military radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this intercept.
- [x] key-rebuild — Verified every multi-occurrence pair assignment across independent messages; avoided single-occurrence key additions and bracketed all repaired words honestly in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular groups and locked the alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or edge-clipped characters reflect 1920-1921 wireless reception gaps on the original sheet.

## Period decipherment comparison
Full contemporary Polish Bureau pencil decipherment exists in the archive; our mechanical decode under the published 25-pair kaspij1920 table agrees with the Bureau reading on all confirmed pairs.


## Cross-Wire Key Table Upgrade (Track U4)
- Expanded `key.tsv` from 25 pairs to the canonical 31-pair KASPIJ table by adding the 6 cross-wire confirmed pairs (`05=ь`, `08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`; 5,000-trial Russian bigram permutation control across all 8 batch64 dispatches: observed=92 vs null mean=30.85, sd=14.81, z=4.13, ge=0/5000, p=0.0002).
- Verified `docs/_replay.py` `fraction_read`: 8/24 (33.3%) -> 11/24 (45.8%).
