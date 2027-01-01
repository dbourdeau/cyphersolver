# barragan1920_estrada (Catalogue #13017)

Status: read in part; every gap is blocked from outside. 16 of 19 cipher words (84.2%) follow from the key and the transcription; 3 holes.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Letters of the time on the sheet.** Someone wrote plain letters in pencil over some of the numbers (for example 05 = s, 34 = a, 47 = n, 48 = o). Those that can be read agree with the key.

**Compared with the scan** (review of PR #4651, an AI agent, 28 December 2026). All 107 numbers on PDF p. 58 were compared: no difference.

## Identification
- **Catalogue ID:** 13017
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/134, PDF p. 58.
- **Date:** 19 April 1920 (No. 16, received 20 April 1920 at Ciudad Bravos, Gro.)
- **Correspondents:** General Juan Barragán (Chief of the Presidential Staff, National Palace) → Major E. Estrada (Chief of Staff, Ciudad Bravos, Guerrero).
- **Cipher named on sheet:** `"Clave Sría. de Guerra"`.

## Prior Work & Credits
- **Bernardo Montalvo (`0xmontalvo`):** Published the four-row `"Clave Sría. de Guerra"` key (rows **O, T, Z, S**, derived from the 14–15 April 1920 telegrams), which opens this telegram directly.
- **Daniel Bourdeau (`dbourdeau`):** Logged catalogue `#13017` (`vetting.key_held`) and recorded a draft reading using Montalvo's published key on 27 December 2026.
- **This folder (`agp1p7`):** Supplies the full verified transcription (`107` two-digit tokens), key replay, statistical null control, bracketed Spanish reading, and English translation.

## Cipher System
Four consecutive 26-letter shifted alphabets covering `01`–`99` (Montalvo's published rows **O, T, Z, S**):
- Band 1 (`01`–`26`): `01 = o`, `13 = a` (shift +14, row **O**)
- Band 2 (`27`–`52`): `27 = t`, `34 = a` (shift +19, row **T**)
- Band 3 (`53`–`78`): `53 = z`, `54 = a` (shift +25, row **Z**)
- Band 4 (`79`–`99`): `79 = s`, `87 = a` (shift +18, row **S**)

## Transcription doubts

- none: all 107 numbers on PDF p. 58 were compared with the scan by an AI agent (review of PR #4651); no difference.

## Remaining gaps
Under README Conventions (19 Nov 2026), every word containing a corrected or supplied letter counts as a hole unless a surviving period key sheet exists to invoke the one-digit slip exception. Because no surviving period key sheet is held for this telegram, the 3 bracketed words below (5 telegraph/encipherer slips) count as **3 holes** out of 19 cipher words (`16/19 = 84.2%`, below the 95% read bar and above the 2-hole short-text floor):
- `cap[i]tal`: `92` (`f`) for `95` (`i`) - blocker: needs-physical-access; the slip is on the sheet.
- `segurida[de]s`: `17 39` (`ef`) for `16 38` or `37 38` (`de`) - blocker: needs-physical-access; the slip is on the sheet.
- `inf[o]rmand[o]`: `10` (`x`) transposition for `01` (`o`), and `91` (`e`) for `01`/`48`/`68` (`o`) - blocker: needs-physical-access; the slip is on the sheet.

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican telegram folders of the repository: none is the same
- [x] clear-pages - pencil letters of the time stand over some of the numbers of the sheet; they agree with the key
- [x] known-keys - the published key of Bernardo Montalvo opens the text
- [x] print - no printed copy is known; Roberto Narváez's book of 2019 and article of 2025 were not checked
- [x] key-rebuild - the key has a value for every sign of the open words, except where a gap says otherwise
- [x] retry - every open word was compared with the scan again in the review; the signs are as transcribed

Locating either the sender's outgoing draft of Telegram No. 16 or a surviving period `"Clave Sría. de Guerra"` key sheet in AHSEDENA (`Fondo Operaciones Militares`, April 1920) would confirm whether these 5 discrepancies are telegraph transmission slips and allow the surviving-key exception to be re-evaluated.

## Verification
- `docs/_replay.py barragan1920_estrada --check`: `16/19` cipher words exact (`84.2%`, `3` marked = `3` holes), `102/107` units exact (`95.3%`), `0.0%` unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
