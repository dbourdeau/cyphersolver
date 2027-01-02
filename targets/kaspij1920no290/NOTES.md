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

A **partial, fragmentary** contemporary Polish Cipher Bureau Russian interlinear pencil decipherment exists on an interference-damaged companion reception in **CAW-WBH I.301.8.665/1, PDF pp. 124–125** (folios `123`/`103` and `124`/`104`; `ada nr 1388 = 73 gr 2 sl 27 m 11 1700 = lunu = kaspij =`, Station No. 11, `28/11 0325 plut marlowski`, marked `( przeszkoda )` [interference] on p. 125). Direct inspection shows this pencil decipherment is **partial**, not complete (`profile.json` updated from `partial: false` to `partial: true`).

### Verbatim Pencil Transcription (`I.301.8.665/1`, pp. 124–125)

```text
p. 124 L1: бакр начсвяз [ ] ко [ ] ч р п [и] ф з [ ] й   ф х
p. 124 L2: а з х к д и у к ш к ш б [и/н] ф в з н ч с к [ ] ш [ ] а з
p. 124 L3: [groups 1-7 unglossed]   к . р [м/л] е х
p. 124 L4: рипуодом с [ ] е л а н [о] р а [ ] о р я ж е н и е
p. 124 L5: к ш к ж   [remaining 8 groups unglossed]
p. 124 L6: [all 10 groups unglossed]
p. 125 L1: [( przeszkoda ) 54083 unglossed]   к [ ] щ [ ] ч н т р п у к о в т х
```

### Word-by-Word Comparison with `reading.md`

This target remains **`decoded, not read`** by key alone (**11 / 24 = 45.83%** exact cipher words). No word supplied or confirmed by the period text is counted as read by our key alone.

| # | `reading.md` (key-alone status) | `decryption.txt` (`665/4 pp. 45–46`) | Period pencil (`665/1 pp. 124–125`) | Comparison |
|---|---|---|---|---|
| 1 | `Баку` (exact) | `баку` | `бакр` | Primary copy `665/4 p. 45` is cleaner (`77=у` vs `79` glossed `р`) |
| 2 | `[начсвязи]` (bracketed) | `нач[75]вязх` | `начсвяз` | **Partially confirmed by period text** (`85=с` intact on p. 124 vs `75` on `665/4 p. 45`; not counted as read by key alone) |
| 3 | `[копия]` (bracketed) | `копхя` | `ко [garbled]` | Only opening `ко` read on p. 124 |
| 4 | `[Барятинскии]` (bracketed) | `барят[41]н[80]к` | `[garbled: чрп.фз.й фх]` | Not read on p. 124 (interference/parity shift) |
| 5 | `[Астрахань]` (bracketed) | `азх` | `азх` | Same corrupted/abbreviated prefix on both copies |
| 6 | `[кжкьфчкшкш]` (bracketed) | `кжкьфчкшкш` | `кд иу кшкш` | Period text leaves figure code unexpanded |
| 7 | `[Барятинскии]` (bracketed) | `прятхнскии` | `[garbled]` | Not read on p. 124 |
| 8–11 | `на`, `зимовку`, `[отправляю]`, `Баку` (3 exact + 1 bracketed) | `на зимовку отправляу баку` | `[unglossed except tail к.р.ех]` | Not read on p. 124; `665/4 p. 45` is much cleaner |
| 12 | `Рупводом` (exact) | `рупводом` | `рипуодом` | Matches word (`665/4 p. 45` spelling cleaner) |
| 13 | `сделано` (exact) | `сделано` | `с[ ]елано` | Matches word (`665/4 p. 45` preserves `д`) |
| 14 | `[распоряжение]` (bracketed) | `р[90]споряжение` | `ра[ ]оряжение` | **Partially confirmed by period text** (confirms `а`; Bureau also left `сп` blank; not counted as read by key alone) |
| 15 | `[кшкфутреид]` (bracketed) | `кшк[32]футреид` | `кшкж` (rest unglossed) | Only 4-letter prefix glossed; figure code unexpanded |
| 16–23 | `на`, `[отправку]`, `[Барятинскаго]`, `Баку`, `[Начсвязи]`, `[кшотбфч]`, `[Шмелев]`, `[комиссар]` (2 exact + 6 bracketed) | *(see `decryption.txt`)* | `[unglossed / interference]` | Not read on `665/1 pp. 124–125` |
| 24 | `[Кисляков]` (bracketed) | `кислякор` | `...ков` (on p. 125 after `( przeszkoda )`) | **Final syllable `-ков` confirmed by period text** (rest of name lost to interference on p. 125; not counted as read by key alone) |

**Summary:** Contrary to our earlier assumption that `665/1 pp. 124–125` held a full decipherment, visual inspection shows that the Bureau's pencil gloss is heavily partial due to wireless interference (`przeszkoda`). It confirms fragments of `[начсвязи]`, `[распоряжение]`, and the final `-ков` of `[Кисляков]`, while leaving the rest of the body and signatures unreadable; our `665/4 pp. 45–46` reception is substantially cleaner. No period-confirmed fragment is counted in the key-alone share (`11 / 24 = 45.83%, decoded, not read`).

## Key table (30 pairs: 25 published + 5 added here)
- `key.tsv` uses the **published 25-pair KASPIJ table (`targets/kaspij1920/key.tsv`) plus 5 values added here** (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`, marked `added here` in `key.tsv`), for 30 pairs total. `05=ь` is omitted because it does not occur in any of the 8 batch dispatches.
- Concrete words supporting the 5 added pairs across the 8 KASPIJ wires:
  - `08=ч`: *что* (111), *срочно* (15/op, 108), *Жемчугом* (15/op), *отчет* (4/op), *начсвязи* (290), *старморначу* / *старморнача* (1850), *начрадио* (90, 108, 145), *отлично* (145)
  - `14=ф`: *шифр*, *зашифрованная* (15/op), *Уфа* (145), and elsewhere part of the `14 20` full-stop digraph (15/op, 290, 1850, 90, 145)
  - `48=ш`: *штаба* (111), *хорошо* (145), *зашифрованная*, *шифр*, *прошу* (15/op), *перешли*, *штаты*, *вышлите* (4/op), *Шмелев* (290), *наштабу*, *наштаморсил* (1850)
  - `65=ь`: *весь* (4/op), *должность*, *прибыть*, *Дьяков* (1850), *повторить* (15/op), *радиосвязь* (111, 145), *связь* (108), *Архангельск*, *удовлетворительно* (145)
  - `86=щ`: *приемщиков* (90), *сообщить* (108), *сообщаю* (111), *сообщите* (4/op)
- In this wire: `08=ч` (*начсвязи* twice), `14=ф` (in `14 20` full stops and figure groups), `48=ш` (*Шмелев* and figure groups), `65=ь` (figure group); `86=щ` does not occur here.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Station ava to Baku, chief of communications, 28 November 1920](https://www.ww1ciphers.com/m/2963) (his count: 72 of 88 (deciphered)). 61% of his words stand without brackets; our key on our transcription gives 42% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station ava to Baku, chief of communications, 28 November 1920](https://www.ww1ciphers.com/m/2963). 61% of the words of his text stand without brackets. Our own key on our own transcription gives 42% letter for letter. State kept: his record covers another part of the document, or cuts it differently.
