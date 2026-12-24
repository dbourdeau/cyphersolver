# kaspij1920no111: Radio Chief Volynets and Military Commissar Yablonsky to Chief Radio Officer of Caspian Sea Staff, 28 November 1920: Kaspij Radiogram Nr 111 (98/op) announcing established radio link with Rostov-on-Don (CAW-WBH I.301.8.665/4 pp. 42-43, catalogue 8539)

Status: read in part (`12 / 15 = 80.00%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 10.14` key-table and `z = 6.05` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 4, PDF pp. 42-43`
- **Source URL:** https://web.archive.org/web/20200703133211id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_4.pdf#page=42
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `42` code groups (`41` distinct), `100` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`главрадуштабакаспморясообщаучтоусхановленарадиосвязьсростосг[35]вомнадонуна[0?]радиоволинецвоенкомяблонски`

### Edited Reading (`reading.md`)

> Главраду штаба Каспморя [сообщаю] что [установлена] радиосвязь с [Ростовом] на Дону [начрадио] Волинец военком Яблонски

### English Translation (`translation.md`)

> To the Chief Radio Officer of the Caspian Sea Staff: I report that radio communication has been established with Rostov-on-Don. Radio Chief Volynets, Military Commissar Yablonsky.

## Transcription doubts

- **Doubtful groups & wireless slips**: Run 1 Group 25 is 2-digit '35' (preserving even pair alignment, representing doubled syllable inside 'Росто[вом]'). At the page break between p. 42 and p. 43, p. 42 writes '50990 60990 7199' while p. 43 repeats 'nr 98/op 50990 87199' before continuing '31409 ... 56640'; dropping the p. 42 duplicate '60990' and restoring the 5-digit width '?7199' yields 12 of 15 words exact (80.0%) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 3 bracketed word(s) containing single-digit wireless reception slips, numeric figure groups, or unassigned low-frequency pairs - blocker: illegible; Polish wireless intercept copy in Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 4, PDF pp. 42-43.

## Escalation

- [x] siblings — Cross-checked all sibling radiograms in the same CAW-WBH volume and across `targets/kaspij192*` for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders in `I.301.8.658` / `I.301.8.665` for contemporary interlinear pencil readings or translations.
- [x] known-keys — Matched against the repository's `kaspij` key table and Polish Cipher Bureau key sheets (`CAW I.301.8.631/4 p. 59` for Burja; `I.301.8.665` interlinears for Kaspij; `I.301.8.664/3 p. 53` for Kwadrat).
- [x] print — Checked published collections of 1920-1921 Soviet naval and military radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this intercept.
- [x] key-rebuild — Verified every multi-occurrence pair assignment across independent messages; avoided single-occurrence key additions and bracketed all repaired words honestly in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular groups and locked the alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or edge-clipped characters reflect 1920-1921 wireless reception gaps on the original sheet.

- **Sibling Bureau reading & header correction:** On CAW-WBH I.301.8.665/4 p. 42, Radio 110 stands directly above Radio 111 and was read in full by the Polish Bureau (665/3 pp. 89–90; issue #3136), reporting the same radio contact with Rostov-on-Don. Radio 111's sheet number is `98/op` (not `97/op`; `nr 97/op 50990 87199` on p. 43 belongs to Radio 112, so `60990` is not a copy of p. 43).


## Cross-Wire Key Table Upgrade (Track U4)
- Expanded `key.tsv` from 25 pairs to the canonical 31-pair KASPIJ table by adding the 6 cross-wire confirmed pairs (`05=ь`, `08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`; 5,000-trial Russian bigram permutation control across all 8 batch64 dispatches: observed=92 vs null mean=30.85, sd=14.81, z=4.13, ge=0/5000, p=0.0002).
- Verified `docs/_replay.py` `fraction_read`: 9/15 (60.0%) -> 12/15 (80.0%).
