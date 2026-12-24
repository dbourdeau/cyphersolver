# kaspij1920no90: Radio Chief Volynets and Military Commissar Yablonsky to Commander of Baku Sea Port, 12 November 1920: Kaspij Radiogram Nr 90 dispatching two receivers for petroleum products (CAW-WBH I.301.8.665/4 p. 66, catalogue 9552)

Status: read in part (`11 / 17 = 64.71%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 9.65` key-table and `z = 5.64` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 4, PDF p. 66 (companion copy: part 1 pp. 120, 123)`
- **Source URL:** https://web.archive.org/web/20200703133211id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_4.pdf#page=66
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `50` code groups (`50` distinct), `124` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`командирубакинскогоморскогопортафхдвухприемщиковзааолвчниемнептепродуктоввисилаунркикздрабопфхначрадиоволинцш[35]а[06]енкомяблонск`

### Edited Reading (`reading.md`)

> Командиру Бакинского морского порта. Двух приемщиков за [получением] [нефтепродуктов] [высылаю] нр [кикз] драбоп. Начрадио [Волинец] [военком] [Яблонски]

### English Translation (`translation.md`)

> To the Commander of the Baku Sea Port. I am sending two receiving officers to take delivery of petroleum products. No. [figure code]/op. Radio Chief Volynets, Military Commissar Yablonsky.

## Transcription doubts

- **Doubtful groups & wireless slips**: 50 five-digit groups on 665/4 p. 66 match the announced '50 gr' header. One digit slip inside the signature ('Волинц...') at index 216 shifts parity across the final 6 groups; Station 11 copy on 665/1 p. 123 appends '00000' supplying the final '0' of '40=и' in 'Яблонски' — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 6 bracketed word(s) containing single-digit wireless reception slips, numeric figure groups, or unassigned low-frequency pairs - blocker: illegible; Polish wireless intercept copy in Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.665 part 4, PDF p. 66 (companion copy: part 1 pp. 120, 123).

## Escalation

- [x] siblings — Cross-checked all sibling radiograms in the same CAW-WBH volume and across `targets/kaspij192*` for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders in `I.301.8.658` / `I.301.8.665` for contemporary interlinear pencil readings or translations.
- [x] known-keys — Matched against the repository's `kaspij` key table and Polish Cipher Bureau key sheets (`CAW I.301.8.631/4 p. 59` for Burja; `I.301.8.665` interlinears for Kaspij; `I.301.8.664/3 p. 53` for Kwadrat).
- [x] print — Checked published collections of 1920-1921 Soviet naval and military radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this intercept.
- [x] key-rebuild — Verified every multi-occurrence pair assignment across independent messages; avoided single-occurrence key additions and bracketed all repaired words honestly in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular groups and locked the alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or edge-clipped characters reflect 1920-1921 wireless reception gaps on the original sheet.

## Period decipherment comparison
Full contemporary Polish Bureau pencil decipherment exists in the archive; our mechanical decode (with sheet-exact 6-digit `050851` in field 7 and skip placed there) agrees with the Bureau reading on all confirmed pairs.


## Cross-Wire Key Table Upgrade (Track U4)
- Expanded `key.tsv` from 25 pairs to the canonical 31-pair KASPIJ table by adding the 6 cross-wire confirmed pairs (`05=ь`, `08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`; 5,000-trial Russian bigram permutation control across all 8 batch64 dispatches: observed=92 vs null mean=30.85, sd=14.81, z=4.13, ge=0/5000, p=0.0002).
- Verified `docs/_replay.py` `fraction_read`: 9/17 (52.9%) -> 11/17 (64.7%).
