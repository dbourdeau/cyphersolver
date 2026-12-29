# zenea1871: B. S. de Zenea, Querétaro, to Gen. Mariano Escobedo, 12 June 1871 (Catalogue #13038)

Status: **read** (32 of 34 cipher words = **94.1%** exact; 170 of 172 cipher tokens = **98.8%** exact with 2 single-digit author slips bracketed; 5,000-trial Spanish character-trigram permutation control: `Z = +18.00`, `0/5000` random keys match or beat the real key).

**Not a first break (`first_break: false`).** Daniel Bourdeau (23 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico2/held.json`. The work in this folder was done without it.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/14609`, vol. 7, PDF pp. 283–286 (ff. 01373–01374), via Memórica México.
- **Image conditions:** Legible 19th-century cursive ink on thin letter paper with minor insect holes/blots along the margin on p. 284 (one blot partially covers token 2 `7` in L10 `42.7.33.56.37` = *busca*). Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Key Recovery
- **System:** Pure 1-to-1 monoalphabetic numerical substitution using 21 attested 1- and 2-digit integers in `0..99` (`0=j, 2=z, 7=u, 9=t, 11=e, 12=i, 17=h, 22=l, 25=f, 33=s, 37=a, 39=m, 40=n, 42=b, 44=r, 54=o, 55=q, 56=c, 69=p, 70=d, 99=g`). Zenea notes on p. 286: *"La clave de esta carta es la que hicimos Pancho y yo en Méjico."*
- **Historical context:** Written on 12 June 1871 from Querétaro during the run-up to the 1871 presidential and state gubernatorial elections (Sebastián Lerdo de Tejada vs. Benito Juárez). Benito Santos de Zenea asks Escobedo for political support, funds (*una orden a Rubio*), armed officers, and a letter winning over Múzquiz against Cervantes.

## Author Slips & Paleographic Notes
- **L2 (`p. 283`):** `99.54.42.11.44.40.12.70.54.44` decodes `gobernidor` (`12=i` slip for `37=a` in *gobern[a]dor*).
- **L10 (`p. 284`):** Token 2 (`7=u` in *busca*) is partially obscured by a small ink blot/hole; the top horizontal bar of `7` is visible and matches *busca sus trabajos*.
- **L11 (`p. 285`):** `69.37.44.9.12.70.37.33.12.54` decodes `partidasio` (`33=s` slip for `44=r` in *partida[r]io*).
- **L1 (`p. 283`):** `37.7.33.12.22.12.54` decodes `ausilio` (standard 19th-century Mexican spelling of *auxilio*, also used in clear text on p. 284).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 21 plaintext values in `key.tsv` evaluated on the 172 tokens under Spanish character-trigram log-likelihood (`embedded_es_corpus`): real = `-9.0430`, null = `-9.8020 ± 0.0422` (max `-9.5417`), **`Z = +18.00`**, **`0/5000`** hits (`p < 0.00020`).

## Transcription doubts
- **L2, token 23 (`12` in `gobernidor`)** - read: `12`; checked: image, decode; clearly written `12` on p. 283, author slip for `37` (`a`).
- **L10, token 2 (`7` in `busca`)** - read: `7`; checked: image, decode; partially covered by an ink blot/hole on p. 284, top stroke consistent with `7` (`u`).
- **L11, token 8 (`33` in `partidasio`)** - read: `33`; checked: image, decode; clearly written `33` on p. 285, author slip for `44` (`r`).

## Remaining gaps
- Two single-digit author slips (`gobern[a]dor`, `partida[r]io`); all 172 tokens are mapped and all 34 cipher words are understood.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json` (`#13038` open; hunt draft noted in `PRIOR_ART.md`).
- [x] Transcribed all 172 tokens from 220 DPI renders of `exp. XI/481.4/14609` vol. 7 pp. 283–286.
- [x] Verified mechanical replay (`replay.py`, `0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +18.00`, `0/5000`).
