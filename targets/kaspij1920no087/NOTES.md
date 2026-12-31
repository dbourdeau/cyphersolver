# kaspij1920no087: Chief of Combat Sector Sobolev and Commissar Vereshchagin, 3 December 1920: Kaspij Radiogram Nr 087 (Lwów Hughes Receipt 1534) ordering naval escort of steamer Vyatka carrying People's Commissar Huseynov to Lenkoran roadstead (CAW-WBH I.301.8.665/3 p. 26, catalogue 11285)

Status: decoded, not read (`10 / 31 = 32.3%` exact words under published `targets/kaspij1920/key.tsv` unchanged, `0.0%` unmarked differences).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 3, PDF p. 26`
- **Source URL:** https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=26
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `85` code groups (`84` distinct), `211` decoded cipher units.

### Edited Reading (`reading.md`)

> [Сообщаю] [...] [выити] [к] декабря с [рассветом] к [острову] [...] [встретив] [пароход] [Вятка] иду[щ]ии Ленкоран[ь] с [народным] [комиссаром] [Гусеиновым] [конвоировать] его [Ленкоранскии] реид после [чего] [вернуться] в [распоряжение] [начбоеуча] [Аморси] Соболев [комиссара] [Верещагин]

### English Translation (`translation.md`)

> I report [...] to put to sea by [3] December at dawn toward [...] island [...], and upon meeting the steamer 'Vyatka' heading to Lenkoran with People's Commissar Huseynov, to escort it to the Lenkoran roadstead, after which to return to the disposal of the Chief of the Combat Sector of the Naval Forces. Sobolev, Commissar Vereshchagin.

## Transcription doubts

- **Doubtful groups & wireless slips**: Faint purple carbon copy under WBH stamp; dotted gaps on L01 (????? ???08), L04 (3??66), and a dropped digit in конвоировать on L08 cause three 1-digit parity shifts recorded in key.json runs_skips ([17, 97, 235]) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 21 bracketed words affected by unvalued Kaspij pairs (`05`, `08`, `14`, `48`, `65`, `86` left open in published `targets/kaspij1920/key.tsv`) and wireless reception slips - blocker: no-key-material; published table applied unchanged on I.301.8.665/3 p. 26.

## Escalation

- [x] siblings: Checked `targets/kaspij1920/` and companion Batch 64/65 Caspian Flotilla wires in `I.301.8.665/2-3` for shared call signs and duplicate receptions.
- [x] clear-pages: Checked I.301.8.665/3 p. 26 and adjacent folios in `I.301.8.665/2-3`; no contemporary Polish interlinear reading appears on these sheets.
- [x] known-keys: Applied the published `targets/kaspij1920/key.tsv` table unchanged (leaving `05`, `08`, `14`, `48`, `65`, `86` open and bracketing their letters in `reading.md`).
- [n/a] print: No printed edition of this Caspian Flotilla radiogram is known; printed Soviet naval collections were not searched offline.
- [x] key-rebuild: Kept the published `kaspij1920` key unchanged; additional values are withheld pending a separate evidence-backed proposal to `targets/kaspij1920/`.
- [x] retry: Re-verified all cipher groups against the published table with `0.0%` unmarked differences on `docs/_replay.py --check`.
- [ ] physical: Companion Polish Cipher Bureau translation files (`I.301.8.655/1-3`, `I.301.8.632`) and physical archive inspection remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Sobolew and Commissar Aweczin, CAW-WBH, I.301.8.665/3, p. 99, 3 December 1920](https://www.ww1ciphers.com/m/2984) (his count: 80 of 91 (deciphered)). 78% of his words stand without brackets; our key on our transcription gives 47% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
