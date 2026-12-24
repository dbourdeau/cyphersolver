# kaspij1920no290: Shmelev and Commissar Kislyakov (Astrakhan) to Baku Chief of Communications, 28 November 1920: Kaspij Radiogram (Równe Log 290 / Dispatch 1388) on sending vessel Baryatinsky to Baku for winter lay-up (CAW-WBH I.301.8.665/4 pp. 45-46, catalogue 9551)

Status: decoded, not read (`11 / 24 = 45.83%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 8.47` key-table and `z = 5.26` digit-shuffle, `0 / 5,000` exceedances).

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

- 13 bracketed words containing 8 unassigned pairs (`09`, `32`, `41`, `54`, `61`, `75`, `80`, `90`) and ciphered date/section figure groups - blocker: no-key-material; these pairs and figure codes are not in the 30-pair table.
- Parity shift at group 17 and single-digit wireless reception slips - blocker: illegible; Polish intercept copy in CAW-WBH I.301.8.665/4 pp. 45–46.

## Escalation

- [x] siblings — Checked sibling Kaspij radiograms in CAW-WBH I.301.8.665/4 and I.301.8.665/1 (including nr 90, nr 108, nr 111) and repository targets `targets/kaspij1920` and `targets/kaspij1921`.
- [x] clear-pages — Checked adjacent folios around CAW-WBH I.301.8.665/4 pp. 45–46 and the companion copy with contemporary Russian pencil decipherment on I.301.8.665/1 pp. 124–125.
- [x] known-keys — Applied the published 25-pair Kaspij table (`targets/kaspij1920/key.tsv`) plus 5 values added here (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) for 30 pairs total.
- [ ] print — Printed archival calendars and Soviet naval/military radiogram collections have not been searched for this intercept.
- [x] key-rebuild — Tested candidate values for unassigned pairs across the 8-wire batch; added only the 5 multi-occurrence pairs (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) and kept single-occurrence or ambiguous pairs open.
- [x] retry — Retried parity alignment and group boundaries on the 30-pair table in `key.json` and `replay.py`, confirming `0.0%` unmarked differences under `docs/_replay.py --check`.
- [ ] physical — Not inspected in person at CAW-WBH Warsaw; only the digitized PDF scan (CAW-WBH I.301.8.665/4 pp. 45-46 (companion copy: I.301.8.665/1 pp. 124-125)) was consulted.

## Period decipherment comparison
A contemporary Polish Cipher Bureau Russian pencil decipherment with interference gaps exists on CAW-WBH I.301.8.665/1 pp. 124–125. We did not transcribe the Bureau pencil decipherment word-for-word from the archive scan, so we do not claim a word-for-word comparison.

## Key table (30 pairs: 25 published + 5 added here)
- `key.tsv` uses the **published 25-pair KASPIJ table (`targets/kaspij1920/key.tsv`) plus 5 values added here** (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`, marked `added here` in `key.tsv`), for 30 pairs total. `05=ь` is omitted because it does not occur in any of the 8 batch dispatches.
- Concrete words supporting the 5 added pairs across the 8 KASPIJ wires:
  - `08=ч`: *что* (111), *срочно* (15/op, 108), *Жемчугом* (15/op), *отчет* (4/op), *начсвязи* (290), *старморначу* / *старморнача* (1850), *начрадио* (90, 108, 145), *отлично* (145)
  - `14=ф`: *шифр*, *зашифрованная* (15/op), *Уфа* (145), and elsewhere part of the `14 20` full-stop digraph (15/op, 290, 1850, 90, 145)
  - `48=ш`: *штаба* (111), *хорошо* (145), *зашифрованная*, *шифр*, *прошу* (15/op), *перешли*, *штаты*, *вышлите* (4/op), *Шмелев* (290), *наштабу*, *наштаморсил* (1850)
  - `65=ь`: *весь* (4/op), *должность*, *прибыть*, *Дьяков* (1850), *повторить* (15/op), *радиосвязь* (111, 145), *связь* (108), *Архангельск*, *удовлетворительно* (145)
  - `86=щ`: *приемщиков* (90), *сообщить* (108), *сообщаю* (111), *сообщите* (4/op)
- In this wire: `08=ч` (*начсвязи* twice), `14=ф` (in `14 20` full stops and figure groups), `48=ш` (*Шмелев* and figure groups), `65=ь` (figure group); `86=щ` does not occur here.
