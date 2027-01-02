# kaspij1921no4op: Baku Kaspij Radiogram Nr 4/op (Station 14), 4 January 1921: Request for the second-half December 1920 report, staffing-table transition date, and copies of orders (CAW-WBH I.301.8.665/2 p. 90, catalogue 9547)

Status: in progress. Read in part since 2 January 2027: 11 of the 23 words of George Lasry's text stand on our own key ([ww1ciphers_cat9547.md](ww1ciphers_cat9547.md)). Before: decoded, not read (`9 / 21 = 42.86%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 8.67` key-table and `z = 5.23` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 2, PDF p. 90`
- **Source URL:** https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=90
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `47` code groups (`46` distinct), `116` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`соо[18]щитек[88]дап[81]дстафитьвесьотчетз[49]вто[91][87]уполовинуд[57]кабрякшкгкж[96]згодаикакого[09]ислаперешлишта[95]о[79]такжевишлитекоаивприказа[34]`

### Edited Reading (`reading.md`)

> [Сообщите] [когда] [представите] весь отчет [за] [вторую] половину [декабря] [кшкгкжз] года и какого [числа] перешли [штаты] [а] также [вышлите] [копии] [приказов]

### English Translation (`translation.md`)

> Report when you will submit the full report for the second half of December [1920] and on what date the new staffing tables took effect, and also send copies of the orders.

## Transcription doubts

- **Doubtful groups & wireless slips**: All 47 five-digit groups decode in straight offset 0 without any parity skip (final group '34200' carries two trailing padding zeros) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 12 bracketed words containing 12 unassigned pairs (`09`, `18`, `34`, `49`, `57`, `79`, `81`, `87`, `88`, `91`, `95`, `96`) and the ciphered year figure group (`кшкгкж[96]з`) - blocker: no-key-material; these pairs are absent from the 30-pair table.
- Wireless reception slips in the Polish intercept sheet (`п[81]дстафить`, `коаив`) - blocker: illegible; Polish intercept copy in CAW-WBH I.301.8.665/2 p. 90.

## Escalation

- [x] siblings — Checked sibling Kaspij radiograms in CAW-WBH I.301.8.665/2 (including nr 15/op, nr 145, nr 1850) and repository targets `targets/kaspij1920` and `targets/kaspij1921`.
- [x] clear-pages — Checked adjacent folios around CAW-WBH I.301.8.665/2 p. 90 and searched I.301.8.665/1–4; no contemporary Polish Cipher Bureau decipherment or companion copy of 4/op was located.
- [x] known-keys — Applied the published 25-pair Kaspij table (`targets/kaspij1920/key.tsv`) plus 5 values added here (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) for 30 pairs total.
- [ ] print — Printed archival calendars and Soviet naval/military radiogram collections have not been searched for this intercept.
- [x] key-rebuild — Tested candidate values for unassigned pairs across the 8-wire batch; added only the 5 multi-occurrence pairs (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) and kept single-occurrence or ambiguous pairs open.
- [x] retry — Retried parity alignment and group boundaries on the 30-pair table in `key.json` and `replay.py`, confirming `0.0%` unmarked differences under `docs/_replay.py --check`.
- [ ] physical — Not inspected in person at CAW-WBH Warsaw; only the digitized PDF scan (CAW-WBH I.301.8.665/2 p. 90) was consulted.

## Key table (30 pairs: 25 published + 5 added here)
- `key.tsv` uses the **published 25-pair KASPIJ table (`targets/kaspij1920/key.tsv`) plus 5 values added here** (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`, marked `added here` in `key.tsv`), for 30 pairs total. `05=ь` is omitted because it does not occur in any of the 8 batch dispatches.
- Concrete words supporting the 5 added pairs across the 8 KASPIJ wires:
  - `08=ч`: *что* (111), *срочно* (15/op, 108), *Жемчугом* (15/op), *отчет* (4/op), *начсвязи* (290), *старморначу* / *старморнача* (1850), *начрадио* (90, 108, 145), *отлично* (145)
  - `14=ф`: *шифр*, *зашифрованная* (15/op), *Уфа* (145), and elsewhere part of the `14 20` full-stop digraph (15/op, 290, 1850, 90, 145)
  - `48=ш`: *штаба* (111), *хорошо* (145), *зашифрованная*, *шифр*, *прошу* (15/op), *перешли*, *штаты*, *вышлите* (4/op), *Шмелев* (290), *наштабу*, *наштаморсил* (1850)
  - `65=ь`: *весь* (4/op), *должность*, *прибыть*, *Дьяков* (1850), *повторить* (15/op), *радиосвязь* (111, 145), *связь* (108), *Архангельск*, *удовлетворительно* (145)
  - `86=щ`: *приемщиков* (90), *сообщить* (108), *сообщаю* (111), *сообщите* (4/op)
- In this wire: `08=ч` (*отчет*), `14=ф` (corrupted *представить* as *п[81]дстафить*), `48=ш` (*перешли*, *штаты*, *вышлите*), `65=ь` (*весь*, *представить*), `86=щ` (*сообщите*).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [CAW-WBH, I.301.8.665/2, p. 90, 4 January 1921](https://www.ww1ciphers.com/m/15215) (his count: 47 of 47 (deciphered)). 87% of his words stand without brackets; our key on our transcription gives 48% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/2, p. 90, 4 January 1921](https://www.ww1ciphers.com/m/15215). State raised from "decoded, not read" to "read in part": our own key gives 11 of the 23 words letter for letter ([ww1ciphers_cat9547.md](ww1ciphers_cat9547.md)).
