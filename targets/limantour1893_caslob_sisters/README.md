# limantour1893_caslob_sisters (catalogue #10821, #10822, #11422)

**Status:** `read in part` (**24/28** code tokens = **85.7%** decoded verbatim from *The ABC Universal Commercial Electric Telegraphic Code*, 4th edition, 1881, using per-cable Christian-name serial-shift indicators; 4 open tokens across 3 entries: `cendre` x2, `Constants` x1, `calomnie` x1).

Sister package to `limantour1893_caslob` (`#12927` `Libro1.3` + companion `Libro1.18`), covering the three previously unclaimed Limantour -> `"Caslob"` (Sir Ernest Cassel, London) copybook cables in CEHM-Carso Fondo CDLIV.

## Verified indicator shifts & blind control (`control.py`)

| Cat. | Shelfmark | Date | Indicator | Shift | Decoded / Total | Rank 1-word headwords (raw OCR) |
| --- | --- | --- | --- | ---: | ---: | --- |
| `#10821` | `Ministro-I.1.Libro2.420` | 12 Aug 1893 | `Henry` | `-100` | **12/14** (85.7%) | 7/11, **Z = +7.51**, rank **1/14,395**, *p* = 6.947e-05 |
| `#10822` | `Ministro-I.1.Libro2.426` | 14 Aug 1893 | `Alfred` | `+90` | **8/9** (88.9%) | 6/8, **Z = +7.58**, rank **1/14,696**, *p* = 6.805e-05 |
| `#11422` | `Ministro-I.2.Libro6.412` | 1 Feb 1894* | `Charles` | `+50` | **4/5** (80.0%) | 3/4, **Z = +5.38**, rank **1/15,092**, *p* = 1.325e-03 |

*Scan header reads `México Febrero 1/94` (1 February 1894), correcting the catalogue estimate `"February 1894, about the 4th"`. Note `Charles = +50` replicates `Libro1.18` (28 June 1893) identically seven months later.*

## Decoded readings

### `#10821` — `Libro2.420` (12 August 1893, `Henry` = `-100`)
> **[Action.]** **[cendre: open]** **[It does not appear]** to me a breach at most **[Think.]** **[Matter(s).]** may be **[Subject to]** diverse **[View.]** notwithstanding would be **[Inclined.]** friendly **[Interfere.]** between you and **[cendre: open]** were I— previously **[Advised.]** about probabilities constant **[Accept.]** government's **[View.]** transmitted by Noetz[lin] **[30th day of July]**.

*(Independent confirmation: `wardens` = pluralized `15055 Warden` -> `14955 Voiceless = View.` occurs twice; `cendre` appears twice unchanged under both `Charles = +50` and `Henry = -100`, confirming a fixed private supplement name/firm.)*

### `#10822` — `Libro2.426` (14 August 1893, `Alfred` = `+90`)
> **[Your telegram to hand]** and will **[WAIT.]** **[Constants: open]** **[View.]** warn you **[Only.]** am strongly solicited on all sides **[Make.]** **[Announce.]** **[Payment in full]** sixes initiative Camacho **[Will.]** confer with you.

*(Clerk transposition `viceregent` = `14898 Vicegerent` + 90 = `14988 WABBLE = WAIT.`; pluralized `verminates` = `14865 Verminate` + 90 = `14955 Voiceless = View.`, sharing the exact destination serial `14955` with `#10821`'s `wardens`. `sixes` is plain English financial slang for Mexico's 6% external gold bonds; `initiative` is plain English.)*

### `#11422` — `Libro6.412` (1 February 1894, `Charles` = `+50`)
> **[Have private information]** from **[calomnie: open]** confirming unlikelihood American government to **[Take.]** initiative may we **[Expect.]** **[Something.]** from Germany

*(Same indicator `Charles = +50` as `Libro1.18` of 28 June 1893; `initiative` is plain English.)*

## Files

- `transcription/limantour1893_caslob_sisters.txt` — diplomatic transcription of all three cables
- `decryption/limantour1893_caslob_sisters.txt` — unedited mechanical decryption via `key.tsv`
- `key.tsv` — ABC 4th ed. (1881) mapping with visually verified Archive.org leaf/page citations
- `replay.py` — reproducible key replay (`docs/_replay.py --check`)
- `control.py` — standalone non-circular raw-OCR headword-length control (rank 1 on all three cables)
- `NOTES.md` — forensic provenance, scan hashes, visual verification audit, OCR offset catches, and gap analysis
- `profile.json` — machine-readable target profile (`0 unknown`, no `reading_review`)
- `SHA256SUMS.txt` — file checksums
