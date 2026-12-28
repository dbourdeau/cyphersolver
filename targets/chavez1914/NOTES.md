# chavez1914 (Catalogue #13003)

Status: read in part; every gap is blocked from outside. 19 of 24 cipher words (79.2%) follow from the key and the transcription (Telegram of 25 February 1914: 9 of 10; Telegram of 28 February 1914: 10 of 14).

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4695, an AI agent, 28 December 2026). All numbers on both sheets (exp. 336, PDF p. 2; exp. 334, vol. I, PDF p. 174) were compared: no difference.

## Identification
- **Catalogue ID:** 13003
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/336, PDF p. 2 (25 Feb 1914) and exp. XI/481.5/334, tomo I, PDF p. 174 (28 Feb 1914).
- **Date:** 25 and 28 February 1914
- **Correspondents:** Lt. Col. Carlos Chávez (Hacienda de Espíritu Santo) → Commanding General of the Division, San Luis Potosí.

## Cipher System
Monoalphabetic two-digit substitution with 22 attested letter codes (including `30 = ñ`, folded to `n`), plus one nomenclator code `90` appearing three times in Telegram 2 (`a batir 90`, `90 se encuentran en Yescas`, `un Winchester de 90`).

## Verification
- `docs/_replay.py chavez1914 --check`: 158/160 units exact (98.8%), 3 open-code occurrences of `90`, 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).

## Remaining gaps
- code 90, three times (telegram of 28 February) - blocker: no-key-material; one code number for a word, perhaps *rebeldes*; no code list was found
- suble[v]ados (telegram of 28 February) - blocker: no-key-material; one letter; the figures on the sheet are clear and do not give the word

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican telegram folders of the repository: none is the same
- [x] clear-pages - no decipherment stands on the sheets; the rest of the volume was not searched page by page for a clear copy
- [x] known-keys - see siblings
- [x] print - no printed copy is known; Roberto Narváez's book of 2019 and article of 2025 were not checked
- [x] key-rebuild - the code number 90 stands alone; no second text with it was found
- [x] retry - every open word was compared with the scan again in the review; the signs are as transcribed
