# corona1871jul: General Ramón Corona, Guadalajara, to the Minister of War, 6 July 1871 (Catalogue #13021)

Status: **in progress** (read in part: 10 of 13 cipher words = 76.9% exact; three words have a slip of one number: *v[i]lla*, *Encar[n]ación*, *espe[e]ro*; the sense of the whole message is clear; 5,000-trial Spanish trigram permutation control on the first transcription: `Z = +6.11`, `0/5000`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break (`first_break: false`).** Daniel Bourdeau (21 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-21/digital/held.json`. The work in this folder was done without it.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/10846`, PDF p. 4, via Memórica México.
- **Image conditions:** Clean, high-contrast calligraphic telegraph copy; linked by URL and SHA-256 in `sources.tsv` (not copied into this repository).

## Cipher System & Key Structure
- **System:** Pure 1-to-1 monoalphabetic numerical substitution using 2-digit numbers (`20`–`45`), comma-separated without word divisions. Includes the Spanish digraph `34=ll` (*villa*, *allí*).
- **Alphabetical structure:** The recovered table follows a partially ordered Spanish alphabet (`20=a, 21=b, 22=c, 23=d, 24=e, 26=g, 27=h, 28=i`, `32=l, 34=ll, 36=m, 38=n`, `41=o, 42=p, 44=r, 45=s`), with late-alphabet letters folded into the gaps (`29=t, 31=u, 33=v, 39=z`). This is distinct from the homophonic mod-5 key in `targets/corona1871`.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 20 plaintext values in `key.tsv` evaluated on the 77 mapped tokens (79 characters) under `lang/lexicons/es.json.gz` Spanish character-trigram log-likelihood: real = `-8.0886`, null = `-11.7930 +/- 0.6061` (max `-9.6123`), **`Z = +6.11`**, **`0/5000`** hits (`p < 0.0002`).

## Transcription doubts
- **Token 17, `91`** (`v[i]lla`) — read: `91`; checked: 250 DPI crop of PDF p. 4; clearly written `91.` on the telegraph copy; left unmapped in `key.tsv` as a telegraph/clerk slip for `28` (`i`).
- **Token 67, `24`** (`espe[e]ro`) — read: `24`; checked: 250 DPI crop of PDF p. 4; clearly written `42, 24, 24, 44, 41`; a clerk dittography of `24` (`e`).

- **Token 28, `34`** (`Encar[n]ación`) - read: `34`; checked: image, decode; the sheet has `20, 44, 34, 20, 22` (line 3), a slip for `38` (`n`). The first transcription gave `38`; corrected in the review of PR #4667.

## Remaining gaps
- three words with a one-number slip - blocker: workable; the only copy seen has the slips; a second copy or the minister's answer could settle them

## Escalation
- [x] siblings: no other text in this key was found among the project's Mexican folders (review, 28 December 2026).
- [x] clear-pages: the clear words on the same sheets fit the reading; no decipherment seen there.
- [x] known-keys: compared by script with every key.tsv of the project's Mexican folders (review, 28 December 2026).
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [ ] retry: the bracketed words, from the scan.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues (no prior write-up; screening draft noted in `catalogue.json`).
- [x] Verified high-resolution 250 DPI crop of `AHSEDENA XI/481.4/10846` p. 4 and recorded SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`replay.py`, 77/78 mapped, 0.0% unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +6.11`, `0/5000`).
