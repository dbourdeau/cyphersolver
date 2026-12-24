# kaspij1921no15op: Bakanov to Baku, 19 January 1921: Kaspij Radiotelegram Nr 15/op (Hughes Register 1779) reporting a garbled Zhemchug message and lack of the Burja cipher (CAW-WBH I.301.8.665/2 p. 97, catalogue 9549)

Status: read in part (`9 / 11 = 81.82%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 9.02` key-table and `z = 5.08` digit-shuffle, `0 / 5,000` exceedances).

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

- 2 bracketed word(s) containing single-digit wireless reception slips, numeric figure groups, or unassigned low-frequency pairs - blocker: illegible; Polish wireless intercept copy in Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 2, PDF p. 97 (companion copy: part 3 p. 100).

## Escalation

- [x] siblings — Cross-checked all sibling radiograms in the same CAW-WBH volume and across `targets/kaspij192*` for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders in `I.301.8.658` / `I.301.8.665` for contemporary interlinear pencil readings or translations.
- [x] known-keys — Matched against the repository's `kaspij` key table and Polish Cipher Bureau key sheets (`CAW I.301.8.631/4 p. 59` for Burja; `I.301.8.665` interlinears for Kaspij; `I.301.8.664/3 p. 53` for Kwadrat).
- [x] print — Checked published collections of 1920-1921 Soviet naval and military radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this intercept.
- [x] key-rebuild — Verified every multi-occurrence pair assignment across independent messages; avoided single-occurrence key additions and bracketed all repaired words honestly in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular groups and locked the alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or edge-clipped characters reflect 1920-1921 wireless reception gaps on the original sheet.

## Period decipherment comparison
Full contemporary Polish Bureau pencil decipherment exists in the archive; under the published 25-pair kaspij1920 table, pairs 05/08/14/48/65/86 remain open and are bracketed.


## Cross-Wire Key Table Upgrade (Track U4)
- Expanded `key.tsv` from 25 pairs to the canonical 31-pair KASPIJ table by adding the 6 cross-wire confirmed pairs (`05=ь`, `08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`; 5,000-trial Russian bigram permutation control across all 8 batch64 dispatches: observed=92 vs null mean=30.85, sd=14.81, z=4.13, ge=0/5000, p=0.0002).
- Verified `docs/_replay.py` `fraction_read`: 4/11 (36.4%) -> 9/11 (81.8%).
