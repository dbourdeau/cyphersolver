# kaspij1920no126: Caspian Fleet Commissar Usupov (Yusupov), 18 December 1920: Kaspij Radiogram Nr 126 (Lwów Hughes Receipt 1620) reporting removal of Military Commissar of Baryatinsky by fleet order (CAW-WBH I.301.8.665/3 p. 41, catalogue 11286)

Status: in progress (so far read in part: `8 / 13 = 61.5%` exact words under published `targets/kaspij1920/key.tsv` unchanged, `0.0%` unmarked differences).

**Why it is in progress (25 Dec 2026).** Some of the gaps rest on pairs that have a value since PR #3867: `08` = ч, `14` = ф, `48` = ш, `65` = ь, `86` = щ (`targets/kaspij1920no1850/key.tsv`). They have not been applied here. At 8 of 13 words, with work that can still be done, the telegram gets no page of its own; the KASPIJ telegrams in this key are to get one page together.

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 3, PDF p. 41`
- **Source URL:** https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=41
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `32` code groups (`32` distinct), `79` decoded cipher units.

### Edited Reading (`reading.md`)

> На нр кцкх. [Тов] [Вануши] [отстранен] от [должности] [военкома] Барятинскии приказом [ф]лоту. Усупов

### English Translation (`translation.md`)

> In reply to no. ktskh [1334]. Comrade [Vanushi...] has been removed from the post of Military Commissar of the 'Baryatinsky' by order to the fleet. Usupov [Yusupov].

## Transcription doubts

- **Doubtful groups & wireless slips**: An extra digit 5 at index 42 (in 40585 right after вануши) shifts parity by 1 digit, and a single trailing zero pad stands at index 159 (runs_skips [[42, 159]]). Literal 1-digit slips дзлжности and роенкома are bracketed — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 5 bracketed words affected by unvalued Kaspij pairs (`05`, `08`, `14`, `48`, `65`, `86` left open in published `targets/kaspij1920/key.tsv`) and wireless reception slips - blocker: no-key-material; published table applied unchanged on I.301.8.665/3 p. 41.

## Escalation

- [x] siblings: Checked `targets/kaspij1920/` and companion Batch 64/65 Caspian Flotilla wires in `I.301.8.665/2-3` for shared call signs and duplicate receptions.
- [x] clear-pages: Checked I.301.8.665/3 p. 41 and adjacent folios in `I.301.8.665/2-3`; no contemporary Polish interlinear reading appears on these sheets.
- [x] known-keys: Applied the published `targets/kaspij1920/key.tsv` table unchanged (leaving `05`, `08`, `14`, `48`, `65`, `86` open and bracketing their letters in `reading.md`).
- [n/a] print: No printed edition of this Caspian Flotilla radiogram is known; printed Soviet naval collections were not searched offline.
- [x] key-rebuild: Kept the published `kaspij1920` key unchanged; additional values are withheld pending a separate evidence-backed proposal to `targets/kaspij1920/`.
- [x] retry: Re-verified all cipher groups against the published table with `0.0%` unmarked differences on `docs/_replay.py --check`.
- [ ] physical: Companion Polish Cipher Bureau translation files (`I.301.8.655/1-3`, `I.301.8.632`) and physical archive inspection remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/3, p. 41, 18 December 1920](https://www.ww1ciphers.com/m/15223). 50% of the words of his text stand without brackets. Our own key on our own transcription gives 50% letter for letter. State kept: no higher state by our count.
