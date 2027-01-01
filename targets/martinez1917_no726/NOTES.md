# martinez1917_no726 (Catalogue #13009)

Status: read in part; every gap is blocked from outside. 24 of 30 cipher words (80.0%) follow from the key and the transcription.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4664, an AI agent, 28 December 2026). All 192 numbers on PDF p. 19 were compared: no difference.

## Identification
- **Catalogue ID:** 13009
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/76, tomo VI, PDF p. 19.
- **Date:** 30 December 1917 (No. 726)
- **Correspondents:** General Eugenio Martínez (Chihuahua) → General José C. Murguía (Ojinaga, via United States).

## Cipher System
Four consecutive 26-letter shifted alphabets covering `01`–`99` plus `00`:
- Band 1 (`01`–`26`): `01 = m`, `15 = a`
- Band 2 (`27`–`52`): `27 = m`, `41 = a`
- Band 3 (`53`–`78`): `53 = w`, `57 = a`
- Band 4 (`79`–`99`, `00`): `79 = z`, `80 = a`, `00 = u`

## Verification
- `docs/_replay.py martinez1917_no726 --check`: 185/192 units exact (96.4%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).

## Remaining gaps
- San Sosten[es], d[i]cho, prov[i]siones, forra[j]es, e[m]barcar, fon[d]os - blocker: no-key-material; one letter or syllable each; the figures on the sheet are clear and do not give the word

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican telegram folders of the repository: none is the same
- [x] clear-pages - no decipherment stands on the sheets; the rest of the volume was not searched page by page for a clear copy
- [x] known-keys - see siblings
- [x] print - no printed copy is known; Roberto Narváez's book of 2019 and article of 2025 were not checked
- [x] key-rebuild - the key has a value for every sign of the open words, except where a gap says otherwise
- [x] retry - every open word was compared with the scan again in the review; the signs are as transcribed
