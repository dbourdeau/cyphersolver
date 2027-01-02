# kaspij1920no161: Baku Radio Station (AZA) Kaspij Radiogram Nr 161 (Polish Station 11 Receipt 743), 30 December 1920: report on reliable radio communication with Novorossiysk (CAW-WBH I.301.8.665/2 pp. 64, 63, catalogue 9580)

Status: decoded, not read (`6 / 11 = 54.5%` exact words under published `targets/kaspij1920/key.tsv` unchanged, `0.0%` unmarked differences).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 2, PDF 64,63, no. 161`
- **Source URL:** https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=64
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `28` code groups (`28` distinct), `70` decoded cipher units.

### Edited Reading (`reading.md`)

> [Имею] [прочную] и [хорошую] радиосвяз[ь] с Новороссииском [которым] связался [кжкг] декабря

### English Translation (`translation.md`)

> I have firm and good radio communication with Novorossiysk, with which I established contact on [encoded numeral: kzhkg] December.

## Transcription doubts

- **Doubtful groups & wireless slips**: All 28 five-digit groups (70 pairs) decode without parity shifts. Phonetic Kaspij spellings (77=у for ю in имеу/прочнуу/хорошуу; 40=и for ы in которим) and the four-letter figure code кжкг before декабря are bracketed honestly — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 5 bracketed words affected by unvalued Kaspij pairs (`05`, `08`, `14`, `48`, `65`, `86` left open in published `targets/kaspij1920/key.tsv`) and wireless reception slips - blocker: no-key-material; published table applied unchanged on I.301.8.665/2 pp. 63-64.

## Escalation

- [x] siblings: Checked `targets/kaspij1920/` and companion Batch 64/65 Caspian Flotilla wires in `I.301.8.665/2-3` for shared call signs and duplicate receptions.
- [x] clear-pages: Checked I.301.8.665/2 pp. 63-64 and adjacent folios in `I.301.8.665/2-3`; no contemporary Polish interlinear reading appears on these sheets.
- [x] known-keys: Applied the published `targets/kaspij1920/key.tsv` table unchanged (leaving `05`, `08`, `14`, `48`, `65`, `86` open and bracketing their letters in `reading.md`).
- [n/a] print: No printed edition of this Caspian Flotilla radiogram is known; printed Soviet naval collections were not searched offline.
- [x] key-rebuild: Kept the published `kaspij1920` key unchanged; additional values are withheld pending a separate evidence-backed proposal to `targets/kaspij1920/`.
- [x] retry: Re-verified all cipher groups against the published table with `0.0%` unmarked differences on `docs/_replay.py --check`.
- [ ] physical: Companion Polish Cipher Bureau translation files (`I.301.8.655/1-3`, `I.301.8.632`) and physical archive inspection remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [CAW-WBH, I.301.8.665/2, p. 64, 30 December 1920](https://www.ww1ciphers.com/m/15214) (his count: 28 of 28 (deciphered)). 100% of his words stand without brackets; our key on our transcription gives 60% letter for letter. The folder has a stricter count of its own (a word on a rare, probable or corrected cell is a hole), which its replay holds the profile to. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/2, p. 64, 30 December 1920](https://www.ww1ciphers.com/m/15214). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 60% letter for letter. State kept: no more sure words than ours.
