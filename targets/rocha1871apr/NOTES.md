# rocha1871apr: General Sóstenes Rocha, San Luis Potosí, to the Minister of War, 23 April 1871 (Catalogue #13022)

Status: **read** (60 of 60 cipher tokens = 100.0% decoded mechanically by an 18-entry 1-to-1 monoalphabetic numerical key; 7 of 9 cipher words exact, 2 single-letter telegraph omissions marked: *Galean[a]* and *sob[r]e*; 5,000-trial Spanish trigram permutation control: `Z = +6.66`, `0/5000`).

**Not a first break (`first_break: false`).** Daniel Bourdeau (21 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-21/digital/held.json`. The work in this folder was done without it.

**Same key as `rocha1871jun`** (catalogue 13024; 18 of 18 shared values). One key, one entry: the two telegrams belong together.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/10846`, PDF p. 28, via Memórica México.
- **Image conditions:** Clean, sharp calligraphic telegraph copy; linked by URL and SHA-256 in `sources.tsv` (not copied into this repository).

## Cipher System & Key Structure
- **System:** Pure 1-to-1 monoalphabetic numerical substitution using 2-digit numbers interspersed with clear Spanish text. Notice the reversed high-band progression for the first five letters (`88=a, 86=b, 84=c, 82=d, 80=e`, stepping down by 2) paired with low-band numbers (`11–37`) for the remaining consonants and vowels (`11=m, 12=g, 13=n, 14=h, 16=i, 17=o, 19=p, 20=l, 23=r, 25=s, 27=t, 31=v, 37=z`).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 18 plaintext values in `key.tsv` evaluated on the 60 tokens (60 characters) under `lang/lexicons/es.json.gz` Spanish character-trigram log-likelihood: real = `-8.0561`, null = `-11.9189 +/- 0.5797` (max `-9.2808`), **`Z = +6.66`**, **`0/5000`** hits (`p < 0.0002`).

## Transcription doubts
- **L4 (`12 88 20 80 88 13`)** - read: `Galean[a]`; checked: image, decode; clearly 6 tokens on p. 28, the clerk omitted the final `88` (`a`).
- **L5 (`25 17 86 80`)** - read: `sob[r]e`; checked: image, decode; clearly 4 tokens on p. 28, the clerk omitted `23` (`r`).

## Remaining gaps
- None; all 60 tokens are mapped and all 9 cipher words are read in full context.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues (no prior write-up; screening draft noted in `catalogue.json`).
- [x] Verified scan of `AHSEDENA XI/481.4/10846` p. 28 and recorded SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`replay.py`, 60/60 mapped, 0.0% unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +6.66`, `0/5000`).
