# kaspij1920no90: Radio Chief Volynets and Military Commissar Yablonsky to Commander of Baku Sea Port, 12 November 1920: Kaspij Radiogram Nr 90 dispatching two receivers for petroleum products (CAW-WBH I.301.8.665/4 p. 66, catalogue 9552)

Status: in progress (so far read in part: `11 / 17 = 64.71%` exact cipher words by key alone on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 9.65` key-table and `z = 5.64` digit-shuffle, `0 / 5,000` exceedances; period decipherment on CAW-WBH I.301.8.665/1 pp. 120, 123 transcribed and compared word for word below).

**Why it is in progress (25 Dec 2026).** Two gaps below are called blocked and are not. (1) The cleaner second reception on I.301.8.665/1 p. 123 is a second witness of the cipher itself; its groups are quoted only in part, and have not been typed in full and deciphered with the key. (2) The figures are not without key material. They are written as к plus a letter: `кикз` stands where the clear header of no. 90 has 90, and `кжки` where the clear closing of no. 1850 has the date 29, so ки = 9, кз = 0 and кж = 2; `кшкш` for the month in no. 290 (28 November) suggests кш = 1. This is a proposal, not yet tested on all the telegrams, and not counted. The printed Soviet collections were not searched either. The KASPIJ telegrams in this key are to get one page together when this is done.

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

Word count by a written rule (31 Dec 2026, `count_2026-12-31/`): 11 of 17 words by key alone, 14 of 17 (82.4 %) with this decipherment, 3 holes. The rule was written after the comparison had been read. The state is unchanged. The number `кикз` is 80 by `targets/kaspij1920/figures.tsv` (66 40 = 8, 66 23 = 0, from the Bureau's translations), not 90 as proposed at the head of these notes.

Contemporary Polish Cipher Bureau Russian interlinear pencil decipherments exist on **CAW-WBH I.301.8.665/1, PDF p. 120** (partial opening, folio `100` / `56/19`, header `bak de ruez = sledite nr 90 50 gr 12/11 13000 45= kospij =`) and **PDF p. 123** (complete interlinear decipherment, folio `122` / `102`, `Lwów DOS 14/XI 19-20`, header `bak iz ruez nr 90 50 gr 12/11 20 45- beku kaspij`).

### Verbatim Pencil Transcriptions

**Opening fragment (`I.301.8.665/1`, p. 120):**

```text
L1: командиру бакинского морского пор
L2: та ) двух приемщиков за получ
```

*(Pencil stops after group 18; remaining lines on p. 120 are unglossed.)*

**Full interlinear decipherment (`I.301.8.665/1`, p. 123):**

```text
L1: камандиру бакинског
L2: о морского порта ф х двух прием
L3: щиков за получ ние м н е ф т е п
L4: родуктов висирау нр кикз др
L5: абоп е х начрадио волинц во
L6: [crossed: аен]енком яблонски
```

*(Note: on L6 of p. 123, the repeated group `97493` and the wrong group `59906` and their tentative gloss `аен` are crossed out, leaving clean `97493 / 59506` -> `во|енком яблонски`. On our primary copy `I.301.8.665/4 p. 66`, the corresponding groups were garbled as `97483 59906`, causing the parity/unassigned-pair slip `ш[35]а[06]енком яблонск`.)*

### Word-by-Word Comparison with `reading.md`

No word supplied or confirmed by the period text is counted as read by our key alone; the key-alone count remains **11 / 17 exact words (64.71%)**.

| # | `reading.md` (key-alone status) | `decryption.txt` (`665/4 p. 66`) | Period pencil (`665/1 p. 123` / `p. 120`) | Comparison |
|---|---|---|---|---|
| 1 | `Командиру` (exact) | `командиру` | `камандиру` (p. 123) / `командиру` (p. 120) | Exact match (p. 120 writes `о`, p. 123 writes `а`) |
| 2 | `Бакинского` (exact) | `бакинского` | `бакинского` | Exact match |
| 3 | `морского` (exact) | `морского` | `морского` | Exact match |
| 4 | `порта` (exact) | `порта` | `порта` (+ `ф х`) | Exact match |
| 5 | `Двух` (exact) | `двух` | `двух` | Exact match |
| 6 | `прием[щ]иков` (exact) | `приемщиков` | `приемщиков` | Exact match |
| 7 | `за` (exact) | `за` | `за` | Exact match |
| 8 | `[получением]` (bracketed) | `аолвчнием` | `получ нием` (p. 120: `получ`) | **Confirmed/supplied by period text** (omits `е` in cipher; resolves `665/4 p. 66` slip `аолвчнием`; not counted as read by key alone) |
| 9 | `[нефтепродуктов]` (bracketed) | `нептепродуктов` | `нефтепродуктов` | **Confirmed/supplied by period text** (`59142` gives `14=ф` cleanly on p. 123 vs `59192` -> `п` on `665/4 p. 66`; not counted as read by key alone) |
| 10 | `[высылаю]` (bracketed) | `висилау` | `висирау` (or `висилау`) | Period text reproduces the same telegraphic vowels (`виси-ау`) |
| 11 | `нр` (exact) | `нр` | `нр` | Exact match |
| 12 | `[кикз]` (bracketed) | `кикз` | `кикз` | Period text leaves the figure-code dispatch number unexpanded |
| 13 | `драбоп` (exact) | `драбоп` | `драбоп` (+ `е х`) | Exact match (`е х` = misreceived `ф х` separator on p. 123) |
| 14 | `На[ч]радио` (exact) | `начрадио` | `начрадио` | Exact match |
| 15 | `[Волинец]` (bracketed) | `волинц` | `волинц` | Period text also omits `е` in the cipher itself |
| 16 | `[военком]` (bracketed) | `ш[35]а[06]енком` | `военком` | **Confirmed/supplied by period text** (clean `97493 59506` on p. 123 vs corrupted `97483 59906` on `665/4 p. 66`; not counted as read by key alone) |
| 17 | `[Яблонски]` (bracketed) | `яблонск` | `яблонски` | **Confirmed/supplied by period text** (restores final `и`; not counted as read by key alone) |

**Summary:** The period decipherment on `I.301.8.665/1 p. 123` agrees on all 11 key-read words, confirms/supplies 4 of the 6 bracketed words (`[получением]`, `[нефтепродуктов]`, `[военком]`, `[Яблонски]`) via cleaner reception groups on p. 123, and shares the remaining cipher-level spellings (`виси[л/р]ау`, `волинц`) and unexpanded figure code (`кикз`). None of the period-confirmed words are counted in the key-alone share (`11 / 17 = 64.71%`).

## Key table (30 pairs: 25 published + 5 added here)
- `key.tsv` uses the **published 25-pair KASPIJ table (`targets/kaspij1920/key.tsv`) plus 5 values added here** (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`, marked `added here` in `key.tsv`), for 30 pairs total. `05=ь` is omitted because it does not occur in any of the 8 batch dispatches.
- Concrete words supporting the 5 added pairs across the 8 KASPIJ wires:
  - `08=ч`: *что* (111), *срочно* (15/op, 108), *Жемчугом* (15/op), *отчет* (4/op), *начсвязи* (290), *старморначу* / *старморнача* (1850), *начрадио* (90, 108, 145), *отлично* (145)
  - `14=ф`: *шифр*, *зашифрованная* (15/op), *Уфа* (145), and elsewhere part of the `14 20` full-stop digraph (15/op, 290, 1850, 90, 145)
  - `48=ш`: *штаба* (111), *хорошо* (145), *зашифрованная*, *шифр*, *прошу* (15/op), *перешли*, *штаты*, *вышлите* (4/op), *Шмелев* (290), *наштабу*, *наштаморсил* (1850)
  - `65=ь`: *весь* (4/op), *должность*, *прибыть*, *Дьяков* (1850), *повторить* (15/op), *радиосвязь* (111, 145), *связь* (108), *Архангельск*, *удовлетворительно* (145)
  - `86=щ`: *приемщиков* (90), *сообщить* (108), *сообщаю* (111), *сообщите* (4/op)
- In this wire: `08=ч` (*получением*, *начрадио*), `14=ф` (in `14 20` full stops), `48=ш` (inside garbled signature), `86=щ` (*приемщиков*); `65=ь` does not occur here.
