# kaspij1920no90: Radio Chief Volynets and Military Commissar Yablonsky to Commander of Baku Sea Port, 12 November 1920: Kaspij Radiogram Nr 90 dispatching two receivers for petroleum products (CAW-WBH I.301.8.665/4 p. 66, catalogue 9552)

Status: in progress (25 Dec 2026: the period decipherment has to be copied and compared first; no write-up yet). Contributed state: read in part (`11 / 17 = 64.71%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 9.65` key-table and `z = 5.64` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 4, PDF p. 66 (companion copy: part 1 pp. 120, 123)`
- **Source URL:** https://web.archive.org/web/20200703133211id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_4.pdf#page=66
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `50` code groups (`50` distinct), `124` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`командирубакинскогоморскогопортафхдвухприемщиковзааолвчниемнептепродуктоввисилаунркикздрабопфхначрадиоволинцш[35]а[06]енкомяблонск`

### Edited Reading (`reading.md`)

> Командиру Бакинского морского порта. Двух приемщиков за [получением] [нефтепродуктов] [высылаю] нр [кикз] драбоп. Начрадио [Волинец] [военком] [Яблонски]

### English Translation (`translation.md`)

> To the Commander of the Baku Sea Port. I am sending two receiving officers to take delivery of petroleum products. No. [figure code]/op. Radio Chief Volynets, Military Commissar Yablonsky.

## Transcription doubts

- **Doubtful groups & wireless slips**: 50 five-digit groups on 665/4 p. 66 match the announced '50 gr' header. One digit slip inside the signature ('Волинц...') at index 216 shifts parity across the final 6 groups; Station 11 copy on 665/1 p. 123 appends '00000' supplying the final '0' of '40=и' in 'Яблонски' — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- The period decipherment on CAW-WBH I.301.8.665/1 p. 123 (opening on p. 120) has not been copied and compared word for word; it may fill the brackets - blocker: workable; the page is in the public PDF.
- 2 bracketed words containing unassigned pairs (`06`, `35` in closing signature) and ciphered dispatch number (`[кикз]`) - blocker: no-key-material; pairs `06` and `35` and the figure code are not in the 30-pair table.
- 4 bracketed words (`[получением]`, `[нефтепродуктов]`, `[высылаю]`, `[Волинец]` / `[Яблонски]` slips) with a parity slip at index 216 and wireless reception slips - blocker: illegible; Polish intercept copy in CAW-WBH I.301.8.665/4 p. 66.

## Escalation

- [x] siblings — Checked sibling Kaspij radiograms in CAW-WBH I.301.8.665/4 and I.301.8.665/1 (including nr 108, nr 111, nr 290) and repository targets `targets/kaspij1920` and `targets/kaspij1921`.
- [x] clear-pages — Checked adjacent folios around CAW-WBH I.301.8.665/4 p. 66 and companion copies with contemporary Russian pencil decipherment on I.301.8.665/1 pp. 120, 123.
- [x] known-keys — Applied the published 25-pair Kaspij table (`targets/kaspij1920/key.tsv`) plus 5 values added here (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) for 30 pairs total.
- [ ] print — Printed archival calendars and Soviet naval/military radiogram collections have not been searched for this intercept.
- [x] key-rebuild — Tested candidate values for unassigned pairs across the 8-wire batch; added only the 5 multi-occurrence pairs (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) and kept single-occurrence or ambiguous pairs open.
- [x] retry — Retried parity alignment and group boundaries on the 30-pair table in `key.json` and `replay.py`, confirming `0.0%` unmarked differences under `docs/_replay.py --check`.
- [ ] physical — Not inspected in person at CAW-WBH Warsaw; only the digitized PDF scan (CAW-WBH I.301.8.665/4 p. 66 (companion copies: I.301.8.665/1 pp. 120, 123)) was consulted.

## Period decipherment comparison
A contemporary Polish Cipher Bureau Russian pencil decipherment exists on CAW-WBH I.301.8.665/1 p. 123 (with opening worked on p. 120). We did not transcribe the Bureau pencil decipherment word-for-word from the archive scan, so we do not claim a word-for-word comparison.

## Key table (30 pairs: 25 published + 5 added here)
- `key.tsv` uses the **published 25-pair KASPIJ table (`targets/kaspij1920/key.tsv`) plus 5 values added here** (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`, marked `added here` in `key.tsv`), for 30 pairs total. `05=ь` is omitted because it does not occur in any of the 8 batch dispatches.
- Concrete words supporting the 5 added pairs across the 8 KASPIJ wires:
  - `08=ч`: *что* (111), *срочно* (15/op, 108), *Жемчугом* (15/op), *отчет* (4/op), *начсвязи* (290), *старморначу* / *старморнача* (1850), *начрадио* (90, 108, 145), *отлично* (145)
  - `14=ф`: *шифр*, *зашифрованная* (15/op), *Уфа* (145), and elsewhere part of the `14 20` full-stop digraph (15/op, 290, 1850, 90, 145)
  - `48=ш`: *штаба* (111), *хорошо* (145), *зашифрованная*, *шифр*, *прошу* (15/op), *перешли*, *штаты*, *вышлите* (4/op), *Шмелев* (290), *наштабу*, *наштаморсил* (1850)
  - `65=ь`: *весь* (4/op), *должность*, *прибыть*, *Дьяков* (1850), *повторить* (15/op), *радиосвязь* (111, 145), *связь* (108), *Архангельск*, *удовлетворительно* (145)
  - `86=щ`: *приемщиков* (90), *сообщить* (108), *сообщаю* (111), *сообщите* (4/op)
- In this wire: `08=ч` (*получением*, *начрадио*), `14=ф` (in `14 20` full stops), `48=ш` (inside garbled signature), `86=щ` (*приемщиков*); `65=ь` does not occur here.
