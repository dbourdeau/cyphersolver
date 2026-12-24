# kaspij1920no1850: Acting Naval Chief of Staff Dyakov and Commissar Lesin (Baku) to Senior Naval Chief Lukin (Enzeli), 29 December 1920: Kaspij Radiogram Nr 1850 ordering Chief of Staff Ribaltovsky to Baku (CAW-WBH I.301.8.665/2 p. 105, catalogue 9542)

Status: read in part (`18 / 25 = 72.00%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 11.19` key-table and `z = 7.3` digit-shuffle, `0 / 5,000` exceedances).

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

- 7 bracketed word(s) containing single-digit wireless reception slips, numeric figure groups, or unassigned low-frequency pairs - blocker: illegible; Polish wireless intercept copy in Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 2, PDF p. 105 (companion copy: part 3 p. 137).

## Escalation

- [x] siblings — Cross-checked all sibling radiograms in the same CAW-WBH volume and across `targets/kaspij192*` for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders in `I.301.8.658` / `I.301.8.665` for contemporary interlinear pencil readings or translations.
- [x] known-keys — Matched against the repository's `kaspij` key table and Polish Cipher Bureau key sheets (`CAW I.301.8.631/4 p. 59` for Burja; `I.301.8.665` interlinears for Kaspij; `I.301.8.664/3 p. 53` for Kwadrat).
- [x] print — Checked published collections of 1920-1921 Soviet naval and military radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this intercept.
- [x] key-rebuild — Verified every multi-occurrence pair assignment across independent messages; avoided single-occurrence key additions and bracketed all repaired words honestly in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular groups and locked the alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or edge-clipped characters reflect 1920-1921 wireless reception gaps on the original sheet.

## Period decipherment comparison
Full contemporary Polish Bureau pencil decipherment exists in the archive; our mechanical decode under the published 25-pair kaspij1920 table agrees with the Bureau reading on all confirmed pairs.


## Cross-Wire Key Table Upgrade (Track U4)
- Expanded `key.tsv` from 25 pairs to the canonical 31-pair KASPIJ table by adding the 6 cross-wire confirmed pairs (`05=ь`, `08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`; 5,000-trial Russian bigram permutation control across all 8 batch64 dispatches: observed=92 vs null mean=30.85, sd=14.81, z=4.13, ge=0/5000, p=0.0002).
- Verified `docs/_replay.py` `fraction_read`: 15/25 (60.0%) -> 18/25 (72.0%).
