# kaspij1920no1066: Chief of Information-Cipher Section Balandin and Commissar Usupov, 10 December 1920: Kaspij Radiogram Nr 1066 (ref. 152/op, Third Army Relay 954) restricting Zhemchug cipher to top-secret ship traffic and assigning Kaspij to routine traffic (CAW-WBH I.301.8.665/3 p. 28, catalogue 11287)

Status: in progress. Read in part since 2 January 2027: 14 of the 19 words of George Lasry's text stand on our own key ([ww1ciphers_cat11287.md](ww1ciphers_cat11287.md)). Before: decoded, not read (`10 / 22 = 45.5%` exact words under published `targets/kaspij1920/key.tsv` unchanged, `0.0%` unmarked differences).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 3, PDF p. 28`
- **Source URL:** https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=28
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `60` code groups (`58` distinct), `149` decoded cipher units.

### Edited Reading (`reading.md`)

> Дополнение к нр [кш67щкь] дроб[ь] оп. [Ш]и[ф]ром жем[ч]уг [ш]и[ф]роват[ь] [только] вес[ь]ма [секретные] радио [о] судах [ш]и[ф]роват[ь] каспием. На[ч]ал[ь]ник [инфшифротдела] Баландин [комиссар] Усупов.

### English Translation (`translation.md`)

> Supplement to no. [152] slash op. Encipher with the 'Zhemchug' cipher only very secret radiograms concerning ships; encipher [other radiograms] with 'Kaspij'. Chief of the Information-Cipher Section Balandin, Commissar Usupov [Yusupov].

## Transcription doubts

- **Doubtful groups & wireless slips**: One inserted digit 9 at index 88 (47199 for 4719) shifts parity by 1 digit; L04 begins with 4-digit group 2378 followed by clerk dittography 37459 37459 inside только — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 12 bracketed words affected by unvalued Kaspij pairs (`05`, `08`, `14`, `48`, `65`, `86` left open in published `targets/kaspij1920/key.tsv`) and wireless reception slips - blocker: no-key-material; published table applied unchanged on I.301.8.665/3 p. 28.

## Escalation

- [x] siblings: Checked `targets/kaspij1920/` and companion Batch 64/65 Caspian Flotilla wires in `I.301.8.665/2-3` for shared call signs and duplicate receptions.
- [x] clear-pages: Checked I.301.8.665/3 p. 28 and adjacent folios in `I.301.8.665/2-3`; no contemporary Polish interlinear reading appears on these sheets.
- [x] known-keys: Applied the published `targets/kaspij1920/key.tsv` table unchanged (leaving `05`, `08`, `14`, `48`, `65`, `86` open and bracketing their letters in `reading.md`).
- [n/a] print: No printed edition of this Caspian Flotilla radiogram is known; printed Soviet naval collections were not searched offline.
- [x] key-rebuild: Kept the published `kaspij1920` key unchanged; additional values are withheld pending a separate evidence-backed proposal to `targets/kaspij1920/`.
- [x] retry: Re-verified all cipher groups against the published table with `0.0%` unmarked differences on `docs/_replay.py --check`.
- [ ] physical: Companion Polish Cipher Bureau translation files (`I.301.8.655/1-3`, `I.301.8.632`) and physical archive inspection remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/3, p. 28, 10 December 1920](https://www.ww1ciphers.com/m/15220). State raised from "decoded, not read" to "read in part": our own key gives 14 of the 19 words letter for letter ([ww1ciphers_cat11287.md](ww1ciphers_cat11287.md)).
