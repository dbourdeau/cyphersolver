# kaspij1920no111: Radio Chief Volynets and Military Commissar Yablonsky to Chief Radio Officer of Caspian Sea Staff, 28 November 1920: Kaspij Radiogram Nr 111 (98/op) announcing established radio link with Rostov-on-Don (CAW-WBH I.301.8.665/4 pp. 42-43, catalogue 8539)

Status: read in part (`12 / 15 = 80.00%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 10.14` key-table and `z = 6.05` digit-shuffle, `0 / 5,000` exceedances).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 4, PDF pp. 42-43`
- **Source URL:** https://web.archive.org/web/20200703133211id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_4.pdf#page=42
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `42` code groups (`41` distinct), `100` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`главрадуштабакаспморясообщаучтоусхановленарадиосвязьсростосг[35]вомнадонуна[0?]радиоволинецвоенкомяблонски`

### Edited Reading (`reading.md`)

> Главраду штаба Каспморя [сообщаю] что [установлена] радиосвязь с [Ростовом] на Дону [начрадио] Волинец военком Яблонски

### English Translation (`translation.md`)

> To the Chief Radio Officer of the Caspian Sea Staff: I report that radio communication has been established with Rostov-on-Don. Radio Chief Volynets, Military Commissar Yablonsky.

## Transcription doubts

- **Doubtful groups & wireless slips**: Run 1 Group 25 is 2-digit '35' (preserving even pair alignment, representing doubled syllable inside 'Росто[вом]'). At the page break between p. 42 and p. 43, p. 42 writes '50990 60990 7199' while p. 43 repeats 'nr 98/op 50990 87199' before continuing '31409 ... 56640'; dropping the p. 42 duplicate '60990' and restoring the 5-digit width '?7199' yields 12 of 15 words exact (80.0%) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 3 bracketed words (`[сообщаю]`, `[установлена]`, `[начрадио]`) with a damaged digit (`0?`) at the p. 42–43 page break and wireless reception slips - blocker: illegible; Polish intercept copy in CAW-WBH I.301.8.665/4 pp. 42–43.
- 1 bracketed word (`[Ростовом]`) containing unassigned pair `35` (2-digit group) - blocker: no-key-material; `35` is not assigned in the 30-pair table.

## Escalation

- [x] siblings — Checked sibling Kaspij radiograms in CAW-WBH I.301.8.665/4 (including Radio 110 on p. 42 and Radio 112 on p. 43) and repository targets `targets/kaspij1920` and `targets/kaspij1921`.
- [x] clear-pages — Checked adjacent folios around CAW-WBH I.301.8.665/4 pp. 42–43 (including sibling Radio 110 directly above Radio 111 on p. 42, read in full by the Polish Bureau in I.301.8.665/3 pp. 89–90, issue #3136); no standalone Bureau decipherment of Radio 111 (`98/op`) was located.
- [x] known-keys — Applied the published 25-pair Kaspij table (`targets/kaspij1920/key.tsv`) plus 5 values added here (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) for 30 pairs total.
- [ ] print — Printed archival calendars and Soviet naval/military radiogram collections have not been searched for this intercept.
- [x] key-rebuild — Tested candidate values for unassigned pairs across the 8-wire batch; added only the 5 multi-occurrence pairs (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) and kept single-occurrence or ambiguous pairs open.
- [x] retry — Retried parity alignment and group boundaries on the 30-pair table in `key.json` and `replay.py`, confirming `0.0%` unmarked differences under `docs/_replay.py --check`.
- [ ] physical — Not inspected in person at CAW-WBH Warsaw; only the digitized PDF scan (CAW-WBH I.301.8.665/4 pp. 42-43) was consulted.

- **Sibling Bureau reading & header correction:** On CAW-WBH I.301.8.665/4 p. 42, Radio 110 stands directly above Radio 111 and was read in full by the Polish Bureau (665/3 pp. 89–90; issue #3136), reporting the same radio contact with Rostov-on-Don. Radio 111's sheet number is `98/op` (not `97/op`; `nr 97/op 50990 87199` on p. 43 belongs to Radio 112, so `60990` is not a copy of p. 43).

## Key table (30 pairs: 25 published + 5 added here)
- `key.tsv` uses the **published 25-pair KASPIJ table (`targets/kaspij1920/key.tsv`) plus 5 values added here** (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`, marked `added here` in `key.tsv`), for 30 pairs total. `05=ь` is omitted because it does not occur in any of the 8 batch dispatches.
- Concrete words supporting the 5 added pairs across the 8 KASPIJ wires:
  - `08=ч`: *что* (111), *срочно* (15/op, 108), *Жемчугом* (15/op), *отчет* (4/op), *начсвязи* (290), *старморначу* / *старморнача* (1850), *начрадио* (90, 108, 145), *отлично* (145)
  - `14=ф`: *шифр*, *зашифрованная* (15/op), *Уфа* (145), and elsewhere part of the `14 20` full-stop digraph (15/op, 290, 1850, 90, 145)
  - `48=ш`: *штаба* (111), *хорошо* (145), *зашифрованная*, *шифр*, *прошу* (15/op), *перешли*, *штаты*, *вышлите* (4/op), *Шмелев* (290), *наштабу*, *наштаморсил* (1850)
  - `65=ь`: *весь* (4/op), *должность*, *прибыть*, *Дьяков* (1850), *повторить* (15/op), *радиосвязь* (111, 145), *связь* (108), *Архангельск*, *удовлетворительно* (145)
  - `86=щ`: *приемщиков* (90), *сообщить* (108), *сообщаю* (111), *сообщите* (4/op)
- In this wire: `08=ч` (*что*), `48=ш` (*штаба*), `65=ь` (*радиосвязь*), `86=щ` (*сообщаю*); `14=ф` does not occur here.
