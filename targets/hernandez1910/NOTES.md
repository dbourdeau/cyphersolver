# Gen. Juan A. Hernández ↔ Vice-President Ramón Corral, 6 & 8 December 1910 ("Clave 3") (`hernandez1910`)

Status: read in part; every gap is blocked from outside. 43 of 46 cipher words (93.5%) follow from the key and the transcription (6 Dec 1910, Gen. Juan A. Hernández to Ramón Corral: 40 of 43; 8 Dec 1910, Ramón Corral to Gen. Juan A. Hernández: 3 of 3).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 23 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/hunt_2026-12-23/mexico3/held.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4658, an AI agent, 28 December 2026). All 237 numbers on PDF p. 125 were compared: no difference. PDF p. 192 was not compared.

- **Catalogue:** `#13043`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/60, vol. 1, PDF pp. 125 and 192 (Memórica México).
- **Correspondents:** Gen. Juan A. Hernández (Chihuahua) ↔ Vice-President Ramón Corral (Mexico City).
- **Date:** 6 December 1910 (minuta no. 658, marked *Clave 3*) and 8 December 1910 (reply).
- **Cipher system:** Homophonic two-digit numerical substitution (numbers 10–99) structured as a **3-row × 30-column periodic table** (`10–39`, `40–69`, `70–99`, period 30), giving up to three homophones spaced by `+30` for every plaintext letter (e.g., `e = 31/61/91`, `i = 32/62/92`, `d = 33/63/93`, `a = 39/69/99`, `t = 19/49/79`, `s = 20/50/80`, `r = 22/52/82`, `n = 23/53/83` plus `51`, `o = 28/58/88`, `l = 29/59/89`).

## External corroboration

Corral's reply on PDF p. 192 carries faint contemporary pencil glosses above both cipher runs (`33-62-98-32-65-15-59-79-99-63` = *dificultad*; `63-69-22-58-82-63-31-53-91-80` = *dar ordenes*). Every one of the 20 numbers in Corral's reply agrees 100% with the period-30 key recovered from Hernández's telegram on PDF p. 125.

## Coverage and verification

- **Transcription:** 257 two-digit cipher numbers across 21 runs (237 in Hernández's telegram on p. 125; 20 in Corral's reply on p. 192), 52 distinct numbers, 257/257 mapped (100%).
- **Mechanical replay:** `replay.py` reproduces the reading with 0.0% unmarked differences (`replay.json`, `replay.tsv`).
- **Statistical control:** `control.py` runs 5,000 random permutations of the 52 cipher-to-plaintext assignments against the `es-modern` character 4-gram LM.

## Remaining gaps
- rev[o]ltoso[s] (twice) and pu[nt]os, on PDF p. 125 - blocker: no-key-material; the typed numbers are clear and do not give the word; the same wrong spelling (*revltosoo*) stands twice

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican telegram folders of the repository: none is the same
- [x] clear-pages - the pencil letters over Corral's reply (PDF p. 192) agree with the key; the rest of the volume was not searched page by page for a clear copy
- [x] known-keys - see siblings
- [x] print - no printed copy is known; Roberto Narváez's book of 2019 and article of 2025 were not checked
- [x] key-rebuild - the key has a value for every sign of the open words, except where a gap says otherwise
- [x] retry - every open word was compared with the scan again in the review; the signs are as transcribed
