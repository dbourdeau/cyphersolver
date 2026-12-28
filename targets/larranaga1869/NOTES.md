# larranaga1869: Gen. Manuel Larrañaga and Gen. Mariano Escobedo to the Minister of War, June 1869 – 11 January 1870 (Catalogue #13019)

Status: **read** (877 of 879 cipher tokens = 99.8% decoded mechanically by a 26-entry two-digit numerical key; 5,000-trial Spanish trigram permutation control: `Z = +9.57`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/9288`, PDF pp. 2, 11, 15, 16, 17 (ff. 1, 7, 11, 12, 13) and `exp. XI/481.4/10846`, PDF pp. 6–7, 12–15 (ff. 4r–v, 8r–9v), via Memórica México.
- **Image conditions:** Clean calligraphic telegraph sheets; every page was verified at high resolution and linked by URL and SHA-256 in `sources.tsv`.

## Cipher System
- **System:** Homophonic monoalphabetic two-digit numerical substitution (`12`–`95`), period- or hyphen-separated without word divisions, interspersed with clear Spanish. Includes the Spanish digraph `62=ll` (in `ellos`, L7) and two homophone pairs: `26`/`86`=`y` (both used in the same telegram, L9) and `38`/`39`=`t` (`38` in `Toledo estuvo`, L8). Standard 19th-century Mexican orthography (`ecsasperada`, `Moctesuma`, `piesas`, `montana`, `concerbar`) is preserved verbatim.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 26 plaintext values in `key.tsv` evaluated on the 877 mapped tokens (878 characters) under `es.json.gz` Spanish character-trigram log-likelihood: real = `-7.9907`, null = `-12.3938 +/- 0.4599` (max `-9.6911`), **`Z = +9.57`**, **`0/5000`** hits (`p < 0.0002`).

## Transcription doubts
- **L10 (`11`) & L12 (`72`)** — two single-occurrence telegraphist slips clearly written on `10846` pp. 12 and 13 (`confi[a]ndo` for `32`=`a`, `dispo[n]ible` for `73`=`n`); left unmapped in `key.tsv` and bracketed in `reading.md`.
- **Minor clerk slips & dittographies** — L1 `45` for `y` (`Bustamante [y]`), `26` for `p` (`[p]or`); L3 `45` for `y` (`no ha[y] ni`); L6 stray `33` (`ca[f]ballos`); L7 dittography `39 66 45 66` (`[teue]`), slip `rest[h]stablecer`, and `73` for `c` (`mu[c]hos`); L10 `38` for `18` (`en [q]ue`) and omitted `o` (`dispuest[o]`); L11 `set[e]ci[e]ntos`; L12 `cu[y]a` and `r[u]mbo`; L13 `lleg[u]e`. All are faithfully transcribed and bracketed in `reading.md`.

## Remaining gaps
- None in the message sense; all 13 cipher passages across all 7 telegrams are read in full.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues (no prior write-up of these seven telegrams).
- [x] Verified high-resolution renders of all 11 archival pages (`9288` pp. 2, 11, 15, 16, 17; `10846` pp. 6–7, 12–15) and recorded PDF SHA-256 hashes in `sources.tsv`.
- [x] Verified mechanical replay (`_replay.py --check`, 0.0% unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +9.57`, `0/5000`).
