# barragan1920_estrada (Catalogue #13017)

Status: read in part; every gap is blocked from outside. 16 of 19 cipher words (84.2%) follow from the key and the transcription.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: tried the published key of Bernardo Montalvo on this telegram and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Key found earlier by Bernardo Montalvo.** Bernardo Montalvo (0xmontalvo) recovered the same key (starting letters O, T, Z, S) from two telegrams of 14 and 15 April 1920 on PDF pp. 39-40 and 46-49 of the same volume (nos. 458 and 459 of the index in https://doi.org/10.5281/zenodo.25595075). This telegram is not in that index. The key was recovered here again from this telegram alone.

**Letters of the time on the sheet.** Someone wrote plain letters in pencil over some of the numbers (for example 05 = s, 34 = a, 47 = n, 48 = o). Those that can be read agree with the key.

**Compared with the scan** (review of PR #4651, an AI agent, 28 December 2026). All 107 numbers on PDF p. 58 were compared: no difference.

## Identification
- **Catalogue ID:** 13017
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/134, PDF p. 58.
- **Date:** 19 April 1920 (No. 16, received 20 April 1920 at Ciudad Bravos, Gro.)
- **Correspondents:** General Juan Barragán (Chief of the Presidential Staff, National Palace) → Major E. Estrada (Chief of Staff, Ciudad Bravos, Guerrero).
- **Cipher named on sheet:** `"Clave Sría. de Guerra"`.

## Cipher System
Four consecutive 26-letter shifted alphabets covering `01`–`99`:
- Band 1 (`01`–`26`): `01 = o`, `13 = a` (shift +14)
- Band 2 (`27`–`52`): `27 = t`, `34 = a` (shift +19)
- Band 3 (`53`–`78`): `53 = z`, `54 = a` (shift +25)
- Band 4 (`79`–`99`): `79 = s`, `87 = a` (shift +18)

## Telegraph Slips (marked in `[ ]`)
- `92` (`f`) in `cap[i]tal`: slip for `95` (`i`).
- `17 39` (`ef`) in `segurida[de]s`: slip for `16 38` or `37 38` (`de`).
- `10` (`x`) in `inf[o]rmando`: digit transposition for `01` (`o`).
- `91` (`e`) in `informand[o]`: slip for `01`/`48`/`68` (`o`).

## Verification
- `docs/_replay.py barragan1920_estrada --check`: 102/107 units exact (95.3%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).

## Remaining gaps
- cap[i]tal, segurida[de]s, inf[o]rmand[o] - blocker: no-key-material; one or two letters each; the figures on the sheet are clear and do not give the word

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican telegram folders of the repository: none is the same
- [x] clear-pages - pencil letters of the time stand over some of the numbers of the sheet; they agree with the key
- [x] known-keys - see siblings
- [x] print - no printed copy is known; Roberto Narváez's book of 2019 and article of 2025 were not checked
- [x] key-rebuild - the key has a value for every sign of the open words, except where a gap says otherwise
- [x] retry - every open word was compared with the scan again in the review; the signs are as transcribed
