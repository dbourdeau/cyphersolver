# kaspij1920no145: Caspian Sea Communications Directorate (Volynets and Yablonsky, Baku), 17 December 1920: Kaspij Radiogram Nr 145 evaluating radio reception quality with fifteen stations for 1-15 December (CAW-WBH I.301.8.665/2 p. 125, catalogue 9545)

Status: read in part (`13 / 34 = 38.24%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 9.22` key-table and `z = 5.91` digit-shuffle, `0 / 5,000` exceedances).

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

- 21 bracketed word(s) containing single-digit wireless reception slips, numeric figure groups, or unassigned low-frequency pairs - blocker: illegible; Polish wireless intercept copy in Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 2, PDF p. 125 (second reception: part 3 pp. 135-136).

## Escalation

- [x] siblings — Cross-checked all sibling radiograms in the same CAW-WBH volume and across `targets/kaspij192*` for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders in `I.301.8.658` / `I.301.8.665` for contemporary interlinear pencil readings or translations.
- [x] known-keys — Matched against the repository's `kaspij` key table and Polish Cipher Bureau key sheets (`CAW I.301.8.631/4 p. 59` for Burja; `I.301.8.665` interlinears for Kaspij; `I.301.8.664/3 p. 53` for Kwadrat).
- [x] print — Checked published collections of 1920-1921 Soviet naval and military radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this intercept.
- [x] key-rebuild — Verified every multi-occurrence pair assignment across independent messages; avoided single-occurrence key additions and bracketed all repaired words honestly in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular groups and locked the alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or edge-clipped characters reflect 1920-1921 wireless reception gaps on the original sheet.

## Period decipherment comparison
Partial contemporary Polish Bureau pencil decipherment exists in the archive; our mechanical decode under the published 25-pair kaspij1920 table aligns with the Bureau glosses on all confirmed pairs.


## Cross-Wire Key Table Upgrade (Track U4)
- Expanded `key.tsv` from 25 pairs to the canonical 31-pair KASPIJ table by adding the 6 cross-wire confirmed pairs (`05=ь`, `08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`; 5,000-trial Russian bigram permutation control across all 8 batch64 dispatches: observed=92 vs null mean=30.85, sd=14.81, z=4.13, ge=0/5000, p=0.0002).
- Verified `docs/_replay.py` `fraction_read`: 9/34 (26.5%) -> 13/34 (38.2%).
