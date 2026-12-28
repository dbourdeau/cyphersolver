# rocha1871jun: General Sóstenes Rocha, Pueblo Viejo, to the Minister of War, 10 June 1871 (Catalogue #13024)

Status: **read** (27 of 27 cipher tokens = 100.0% decoded mechanically; 6 of 6 words exact, 0 holes; 25 of 27 tokens independently confirmed by General Rocha's sibling telegram of 23 April 1871, Catalogue `#13022` / `rocha1871apr`; 5,000-trial Spanish trigram permutation control: `Z = +4.67`, `0/5000`).

**Not a first break (`first_break: false`).** Daniel Bourdeau (23 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico/held.json`. The work in this folder was done without it.

**Same key as `rocha1871apr`** (catalogue 13022; 18 of 18 shared values). One key, one entry: the two telegrams belong together.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/9884`, PDF p. 216 (folio 207), via Memórica México.
- **Image conditions:** Clean, high-contrast calligraphic telegraph copy; linked by URL and SHA-256 in `sources.tsv`.

## Cipher System & Sibling Key Confirmation
- **System:** Pure 1-to-1 monoalphabetic numerical substitution using 2-digit numbers (`88=a, 86=b, 84=c, 82=d, 80=e` stepping down by 2; `11–37` for remaining letters), identical to General Sóstenes Rocha's 23 April 1871 telegram (`rocha1871apr`, Catalogue `#13022`).
- **Cross-telegram proof:** Although the cipher passage is only 27 tokens long, applying the 18-entry key from `#13022` blindly decodes 25 of 27 tokens verbatim (`ma?ana al amanecer do? el asalto`), leaving only `15=ñ` and `35=y` to complete the 20-entry table.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 20 plaintext values in `key.tsv` evaluated on the 27 tokens (27 characters) under `lang/lexicons/es.json.gz` Spanish character-trigram log-likelihood: real = `-7.6927`, null = `-12.0558 +/- 0.9351` (max `-8.3287`), **`Z = +4.67`**, **`0/5000`** hits (`p = 0.00000`).

## Transcription doubts
- None; all 27 numbers on p. 216 are clearly legible.

## Remaining gaps
- None; all 27 tokens and all 6 cipher words are read verbatim.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues (no prior write-up; screening draft noted in `catalogue.json`).
- [x] Cross-checked against Rocha's sibling telegram `#13022` (`rocha1871apr`, 23 April 1871), independently confirming 25/27 tokens with zero leakage.
- [x] Verified mechanical replay (`replay.py`, 27/27 mapped, 0.0% unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +4.67`, `0/5000`).
