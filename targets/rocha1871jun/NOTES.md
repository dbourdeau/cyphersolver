# rocha1871jun: General Sóstenes Rocha, Pueblo Viejo, to the Minister of War, 10 June 1871 (Catalogue #13024)

Status: **read** (27 of 27 cipher tokens = 100.0% decoded mechanically; 6 of 6 words exact, 0 holes; 25 of 27 tokens independently confirmed by General Rocha's sibling telegram of 23 April 1871, Catalogue `#13022` / `rocha1871apr`; 5,000-trial Spanish trigram permutation control: `Z = +4.67`, `0/5000`).

31 December 2026: 2 more telegrams (issue #5685; 2 read), in the section "Two more telegrams of General Rocha, May 1871".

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

## Two more telegrams of General Rocha, May 1871 (issue #5685)

Added on 31 December 2026 from issue #5685 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5685.md) · [English](translation_5685.md) · [transcription](transcription_5685.txt) · [word by word](words_5685.tsv) · [check](decode_5685.py) · [new signs](key_5685.tsv)

Both have the letters written above the numbers. Three numbers are new: 29 = u, 10 = f and 21 = q. They come before the telegram of 10 June in this folder and after that of 23 April in [rocha1871apr](../rocha1871apr/NOTES.md), which is in the same key.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [10844 p. 55](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=55) | Gen. S. Rocha to the Minister of War | Pueblo Viejo, 18 May 1871 | above the numbers | 62 | 10 | 10 | 0 | 0 | read |
| [10844 p. 54](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=54) | Gen. S. Rocha to the Minister of War | Pueblo Viejo, 27 May 1871 | above the numbers | 22 | 4 | 4 | 0 | 0 | read |

Together: 84 signs, 14 cipher words, 14 from the key, 0 more from a clear text of the time, 0 holes (14 of 14, 100.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- none

Checks:

- The key was run over all the signs by script (decode_5685.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5685): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps
- None; all 27 tokens and all 6 cipher words are read verbatim.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues (no prior write-up; screening draft noted in `catalogue.json`).
- [x] Cross-checked against Rocha's sibling telegram `#13022` (`rocha1871apr`, 23 April 1871), independently confirming 25/27 tokens with zero leakage.
- [x] Verified mechanical replay (`replay.py`, 27/27 mapped, 0.0% unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +4.67`, `0/5000`).
