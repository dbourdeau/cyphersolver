# kaspij1920no145: Caspian Sea Communications Directorate (Volynets and Yablonsky, Baku), 17 December 1920: Kaspij Radiogram Nr 145 evaluating radio reception quality with fifteen stations for 1-15 December (CAW-WBH I.301.8.665/2 p. 125, catalogue 9545)

Status: decoded, not read (`13 / 34 = 38.24%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 9.22` key-table and `z = 5.91` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 2, PDF p. 125 (second reception: part 3 pp. 135-136)`
- **Source URL:** https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=125
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `107` code groups (`105` distinct), `267` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`упдсвяжькаспморра[32]иосвязьспервогопопетнадцатогоед[54]к[98][12]ря[24]хволо[?3]дг[54]хвятк[89]фх[25][13][8?]к[76][94]ивладии[7?]отличнофмархангельскфхчеу[12]инс[60][24]хуфафхворталекс[49]ндравскфхбакла[2?][?2]лмростор[9?][?3]нрки[58]сще[2?][?8]енскпетроградхорошофхорембур[12]севастопзл[55]николаевудоф[87]етворит[52]ль[52][?3]фхн[44]чродиоволинецлоенкомябл[13]нскн`

### Edited Reading (`reading.md`)

> [Упрсвязи] Каспмор [радиосвязь] с первого по петнадцатого [декабря] [Вологда] [Вятка]. [Москва] и [Владимир] отлично [Архангельск]. [Челябинск] [Уфа]. [Форт] [Александровск]. [Баку] [Астрахань] [Ростов] [Таганрог] [Смоленск] Петроград хорошо. [Оренбург] [Севастополь] Николаев [удовлетворительно]. [Начрадио] Волинец [военком] [Яблонски]

### English Translation (`translation.md`)

> Communications Directorate of the Caspian Sea: radio communication from the 1st through the 15th of December: Vologda, Vyatka, Moscow, and Vladimir — excellent; Arkhangelsk, Chelyabinsk, Ufa, Fort Alexandrovsk, Baku, Astrakhan, Rostov, [Taganrog], Smolensk, Petrograd — good; Orenburg, Sevastopol, Nikolaev — satisfactory. Radio Chief Volynets, Military Commissar Yablonsky.

## Transcription doubts

- **Doubtful groups & wireless slips**: All 107 groups match the header count ('107 gr'). Several dotted digits in Station 24's copy ('93.33', '8.667', '1407.', '992..', '729..', '592..', '6552.') damage city names in the middle list, while ratings ('отлично', 'хорошо', 'удо[вл]етворит[е]ль[но]') and major cities ('Архангельск', 'Уфа', 'Петроград', 'Николаев') decode cleanly — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 10 dotted/missing-digit pairs (`?3`, `8?`, `7?`, `2?`, `?2`, `9?`, `?3`, `2?`, `?8`, `?3`) and wireless reception slips across the city list - blocker: illegible; dotted characters on Station 24's Polish intercept sheet in CAW-WBH I.301.8.665/2 p. 125.
- 17 unassigned low-frequency pairs (`12`, `13`, `24`, `25`, `32`, `44`, `49`, `52`, `54`, `55`, `58`, `60`, `76`, `87`, `89`, `94`, `98`) across the 21 bracketed words - blocker: no-key-material; these pairs are not in the 30-pair table.

## Escalation

- [x] siblings — Checked sibling Kaspij radiograms in CAW-WBH I.301.8.665/2–3 (including nr 4/op, nr 15/op, nr 1850) and repository targets `targets/kaspij1920` and `targets/kaspij1921`.
- [x] clear-pages — Checked adjacent folios around CAW-WBH I.301.8.665/2 p. 125 and the second reception on I.301.8.665/3 pp. 135–136 (where contemporary Russian pencil covers only the opening seven groups; groups 8–107 were undeciphered).
- [x] known-keys — Applied the published 25-pair Kaspij table (`targets/kaspij1920/key.tsv`) plus 5 values added here (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) for 30 pairs total.
- [ ] print — Printed archival calendars and Soviet naval/military radiogram collections have not been searched for this intercept.
- [x] key-rebuild — Tested candidate values for unassigned pairs across the 8-wire batch; added only the 5 multi-occurrence pairs (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) and kept single-occurrence or ambiguous pairs open.
- [x] retry — Retried parity alignment and group boundaries on the 30-pair table in `key.json` and `replay.py`, confirming `0.0%` unmarked differences under `docs/_replay.py --check`.
- [ ] physical — Not inspected in person at CAW-WBH Warsaw; only the digitized PDF scan (CAW-WBH I.301.8.665/2 p. 125 (second reception: I.301.8.665/3 pp. 135-136)) was consulted.

## Period decipherment comparison

A partial contemporary Polish Cipher Bureau Russian pencil gloss appears above only the **first seven groups** of a second reception on **CAW-WBH I.301.8.665/3, PDF p. 135** (folio `414`, `frdov 3.- ej armyi 1290 17-12-18-40-`, header `aza iz aza: - kaspji z`). Groups 8–107 on pp. 135–136 carry no pencil decipherment.

### Verbatim Pencil Transcription of First Seven Groups (`I.301.8.665/3`, p. 135)

```text
Cipher groups 1-7:  77197  18574  47336  57699  85131  59374  91993
Pair breakdown:     77 19 71 (85) 74 47 33 65 (76) 99 85 13 15 93 74 (91) 99 [3...]
Pencil above tape:   у  п  р   с   в  я  з  о  —    а  с  —  —  о  в   —   а
```

*(Circled pairs `(85)`, `(76)`, and `(91)` are marked on the tape; `(76)`, `13`, `15`, and `(91)` are left blank above the line. Groups 8–107 are completely unglossed.)*

### Word-by-Word Comparison with `reading.md`

This target remains **`decoded, not read`** by key alone (**13 / 34 = 38.24%** exact cipher words). No word supplied or confirmed by the period text is counted as read by our key alone.

| Position | `reading.md` (key-alone status) | `decryption.txt` (`665/2 p. 125`) | Period pencil (`665/3 p. 135`, groups 1–7) | Comparison |
|---|---|---|---|---|
| Word 1 | `[Упрсвязи]` (bracketed) | `упдсвяжь` | `упрсвязо` (`упрсвяз` + `65=о`) | **Partially confirmed by period text** (p. 135 preserves `71=р` where `665/2 p. 125` slipped to `31=д`, while both copies carry `33` which the Bureau glossed as `з`; not counted as read by key alone) |
| Word 2 | `Каспмор` (exact) | `каспмор` | `[76]ас[13][15]ов[91]а` (corrupted reception on p. 135) | **Primary copy `665/2 p. 125` is far cleaner** — reception corruption after group 3 on `665/3 p. 135` turned `каспмор` into unreadable fragments, explaining why the Bureau stopped after group 7 |
| Words 3–34 | `[радиосвязь]` through `[Яблонски]` (12 exact + 20 bracketed) | *(see `decryption.txt`)* | *(no pencil decipherment on groups 8–107)* | **Not covered by period text** |

**Summary:** The partial 7-group pencil gloss on `I.301.8.665/3 p. 135` confirms only the opening word `[Упрсвязи]` (not counted as read by the key alone) and breaks down immediately in group 4 due to wireless corruption on that reception; it supplies zero words in the remaining 33 words (`Каспмор` through `[Яблонски]`). The key-alone count remains **13 / 34 (38.24%, `decoded, not read`)**.

## Key table (30 pairs: 25 published + 5 added here)
- `key.tsv` uses the **published 25-pair KASPIJ table (`targets/kaspij1920/key.tsv`) plus 5 values added here** (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`, marked `added here` in `key.tsv`), for 30 pairs total. `05=ь` is omitted because it does not occur in any of the 8 batch dispatches.
- Concrete words supporting the 5 added pairs across the 8 KASPIJ wires:
  - `08=ч`: *что* (111), *срочно* (15/op, 108), *Жемчугом* (15/op), *отчет* (4/op), *начсвязи* (290), *старморначу* / *старморнача* (1850), *начрадио* (90, 108, 145), *отлично* (145)
  - `14=ф`: *шифр*, *зашифрованная* (15/op), *Уфа* (145), and elsewhere part of the `14 20` full-stop digraph (15/op, 290, 1850, 90, 145)
  - `48=ш`: *штаба* (111), *хорошо* (145), *зашифрованная*, *шифр*, *прошу* (15/op), *перешли*, *штаты*, *вышлите* (4/op), *Шмелев* (290), *наштабу*, *наштаморсил* (1850)
  - `65=ь`: *весь* (4/op), *должность*, *прибыть*, *Дьяков* (1850), *повторить* (15/op), *радиосвязь* (111, 145), *связь* (108), *Архангельск*, *удовлетворительно* (145)
  - `86=щ`: *приемщиков* (90), *сообщить* (108), *сообщаю* (111), *сообщите* (4/op)
- In this wire: `08=ч` (*отлично*, *Челябинск*, *начрадио*), `14=ф` (*Уфа*, plus six `14 20` full stops), `48=ш` (*хорошо*), `65=ь` (*радиосвязь*, *Архангельск*, *удовлетворительно*), `86=щ` (corrupted *Смоленск* sequence).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [CAW-WBH, I.301.8.665/2, p. 125, 17 December 1920](https://www.ww1ciphers.com/m/15218) (his count: 107 of 107 (deciphered)). 42% of his words stand without brackets; our key on our transcription gives 39% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/2, p. 125, 17 December 1920](https://www.ww1ciphers.com/m/15218). 42% of the words of his text stand without brackets. Our own key on our own transcription gives 39% letter for letter. State kept: no higher state by our count.
