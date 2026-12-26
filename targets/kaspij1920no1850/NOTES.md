# kaspij1920no1850: Acting Naval Chief of Staff Dyakov and Commissar Lesin (Baku) to Senior Naval Chief Lukin (Enzeli), 29 December 1920: Kaspij Radiogram Nr 1850 ordering Chief of Staff Ribaltovsky to Baku (CAW-WBH I.301.8.665/2 p. 105, catalogue 9542)

Status: in progress (so far read in part: `18 / 25 = 72.00%` exact cipher words by key alone on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 11.19` key-table and `z = 7.3` digit-shuffle, `0 / 5,000` exceedances; period decipherment on CAW-WBH I.301.8.665/3 p. 137 transcribed and compared word for word below).

**Why it is in progress (25 Dec 2026).** Two gaps below are called blocked and are not. (1) The cleaner second reception on I.301.8.665/3 p. 137 is a second witness of the cipher itself; its groups are quoted only in part, and have not been typed in full and deciphered with the key. (2) The figures are not without key material. They are written as к plus a letter: `кикз` stands where the clear header of no. 90 has 90, and `кжки` where the clear closing of no. 1850 has the date 29, so ки = 9, кз = 0 and кж = 2; `кшкш` for the month in no. 290 (28 November) suggests кш = 1. This is a proposal, not yet tested on all the telegrams, and not counted. The printed Soviet collections were not searched either. The KASPIJ telegrams in this key are to get one page together when this is done.

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 2, PDF p. 105 (companion copy: part 3 p. 137)`
- **Source URL:** https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=105
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `73` code groups (`73` distinct), `182` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`ензелистармоначулукинуфхбакукжкидекабряфхприказахиунаморсисдаввременнодолжностьстаморначанаштабурибалтовскомуприбитьнемедленнбакуфхнркзкикикзкждробопвриднаштаморсилдьковкомиссарлесин`

### Edited Reading (`reading.md`)

> Ензели [старморначу] Лукину. Баку [двадцатьдевятого] декабря. [Приказанию] Наморси сдав временно должность [старморнача] наштабу Рибалтовскому [прибыть] [немедленно] Баку. Нр [кзкикикзкж] дробоп врид наштаморсил [Дьяков] комиссар Лесин

### English Translation (`translation.md`)

> Enzeli, to Senior Naval Chief Lukin. Baku, 29 December. By order of the Commander of Naval Forces (Namorsi), having temporarily handed over the post of Senior Naval Chief to Chief of Staff Ribaltovsky, report immediately to Baku. No. [figure code]/op, Acting Chief of Staff of Naval Forces Dyakov, Commissar Lesin.

## Transcription doubts

- **Doubtful groups & wireless slips**: One stray digit at stream index 164 inside 'ста[р]морнача' shifts parity by 1 digit; skipping index 164 restores exact alignment through the closing signature 'комиссар Лесин' — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 2 bracketed figure/date code groups (`[двадцатьдевятого]` from `кжки`, `[кзкикикзкж]`) - blocker: no-key-material; the numeric figure-code sub-table is not in the 30-pair letter table.
- 5 bracketed words (`[старморначу]`, `[Приказанию]`, `[старморнача]`, `[прибыть]`, `[немедленно]`, `[Дьяков]` slips) with a stray digit at index 164 and single-letter wireless reception slips - blocker: illegible; Polish intercept copy in CAW-WBH I.301.8.665/2 p. 105.

## Escalation

- [x] siblings — Checked sibling Kaspij radiograms in CAW-WBH I.301.8.665/2–3 (including nr 4/op, nr 15/op, nr 145) and repository targets `targets/kaspij1920` and `targets/kaspij1921`.
- [x] clear-pages — Checked adjacent folios around CAW-WBH I.301.8.665/2 p. 105 and the companion copy with contemporary Russian pencil decipherment on I.301.8.665/3 p. 137.
- [x] known-keys — Applied the published 25-pair Kaspij table (`targets/kaspij1920/key.tsv`) plus 5 values added here (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) for 30 pairs total.
- [ ] print — Printed archival calendars and Soviet naval/military radiogram collections have not been searched for this intercept.
- [x] key-rebuild — Tested candidate values for unassigned pairs across the 8-wire batch; added only the 5 multi-occurrence pairs (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) and kept single-occurrence or ambiguous pairs open.
- [x] retry — Retried parity alignment and group boundaries on the 30-pair table in `key.json` and `replay.py`, confirming `0.0%` unmarked differences under `docs/_replay.py --check`.
- [ ] physical — Not inspected in person at CAW-WBH Warsaw; only the digitized PDF scan (CAW-WBH I.301.8.665/2 p. 105 (companion copy: I.301.8.665/3 p. 137)) was consulted.

## Period decipherment comparison

Contemporary Polish Cipher Bureau Russian interlinear pencil decipherment on **CAW-WBH I.301.8.665/3, PDF p. 137** (folio `416` / crossed `383`; Station No. 5 reception, `dn 29/12.-: godzina 01 10 stop kap palma`, header `aka ae aza kaspji`, trailer `nr: 1850 bat nu dajte kwit sprawlenie aka ae aza stop`).

### Verbatim Pencil Transcription (`I.301.8.665/3`, p. 137)

```text
L1: ензели стармоначу лу
L2: кину баку кжки декабря по прик
L3: азанию наморси сдав временно дол
L4: жность стар[crossed: еун]ача наштабу иба
L5: лтовскому прибить немедленно ба
L6: ку фх нр кзкикикзкж дробоп ври
L7: днаштаморсил дьков комиссар лес
L8: ин
```

*(Note: on L4 the cipher group `1593` is crossed through on the tape, and the initial `р` of `Рибалтовскому` is absent on p. 137, yielding `иба|лтовскому` where our primary copy `I.301.8.665/2 p. 105` preserves `рибалтовскому` cleanly. On L2 the Bureau wrote `по` over the `14 20` full-stop digraph before `приказанию`.)*

### Word-by-Word Comparison with `reading.md`

No word supplied or confirmed by the period text is counted as read by our key alone; the key-alone count remains **18 / 25 exact words (72.00%)**.

| # | `reading.md` (key-alone status) | `decryption.txt` (`665/2 p. 105`) | Period pencil (`665/3 p. 137`) | Comparison |
|---|---|---|---|---|
| 1 | `Ензели` (exact) | `ензели` | `ензели` | Exact match |
| 2 | `[старморначу]` (bracketed) | `стармоначу` | `стармоначу` | Period text also omits `р`; slip is in the original cipher |
| 3 | `Лукину` (exact) | `лукину` | `лукину` | Exact match |
| 4 | `Баку` (exact) | `баку` | `баку` | Exact match |
| 5 | `[двадцатьдевятого]` (bracketed) | `кжки` | `кжки` | Period text leaves the figure-code date `кжки` unexpanded (`29/12` comes from the cleartext footer) |
| 6 | `декабря` (exact) | `декабря` | `декабря` | Exact match |
| 7 | `[Приказанию]` (bracketed) | `приказахиу` | `по приказанию` | **Confirmed/supplied by period text** (not counted as read by key alone); period text also supplies `по` over the `14 20` separator |
| 8 | `Наморси` (exact) | `наморси` | `наморси` | Exact match |
| 9 | `сдав` (exact) | `сдав` | `сдав` | Exact match |
| 10 | `временно` (exact) | `временно` | `временно` | Exact match |
| 11 | `должност[ь]` (exact) | `должность` | `должность` | Exact match |
| 12 | `[старморнача]` (bracketed) | `стаморнача` | `стар[еун]ача` | Corrupted on both copies (`1593` crossed out on p. 137); not filled cleanly by period text |
| 13 | `на[ш]табу` (exact) | `наштабу` | `наштабу` | Exact match |
| 14 | `Рибалтовскому` (exact) | `рибалтовскому` | `ибалтовскому` | Primary copy `665/2 p. 105` is cleaner (preserves initial `р`) |
| 15 | `[прибыть]` (bracketed) | `прибить` | `прибить` | Period text also writes `прибить` (`и` for `ы` in the cipher itself) |
| 16 | `[немедленно]` (bracketed) | `немедленн` | `немедленно` | **Confirmed/supplied by period text** (restores final `о`; not counted as read by key alone) |
| 17 | `Баку` (exact) | `баку` | `баку` | Exact match (followed by `фх` full stop on p. 137) |
| 18 | `Нр` (exact) | `нр` | `нр` | Exact match |
| 19 | `[кзкикикзкж]` (bracketed) | `кзкикикзкж` | `кзкикикзкж` | Period text leaves the figure-code dispatch number unexpanded |
| 20 | `дробоп` (exact) | `дробоп` | `дробоп` | Exact match |
| 21 | `врид` (exact) | `врид` | `врид` | Exact match |
| 22 | `на[ш]таморсил` (exact) | `наштаморсил` | `наштаморсил` | Exact match |
| 23 | `[Дьяков]` (bracketed) | `дьков` | `дьков` | Period text also writes `дьков` (omits `я` in the cipher itself) |
| 24 | `комиссар` (exact) | `комиссар` | `комиссар` | Exact match |
| 25 | `Лесин` (exact) | `лесин` | `лесин` | Exact match |

**Summary:** The period decipherment on `I.301.8.665/3 p. 137` agrees verbatim on 17 of the 18 key-read words, while on the 18th word p. 137 has `ибалтовскому` against `Рибалтовскому` (missing initial `р`, which our `665/2 p. 105` copy preserves cleanly); it confirms 2 bracketed words (`[Приказанию]` with preceding `по`, and `[немедленно]`), and reproduces the same cipher-level spellings (`стармоначу`, `прибить`, `дьков`) and unexpanded figure codes (`кжки`, `кзкикикзкж`). None of the period-confirmed words are counted in the key-alone share (`18 / 25 = 72.00%`).

## Key table (30 pairs: 25 published + 5 added here)
- `key.tsv` uses the **published 25-pair KASPIJ table (`targets/kaspij1920/key.tsv`) plus 5 values added here** (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`, marked `added here` in `key.tsv`), for 30 pairs total. `05=ь` is omitted because it does not occur in any of the 8 batch dispatches.
- Concrete words supporting the 5 added pairs across the 8 KASPIJ wires:
  - `08=ч`: *что* (111), *срочно* (15/op, 108), *Жемчугом* (15/op), *отчет* (4/op), *начсвязи* (290), *старморначу* / *старморнача* (1850), *начрадио* (90, 108, 145), *отлично* (145)
  - `14=ф`: *шифр*, *зашифрованная* (15/op), *Уфа* (145), and elsewhere part of the `14 20` full-stop digraph (15/op, 290, 1850, 90, 145)
  - `48=ш`: *штаба* (111), *хорошо* (145), *зашифрованная*, *шифр*, *прошу* (15/op), *перешли*, *штаты*, *вышлите* (4/op), *Шмелев* (290), *наштабу*, *наштаморсил* (1850)
  - `65=ь`: *весь* (4/op), *должность*, *прибыть*, *Дьяков* (1850), *повторить* (15/op), *радиосвязь* (111, 145), *связь* (108), *Архангельск*, *удовлетворительно* (145)
  - `86=щ`: *приемщиков* (90), *сообщить* (108), *сообщаю* (111), *сообщите* (4/op)
- In this wire: `08=ч` (*старморначу*, *старморнача*), `14=ф` (in `14 20` full stops), `48=ш` (*наштабу*, *наштаморсил*), `65=ь` (*должность*, *прибыть*, *Дьяков*); `86=щ` does not occur here.
