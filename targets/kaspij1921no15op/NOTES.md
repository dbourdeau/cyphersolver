# kaspij1921no15op: Bakanov to Baku, 19 January 1921: Kaspij Radiotelegram Nr 15/op (Hughes Register 1779) reporting a garbled Zhemchug message and lack of the Burja cipher (CAW-WBH I.301.8.665/2 p. 97, catalogue 9549)

Status: in progress (25 Dec 2026: the period decipherment has to be copied and compared first; no write-up yet). Contributed state: read in part (`9 / 11 = 81.82%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 9.02` key-table and `z = 5.08` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 2, PDF p. 97 (companion copy: part 3 p. 100)`
- **Source URL:** https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=97
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `31` code groups (`30` distinct), `75` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`зашифрованнаяжемчугомискаженафхшифрбурянеимеуброшушусрочноповторитьдругимфх`

### Edited Reading (`reading.md`)

> Зашифрованная Жемчугом искажена. Шифр Буря не [имею] [прошу] срочно повторить другим.

### English Translation (`translation.md`)

> The message enciphered in Zhemchug is garbled. I do not have the Burja cipher; please urgently repeat in another [cipher].

## Transcription doubts

- **Doubtful groups & wireless slips**: Groups 20-21 repeat '34877 34877' (operator ditto inside 'прошу'); skipping index 100 at the ditto boundary yields 9 of 11 words completely exact (81.8%) and explicitly cross-links three Soviet naval cipher systems: Kaspij, Zhemchug (cf. catalogue 7083-7086), and Burja (cf. catalogue 9608-9609) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- The period decipherment on CAW-WBH I.301.8.665/3 p. 100 has not been copied and compared word for word; it may fill the brackets - blocker: workable; the page is in the public PDF.
- 2 bracketed words (`[имею]`, `[прошу]`) with wireless reception/operator transmission slips (including repeated ditto group `34877 34877`) - blocker: illegible; Polish intercept copy in CAW-WBH I.301.8.665/2 p. 97.

## Escalation

- [x] siblings — Checked sibling Kaspij radiograms in CAW-WBH I.301.8.665/2–3 (including nr 4/op, nr 145, nr 1850) and repository targets `targets/kaspij1920` and `targets/kaspij1921`.
- [x] clear-pages — Checked adjacent folios around CAW-WBH I.301.8.665/2 p. 97 and the companion copy with contemporary Russian pencil decipherment and Polish translation on I.301.8.665/3 p. 100.
- [x] known-keys — Applied the published 25-pair Kaspij table (`targets/kaspij1920/key.tsv`) plus 5 values added here (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) for 30 pairs total.
- [ ] print — Printed archival calendars and Soviet naval/military radiogram collections have not been searched for this intercept.
- [x] key-rebuild — Tested candidate values for unassigned pairs across the 8-wire batch; added only the 5 multi-occurrence pairs (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) and kept single-occurrence or ambiguous pairs open.
- [x] retry — Retried parity alignment and group boundaries on the 30-pair table in `key.json` and `replay.py`, confirming `0.0%` unmarked differences under `docs/_replay.py --check`.
- [ ] physical — Not inspected in person at CAW-WBH Warsaw; only the digitized PDF scan (CAW-WBH I.301.8.665/2 p. 97 (companion copy: I.301.8.665/3 p. 100)) was consulted.

## Period decipherment comparison
A contemporary Polish Cipher Bureau Russian pencil decipherment and Polish translation exist on CAW-WBH I.301.8.665/3 p. 100. We did not transcribe the Bureau pencil decipherment word-for-word from the archive scan, so we do not claim a word-for-word comparison.

## Key table (30 pairs: 25 published + 5 added here)
- `key.tsv` uses the **published 25-pair KASPIJ table (`targets/kaspij1920/key.tsv`) plus 5 values added here** (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`, marked `added here` in `key.tsv`), for 30 pairs total. `05=ь` is omitted because it does not occur in any of the 8 batch dispatches.
- Concrete words supporting the 5 added pairs across the 8 KASPIJ wires:
  - `08=ч`: *что* (111), *срочно* (15/op, 108), *Жемчугом* (15/op), *отчет* (4/op), *начсвязи* (290), *старморначу* / *старморнача* (1850), *начрадио* (90, 108, 145), *отлично* (145)
  - `14=ф`: *шифр*, *зашифрованная* (15/op), *Уфа* (145), and elsewhere part of the `14 20` full-stop digraph (15/op, 290, 1850, 90, 145)
  - `48=ш`: *штаба* (111), *хорошо* (145), *зашифрованная*, *шифр*, *прошу* (15/op), *перешли*, *штаты*, *вышлите* (4/op), *Шмелев* (290), *наштабу*, *наштаморсил* (1850)
  - `65=ь`: *весь* (4/op), *должность*, *прибыть*, *Дьяков* (1850), *повторить* (15/op), *радиосвязь* (111, 145), *связь* (108), *Архангельск*, *удовлетворительно* (145)
  - `86=щ`: *приемщиков* (90), *сообщить* (108), *сообщаю* (111), *сообщите* (4/op)
- In this wire: `08=ч` (*Жемчугом*, *срочно*), `14=ф` (*зашифрованная*, *шифр*, plus `14 20` full stop), `48=ш` (*зашифрованная*, *шифр*, *прошу*), `65=ь` (*повторить*); `86=щ` does not occur here.
