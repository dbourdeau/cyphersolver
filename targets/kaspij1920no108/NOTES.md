# kaspij1920no108: Radio Chief Volynets and Military Commissar Yablonsky to Communications Commissar of the Caspian Sea, 26 November 1920: Kaspij Radiogram Nr 108 (96/op) requesting Rostov-on-Don call sign (CAW-WBH I.301.8.665/1 p. 139, catalogue 8534)

Status: decoded, not read (`10 / 17 = 58.82%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 10.48` key-table and `z = 5.96` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 1, PDF p. 139 (companion copies: part 3 p. 92, part 4 p. 69)`
- **Source URL:** https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=139
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `45` code groups (`45` distinct), `111` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`коми[75]сарусвязикаспморяпро[18]усрочносообщиа[67]позивноиростованадануастаахьньусвязьимем[60]ачра[35]иоволинецвоенкомяблонски`

### Edited Reading (`reading.md`)

> [Комиссару] связи Каспморя [прошу] срочно [сообщить] позивнои Ростова на [Дону] [Астрахань] *(period-text variant on `665/3 p. 92`: `Астраханью`)* [связь] [имеем] [начрадио] Волинец военком Яблонски

### English Translation (`translation.md`)

> To the Commissar of Communications of the Caspian Sea: please urgently report the call sign of Rostov-on-Don; we have communication with Astrakhan. Radio Chief Volynets, Military Commissar Yablonsky.

## Transcription doubts

- **Doubtful groups & wireless slips**: Clear reference '96/op' separates the 33-group message body (ending with '15000' zero-padded) from the 12-group encrypted signature block (45 cipher groups total); companion intercept copies exist on CAW-WBH I.301.8.665/3 p. 92 and I.301.8.665/4 p. 69 — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 4 bracketed words (`[Комиссару]`, `[прошу]`, `[сообщить]`, `[начрадио]`) containing 5 unassigned pairs (`18`, `35`, `60`, `67`, `75`) - blocker: no-key-material; these pairs are not in the 30-pair table.
- 3 bracketed words (`[Дону]`, `[Астрахань]`, `[имеем]` / `[связь]` boundary) with single-digit wireless reception slips - blocker: illegible; Polish intercept copy in CAW-WBH I.301.8.665/1 p. 139.

## Escalation

- [x] siblings — Checked sibling Kaspij radiograms in CAW-WBH I.301.8.665/1, 3, 4 (including nr 90, nr 111, nr 290) and repository targets `targets/kaspij1920` and `targets/kaspij1921`.
- [x] clear-pages — Checked adjacent folios around CAW-WBH I.301.8.665/1 p. 139 and companion copies on I.301.8.665/3 pp. 91–92 (Polish translation and Russian interlinear pencil) and I.301.8.665/4 p. 69.
- [x] known-keys — Applied the published 25-pair Kaspij table (`targets/kaspij1920/key.tsv`) plus 5 values added here (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) for 30 pairs total.
- [ ] print — Printed archival calendars and Soviet naval/military radiogram collections have not been searched for this intercept.
- [x] key-rebuild — Tested candidate values for unassigned pairs across the 8-wire batch; added only the 5 multi-occurrence pairs (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) and kept single-occurrence or ambiguous pairs open.
- [x] retry — Retried parity alignment and group boundaries on the 30-pair table in `key.json` and `replay.py`, confirming `0.0%` unmarked differences under `docs/_replay.py --check`.
- [ ] physical — Not inspected in person at CAW-WBH Warsaw; only the digitized PDF scan (CAW-WBH I.301.8.665/1 p. 139 (companion copies: I.301.8.665/3 p. 92, I.301.8.665/4 p. 69)) was consulted.

## Period decipherment comparison

Contemporary Polish Cipher Bureau Russian interlinear pencil decipherment on **CAW-WBH I.301.8.665/3, PDF p. 92** (folio `371` / `324`, red `1358`, `Aralta, abaud N 108 46 gr. 26/11, 1800 Kaspij`, received `28/XI 1920`) and formal Polish translation on **PDF p. 91** (folio `370` / `323`, red `1358`, `Tłumaczenie szyfrogramu`, `Data przyjęcia: 28/XI 1920`).

### Verbatim Period Transcriptions

**Russian interlinear pencil (`I.301.8.665/3`, p. 92):**

```text
L1: комис(сару) опер
L2: упр связи каспмо
L3: ря прошу срочно
L4: сообщить позы
L5: вной ростов
L6: а на дону а [crossed duplicate group] ст
L7: раханью связь
L8: имеем [cleartext: № 96 op] начра
L9: дио [crossed: во] Волын
L10: ец военком ябл
L11: онский
```

**Polish translation (`I.301.8.665/3`, p. 91):**

```text
Do Komisarza Operac. Zarządu Służby Łączności morza Kaspijskiego.
Proszę natychmiast zakomunikować sygnał Rostów na Donie i Astrachaniem
Łączność mamy. posiadamy.
Szef Radio Wołyniec.
Kom. woj. [deleted initial] Jabłońskij
```

*(Note: `natychmiast` is inserted above `zakomunikować`; `posiadamy.` is added after `mamy.`)*

### Word-by-Word Comparison with `reading.md`

This target remains **`decoded, not read`** by key alone (**10 / 17 = 58.82%** exact cipher words). No word supplied or confirmed by the period text is counted as read by our key alone.

| # | `reading.md` (key-alone status) | `decryption.txt` (`665/1 p. 139`) | Period pencil (`665/3 p. 92`) | Comparison |
|---|---|---|---|---|
| 1 | `[Комиссару]` (bracketed) | `коми[75]сару` | `комис(сару)` | **Confirmed/supplied by period text** (not counted as read by key alone) |
| — | *(absent on `665/1 p. 139`)* | *(absent)* | `опер упр` | **Extra words on `665/3 p. 92`** (46-group copy adds *Оперативного управления* / *Operac. Zarządu*, omitted on the 45-group `665/1 p. 139` copy) |
| 2 | `связи` (exact) | `связи` | `связи` | Exact match |
| 3 | `Каспморя` (exact) | `каспморя` | `каспморя` | Exact match |
| 4 | `[прошу]` (bracketed) | `про[18]у` | `прошу` | **Confirmed/supplied by period text** (not counted as read by key alone) |
| 5 | `сро[ч]но` (exact) | `срочно` | `срочно` | Exact match |
| 6 | `[сообщить]` (bracketed) | `сообщиа[67]` | `сообщить` | **Confirmed/supplied by period text** (not counted as read by key alone) |
| 7 | `позивнои` (exact) | `позивнои` | `позывной` | Exact match (normalized Russian orthography on p. 92) |
| 8 | `Ростова` (exact) | `ростова` | `ростова` | Exact match |
| 9 | `на` (exact) | `на` | `на` | Exact match |
| 10 | `[Дону]` (bracketed) | `дану` | `дону` | **Confirmed/supplied by period text** (resolves `665/1 p. 139` slip `дану`; not counted as read by key alone) |
| 11 | `[Астрахань]` (bracketed) | `астаахьньу` | `астраханью` | **Corrected/supplied by period text** — instrumental case `Астраханью` ("with Astrakhan", matching the trailing `у` in `астаахьньу` and Polish *i Astrachaniem łączność mamy*; not counted as read by key alone) |
| 12 | `[связь]` (bracketed) | `связь` | `связь` | **Confirmed by period text** (exact letters; bracketed on `665/1 p. 139` only at boundary; not recounted) |
| 13 | `[имеем]` (bracketed) | `имем` | `имеем` | **Confirmed/supplied by period text** (followed by cleartext `№ 96 op`; not counted as read by key alone) |
| 14 | `[начрадио]` (bracketed) | `[60]ачра[35]ио` | `начрадио` | **Confirmed/supplied by period text** (not counted as read by key alone) |
| 15 | `Волинец` (exact) | `волинец` | `Волынец` | Exact match (`ы` vs `и`) |
| 16 | `военком` (exact) | `военком` | `военком` | Exact match |
| 17 | `Яблонски` (exact) | `яблонски` | `яблонский` | Exact match (p. 92 adds final `й`) |

**Summary:** The period decipherment (`665/3 p. 92`) and Polish translation (`p. 91`) match all 10 key-read words, confirm all 7 bracketed words (specifically clarifying instrumental `Астраханью` — "with Astrakhan we have communication"), and reveal two words (`опер упр`) present on the 46-group `p. 92` copy that are absent on the 45-group `665/1 p. 139` copy. Because none of the period-supplied words are counted as read by the key alone, the key-alone count remains **10 / 17 (58.82%, `decoded, not read`)**.

## Key table (30 pairs: 25 published + 5 added here)
- `key.tsv` uses the **published 25-pair KASPIJ table (`targets/kaspij1920/key.tsv`) plus 5 values added here** (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`, marked `added here` in `key.tsv`), for 30 pairs total. `05=ь` is omitted because it does not occur in any of the 8 batch dispatches.
- Concrete words supporting the 5 added pairs across the 8 KASPIJ wires:
  - `08=ч`: *что* (111), *срочно* (15/op, 108), *Жемчугом* (15/op), *отчет* (4/op), *начсвязи* (290), *старморначу* / *старморнача* (1850), *начрадио* (90, 108, 145), *отлично* (145)
  - `14=ф`: *шифр*, *зашифрованная* (15/op), *Уфа* (145), and elsewhere part of the `14 20` full-stop digraph (15/op, 290, 1850, 90, 145)
  - `48=ш`: *штаба* (111), *хорошо* (145), *зашифрованная*, *шифр*, *прошу* (15/op), *перешли*, *штаты*, *вышлите* (4/op), *Шмелев* (290), *наштабу*, *наштаморсил* (1850)
  - `65=ь`: *весь* (4/op), *должность*, *прибыть*, *Дьяков* (1850), *повторить* (15/op), *радиосвязь* (111, 145), *связь* (108), *Архангельск*, *удовлетворительно* (145)
  - `86=щ`: *приемщиков* (90), *сообщить* (108), *сообщаю* (111), *сообщите* (4/op)
- In this wire: `08=ч` (*срочно*, *начрадио*), `65=ь` (*связь*, *Астрахань*), `86=щ` (*сообщить*); `14=ф` and `48=ш` do not occur here.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Wołyniec and Jabłoński to the Caspian Sea communications commissar, 26 November 1920](https://www.ww1ciphers.com/m/2981). 42% of the words of his text stand without brackets. Our own key on our own transcription gives 37% letter for letter. State kept: no higher state by our count.
