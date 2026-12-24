# kaspij1920no108: Radio Chief Volynets and Military Commissar Yablonsky to Communications Commissar of the Caspian Sea, 26 November 1920: Kaspij Radiogram Nr 108 (96/op) requesting Rostov-on-Don call sign (CAW-WBH I.301.8.665/1 p. 139, catalogue 8534)

Status: read in part (`10 / 17 = 58.82%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 10.48` key-table and `z = 5.96` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 1, PDF p. 139 (companion copies: part 3 p. 92, part 4 p. 69)`
- **Source URL:** https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=139
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `45` code groups (`45` distinct), `111` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`коми[75]сарусвязикаспморяпро[18]усрочносообщиа[67]позивноиростованадануастаахьньусвязьимем[60]ачра[35]иоволинецвоенкомяблонски`

### Edited Reading (`reading.md`)

> [Комиссару] связи Каспморя [прошу] срочно [сообщить] позивнои Ростова на [Дону] [Астрахань] [связь] [имеем] [начрадио] Волинец военком Яблонски

### English Translation (`translation.md`)

> To the Commissar of Communications of the Caspian Sea: please urgently report the call sign of Rostov-on-Don; we have communication with Astrakhan. Radio Chief Volynets, Military Commissar Yablonsky.

## Transcription doubts

- **Doubtful groups & wireless slips**: Clear reference '96/op' separates the 33-group message body (ending with '15000' zero-padded) from the 12-group encrypted signature block (45 cipher groups total). Companion copy on 665/3 p. 92 confirms 08=ч, 48=ш, 65=ь, 86=щ — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 7 bracketed word(s) containing single-digit wireless reception slips, numeric figure groups, or unassigned low-frequency pairs - blocker: illegible; Polish wireless intercept copy in Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 1, PDF p. 139 (companion copies: part 3 p. 92, part 4 p. 69).

## Escalation

- [x] siblings — Cross-checked all sibling radiograms in the same CAW-WBH volume and across `targets/kaspij192*` for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders in `I.301.8.658` / `I.301.8.665` for contemporary interlinear pencil readings or translations.
- [x] known-keys — Matched against the repository's `kaspij` key table and Polish Cipher Bureau key sheets (`CAW I.301.8.631/4 p. 59` for Burja; `I.301.8.665` interlinears for Kaspij; `I.301.8.664/3 p. 53` for Kwadrat).
- [x] print — Checked published collections of 1920-1921 Soviet naval and military radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this intercept.
- [x] key-rebuild — Verified every multi-occurrence pair assignment across independent messages; avoided single-occurrence key additions and bracketed all repaired words honestly in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular groups and locked the alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or edge-clipped characters reflect 1920-1921 wireless reception gaps on the original sheet.

## Period decipherment comparison
Full contemporary Polish Bureau pencil decipherment exists in the archive; our mechanical decode under the published 25-pair kaspij1920 table matches the Bureau reading on every confirmed pair while leaving the 6 unconfirmed pairs bracketed.


## Cross-Wire Key Table Upgrade (Track U4)
- Expanded `key.tsv` from 25 pairs to the canonical 31-pair KASPIJ table by adding the 6 cross-wire confirmed pairs (`05=ь`, `08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`; 5,000-trial Russian bigram permutation control across all 8 batch64 dispatches: observed=92 vs null mean=30.85, sd=14.81, z=4.13, ge=0/5000, p=0.0002).
- Verified `docs/_replay.py` `fraction_read`: 8/17 (47.1%) -> 10/17 (58.8%).
