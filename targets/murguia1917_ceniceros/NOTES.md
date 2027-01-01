# murguia1917_ceniceros (Catalogue #13005)

Status: read in part; every gap is blocked from outside. 143 of 156 cipher words (91.7%) follow from the key and the transcription (Telegram no. 515, PDF p. 246: 9 of 11; Telegram no. 491, PDF p. 248: 71 of 77; Telegram no. 493, PDF p. 254: 63 of 68).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4700, an AI agent, 28 December 2026). All 737 numbers on PDF pp. 246, 248 and 254 were compared: one difference. In *como* (no. 491) the typist typed 13 over another number; the first transcription had 15 (corrected here).

## Identification
- **Catalogue ID:** 13005
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/76, tomo V, PDF pp. 246 (No. 515), 248 (No. 491), 254 (No. 493).
- **Date:** 21 December 1917
- **Correspondents:** General Francisco Murguía (Chihuahua) → Col. Apolonio Cano, Col. Alejandro Ceniceros, and Gen. Pablo González (Rosario, Durango).
- **Cipher named on sheet:** `"Clave Corl. Ceniceros"`.

## Cipher System
Two-digit homophonic substitution using 52 distinct codes for 22 Spanish letters, with systematic `+20` homophone pairings (`11/31=e`, `13/33=c`, `15/35=d`, `16/36=a`, `17/37=i`, `18/38=g`, `28/48/88=z`, `50/70=o`, `53/73=m`, `54/74=s`, `55/75=n`, `57/77=r`, `58/78=p`, `59/79=l`, `26/46/86=t`).

## Verification
- `docs/_replay.py murguia1917_ceniceros --check`: 726/737 units exact (98.5%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).

## Remaining gaps
- Flor[i]do, [co]llegada, Gonzá[l]ez, [Durango], hacie[n]da, [de] (no. 491) - blocker: no-key-material; wrong, extra or missing letters; the figures on the sheet are clear and do not give the word
- [l]as, un[a], combinad[a], t[o]das, [ba]n[d]as (no. 493) - blocker: no-key-material; wrong, extra or missing letters; the figures on the sheet are clear and do not give the word

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican telegram folders of the repository: none is the same
- [x] clear-pages - the clear text of another telegram in this key is on PDF p. 239; the rest of the volume was not searched page by page for clear copies of these three
- [x] known-keys - see siblings
- [x] print - no printed copy is known; Roberto Narváez's book of 2019 and article of 2025 were not checked
- [x] key-rebuild - the key has a value for every sign of the open words, except where a gap says otherwise
- [x] retry - every open word was compared with the scan again in the review; the signs are as transcribed
