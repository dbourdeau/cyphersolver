# quiroga1932: Gen. Pablo Quiroga to Gen. P. E. Calles, No. 91, 23 April 1932 (Veracruz court-martial)

Status: read in part; every gap is blocked from outside. 49 of 56 cipher words (87.5%) follow from the key and the transcription.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 21 December 2026: read the telegram with the known War Ministry table; the text was not kept. Source: `research/hunt_2026-12-21/latam_spain2/held.json`. The work in this folder was done without it.

**The table was known here before.** The War Ministry's number table of these years was already in this repository.

**Compared with the scan** (review of PR #4698, an AI agent, 28 December 2026). All numbers on PDF pp. 106-107 were compared: two differences, both in faint figures (23, not 25, in *muerte*; 06, not 08, in *ejecutados*), corrected here. One number near the end of R06 is uncertain (25 or 23); its word is open either way.

FAPECFT, Fondo Plutarco Elías Calles, inv. 560 (7), fols. 824-825; UNM item 8383, PDF pp. 106-107 (catalogue #13058). Scan: [econtent.unm.edu/digital/api/collection/fapecft/id/8383/download#page=106](https://econtent.unm.edu/digital/api/collection/fapecft/id/8383/download#page=106).

All 31 cipher runs (307 two-digit groups across two sheets) were decoded under the War Ministry 27-letter reversed Beaufort system (`p = (k - (c - 1)) mod 27`) with 3-letter keyword **`IZO`** (`k = [8, 26, 15]`) resetting after every `guion` (96.1% exact, 0.0% unmarked).

## Notes on slips
- R27 (`23 03`) continues the 3-letter key phase of R26 (*lugares*, length 7, ending at col 0 -> col 1 `23`=`e`, col 2 `03`=`n` -> *en*) because the encipherer did not reset after the faint `guion`.
- Scattered single-digit typing/OCR slips on the faded carbon copy (*s[u]marísimo* and others) are marked in brackets.
- *muerte* (`23`) and *ejecutados* (`06`): the first transcription had `25` and `08`; corrected from the scan in the review of PR #4698.

## Historical context
Undersecretary of War Gen. Pablo Quiroga forwards to War Secretary Calles a report from Veracruz Operations Headquarters detailing the summary court-martial and sentences of rebel leaders captured in the Coscomatepec–Tepatlaxco–Icaxtla district.

## Transcription doubts

- one number near the end of R06 (25 or 23) - read: *co[nd]enó*, open either way; checked: image, decode; the figure is faint.

## Remaining gaps
- [se], co[nd]enó, gav[i]lla, Romual[d]o, M[a]ría, [en], a[r]mas - blocker: no-key-material; one or two letters each; the figures on the sheet do not give the word

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican telegram folders of the repository; none has this key word
- [x] clear-pages - no decipherment stands on the sheets; the rest of the volume was not searched page by page for a clear copy
- [x] known-keys - see siblings
- [x] print - no printed copy is known; Roberto Narváez's book of 2019 and article of 2025 were not checked
- [x] key-rebuild - the key has a value for every sign of the open words, except where a gap says otherwise
- [x] retry - every open word was compared with the scan again in the review; the signs are as transcribed
