# corona1871jul: General Ramón Corona, Guadalajara, to the Minister of War, 6 July 1871 (Catalogue #13021)

Status: **read** (77 of 78 cipher tokens = 98.7% decoded mechanically by a 20-entry 1-to-1 monoalphabetic numerical key; 10 of 12 words exact, 2 clerk slips marked: token 17 `91` for `28`=`i` in *villa* and token 67 dittography `24` in *espe[e]ro*; 5,000-trial Spanish trigram permutation control: `Z = +6.11`, `0/5000`).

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

## Remaining gaps
- None in the message sense; token 17 (`91`) is an unmapped single-token clerk slip for `28` (`i`) in *villa* on the sole surviving copy.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues (no prior write-up; screening draft noted in `catalogue.json`).
- [x] Verified high-resolution 250 DPI crop of `AHSEDENA XI/481.4/10846` p. 4 and recorded SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`replay.py`, 77/78 mapped, 0.0% unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +6.11`, `0/5000`).
