# paz1869: Francisco Paz, Querétaro, to the Minister of War, 25 July 1869 (Catalogue #13018)

Status: **read** (388 of 391 cipher tokens = 99.2% decoded mechanically by a 22-entry 1-to-1 monoalphabetic numerical key; 5,000-trial Spanish trigram permutation control: `Z = +8.58`, `0/5000`).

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
- **L33 (`premedit[a]do`)** — clerk omitted `96` (`a`) between `39` (`t`) and `23` (`d`).

## Remaining gaps
- None in the message sense; all 33 cipher passages are read in full.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues (no prior write-up).
- [x] Verified high-resolution renders of `AHSEDENA XI/481.4/9288` pp. 3–4 (including 250 DPI crop of p. 4 lines 1–6) and recorded SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`_replay.py --check`, 0.0% unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +8.58`, `0/5000`).
