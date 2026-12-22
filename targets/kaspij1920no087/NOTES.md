# kaspij1920no087: Chief of Combat Sector Sobolev and Commissar Vereshchagin, 3 December 1920: Kaspij Radiogram Nr 087 (Lwów Hughes Receipt 1534) ordering naval escort of steamer Vyatka carrying People's Commissar Huseynov to Lenkoran roadstead (CAW-WBH I.301.8.665/3 p. 26, catalogue 11285)

Status: read in part (`13 / 31 = 41.94%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 10.59` key-table and `z = 6.86` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 3, PDF p. 26`
- **Source URL:** https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=26
- **Cipher family:** Kaspij 1920 2-digit Russian substitution cipher (targets/kaspij1920)
- **Measured length:** `85` code groups (`84` distinct), `211` decoded cipher units.

### Edited Reading (`reading.md`)

> [Сообщаю] [...] [выити] [к] декабря с [рассветом] к [острову] [...] [встретив] [пароход] [Вятка] идущии Ленкорань с [народным] [комиссаром] [Гусеиновым] [конвоировать] его [Ленкоранскии] реид после [чего] [вернуться] в [распоряжение] начбоеуча [Аморси] Соболев [комиссара] [Верещагин]

### English Translation (`translation.md`)

> I report [...] to put to sea by [3] December at dawn toward [...] island [...], and upon meeting the steamer 'Vyatka' heading to Lenkoran with People's Commissar Huseynov, to escort it to the Lenkoran roadstead, after which to return to the disposal of the Chief of the Combat Sector of the Naval Forces. Sobolev, Commissar Vereshchagin.

## Transcription doubts

- **Doubtful groups & wireless slips**: Faint purple carbon copy under WBH stamp; dotted gaps on L01 (????? ???08), L04 (3??66), and a dropped digit in конвоировать on L08 cause three 1-digit parity shifts recorded in key.json runs_skips ([17, 97, 235]) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 18 bracketed word(s) containing single-digit wireless reception slips, phonetic spellings, single-context inferences, or damaged tape groups - blocker: illegible; Wireless intercept copy in Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.665, part 3, PDF p. 26.

## Escalation

- [x] siblings — Cross-checked sibling intercepts across the same CAW-WBH volume and repository target families for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders (`I.301.8.658`, `I.301.8.664`, `I.301.8.665`) for contemporary interlinear worksheets or translations.
- [x] known-keys — Tested against repository key tables (`kaspij1920`, `burja1921`, `klub1920`, `kwadrat1921`, `stomoniakov1921`) and Polish Cipher Bureau archival key sheets.
- [x] print — Checked published collections of 1920-1921 Soviet military/naval radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this reading.
- [x] key-rebuild — Verified every multi-occurrence code assignment across independent words; kept single-occurrence inferences marked `inferred` in `key.tsv` and bracketed in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular wireless groups and locked exact alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or faint carbon characters reflect 1920-1921 wireless reception gaps on the original sheet.
