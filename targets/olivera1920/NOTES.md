# olivera1920 (Catalogue #13014)

Status: read in part; every gap is blocked from outside. 27 of 34 cipher words (79.4%) follow from the key and the transcription (Telegram no. 12, PDF pp. 56-57: 15 of 19; Telegram no. 79, PDF pp. 59-60: 12 of 15).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4674, an AI agent, 28 December 2026). All numbers on PDF pp. 56-57 and 59-60 were compared: three differences, all in no. 79 and corrected here. In *cond[u]ciendo* the sheet has 75, not 42; 75 is not in the key. In *inalámbricas* the sheet has 49 89 17 49 93 where the first transcription had 49 17 89 93.

## Identification
- **Catalogue ID:** 13014
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/134, PDF pp. 56–57 (No. 12) and pp. 59–60 (No. 79).
- **Date:** 18 April 1920 (Nos. 12 and 79)
- **Correspondents:** Capt. 2o. Alfonso Olivera (Acapulco, Guerrero) → General Fortunato Maycotte (Ciudad Bravos / Chilpancingo, Guerrero).

## Cipher System
Two-digit homophonic substitution using 23 distinct codes for 18 Spanish letters (mostly monoalphabetic, with two codes each for `a`, `b`, `e`, `r`: `49/89=a`, `47/87=b`, `46/86=e`, `10/90=r`).

## Verification
- `docs/_replay.py olivera1920 --check`: 238/241 units exact (98.8%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).

## Remaining gaps
- [s]e, ah[o]rita, inalám[b]ricas, [aprehenda] (no. 12) - blocker: no-key-material; a letter left out or wrong; the figures on the sheet are clear and do not give the word
- cond[u]ciendo, estac[i]ones, in[a]lámbrica[s] (no. 79) - blocker: no-key-material; a letter left out or wrong; 75 stands for u once and is in no other word

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican telegram folders of the repository: none is the same
- [x] clear-pages - no decipherment stands on the sheets; the rest of the volume was not searched page by page for a clear copy
- [x] known-keys - see siblings
- [x] print - no printed copy is known; Roberto Narváez's book of 2019 and article of 2025 were not checked
- [x] key-rebuild - the key has a value for every sign of the open words, except where a gap says otherwise
- [x] retry - every open word was compared with the scan again in the review; the signs are as transcribed
