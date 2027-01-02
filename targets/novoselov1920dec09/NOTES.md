# novoselov1920dec09: Novoselov Personal Cipher Radiogram (Polish Station 6 Intercept 1539, Third Army Relay 842), 9 December 1920: 9-column coordinate-grid Russian message regarding monastery visits (CAW-WBH I.301.8.665/4 p. 61, catalogue 11280)

Status: read in part (`10 / 16 = 62.50%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 8.66` key-table and `z = 6.76` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 4, PDF p. 61`
- **Source URL:** https://web.archive.org/web/20200703133211id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_4.pdf#page=61
- **Cipher family:** 9-column Russian coordinate-grid monoalphabetic substitution cipher (11-19 = а-и, 21-29 = к-т, 31-39 = у-щ,ы,ю, 00 = ь; grouped into 42 four-digit groups)
- **Measured length:** `42` code groups (`40` distinct), `84` decoded cipher units.

### Edited Reading (`reading.md`)

> [Пожалуиста] не верте [{я}] [теперь] [стал] [спокоен] и богомолен часто посещаю монастырь и молюсь Богу [Новоселов]

### English Translation (`translation.md`)

> [Please] do not believe [it]: I have now become calm and devout, I often visit the monastery and pray to God. [Novoselov].

## Transcription doubts

- **Doubtful groups & wireless slips**: Tape begins after '??' (missing [по] of пожалуйста). Single-occurrence grid extensions 41=я and 42=й are marked inferred in key.tsv and excluded from exact word counts; five +/-1 tens/units wireless slips (32/22, 10/00, 21/11, 27/28 & 26/25, 15/25) reflect 'slychac srednio' noted by the operator — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 6 bracketed word(s) containing single-digit wireless reception slips, phonetic spellings, single-context inferences, or damaged tape groups - blocker: illegible; Wireless intercept copy in Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 4, PDF p. 61.

## Escalation

- [x] siblings: Checked adjacent folios in `CAW-WBH I.301.8.665/4` for other 4-digit coordinate-grid messages from Polish Station 6 or signed Novoselov; none found on the inspected folios.
- [x] clear-pages: Checked `I.301.8.665/4` p. 61 and neighboring pages for a contemporary Polish interlinear reading or translation; none accompanies this sheet.
- [x] known-keys: Tested whether the 42 four-digit groups match a standard 2-digit Russian coordinate grid; recovered the 9-column table (`11-19` = а–и, `21-29` = к–т, `31-39` = у–щ,ы,ю, `00` = ь).
- [n/a] print: No printed edition of this personal radiogram is known; offline search did not exhaust Polish/Russian archival print series (see `PRIOR_ART.md`).
- [x] key-rebuild: Verified every multi-occurrence pair across independent Russian words; kept single-occurrence extensions `41=я` and `42=й` marked `inferred` in `key.tsv` and bracketed in `reading.md`.
- [x] retry: Re-inspected the 2.0x scan of `I.301.8.665/4` p. 61 for the five ±1 wireless reception slips (`slychac srednio` noted by the operator) and verified `0.0%` unmarked differences on `docs/_replay.py --check`.
- [ ] physical: Companion Polish Cipher Bureau translation/gloss files (`I.301.8.655/1-3`, `I.301.8.632`) and physical archive inspection remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/4, p. 61, 9 December 1920](https://www.ww1ciphers.com/m/15230). 62% of the words of his text stand without brackets. Our own key on our own transcription gives 62% letter for letter. State kept: no higher state by our count.
