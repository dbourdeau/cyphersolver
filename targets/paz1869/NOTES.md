# paz1869: Francisco Paz, Querétaro, to the Minister of War, 25 July 1869 (Catalogue #13018)

Status: **in progress** (read in part: 66 of 72 cipher words = 91.7% exact; every passage gives connected sense; 6 words have a slip of one number; 5,000-trial Spanish trigram permutation control on the first transcription: `Z = +8.58`, `0/5000`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break (`first_break: false`).** Daniel Bourdeau (21 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-21/digital/held.json`. The work in this folder was done without it.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/9288`, PDF pp. 3–4 (folio 2r–v), via Memórica México.
- **Image conditions:** Clean, high-contrast calligraphic telegraph copy; linked by URL and SHA-256 in `sources.tsv`.

## Cipher System
- **System:** Pure 1-to-1 monoalphabetic numerical substitution using 22 two-digit numbers (`14`–`96`, including Spanish digraph `26=ll`), hyphen-separated without word divisions, interspersed with clear Spanish text. Uses standard 19th-century orthography (`28=g` in *gefes* for *jefes*, `45=j` in *Jaramillo*).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 22 plaintext values in `key.tsv` evaluated on the 388 mapped tokens (392 characters) under `lang/lexicons/es.json.gz` Spanish character-trigram log-likelihood: real = `-7.9188`, null = `-12.0631 +/- 0.4832` (max `-10.2477`), **`Z = +8.58`**, **`0/5000`** hits (`p < 0.0002`).

## Transcription doubts
- **L5 (`7`) & L15 (`75`)** — literal numeral `7` ("los 7 diputados") and clerk slip `75` ("disidente de los 7 y"); left unmapped in `key.tsv` and bracketed in `reading.md`.
- **L14 (`58`)** — clearly written `58` on p. 4 line 4 in `Vieyti[a]`; clerk slip for `96` (`a`), left unmapped in `key.tsv`.
- **L25 (`13`)**, **L27 (`45`)**, **L29 (`23`)** — read on p. 4: `42-25-86-39-73-91-13-96-74` (*Contre[r]as*), `25-45-61-87` (*diso[l]ví*), `95-25-74-23-14-87-42` (*los [o]ficiales*); clerk slips for `73`, `95` and `25`. The first transcription gave the expected numbers; corrected in the review of PR #4689.
- **L33 (`premedit[a]do`)** — clerk omitted `96` (`a`) between `39` (`t`) and `23` (`d`).

## Remaining gaps
- 6 words with a one-number slip - blocker: workable; Vieyti[a], Contre[r]as, diso[l]ví, [o]ficiales, premedit[a]do and `75` in L15; no second copy seen

## Escalation
- [x] siblings: no other text in this key was found among the project's Mexican folders (review, 28 December 2026).
- [x] clear-pages: the clear words on the same sheets fit the reading; no decipherment seen there.
- [x] known-keys: compared by script with every key.tsv of the project's Mexican folders (review, 28 December 2026).
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [ ] retry: the bracketed words, from the scan.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues (no prior write-up).
- [x] Verified high-resolution renders of `AHSEDENA XI/481.4/9288` pp. 3–4 (including 250 DPI crop of p. 4 lines 1–6) and recorded SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`_replay.py --check`, 0.0% unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +8.58`, `0/5000`).
