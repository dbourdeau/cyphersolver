# monroy1869: Y. J. Monroy, Linares, two messages in the "cifra del N." to Gen. Escobedo and Lic. Joaquín M. Escoto, 7 October 1869 (Catalogue #13036)

Status: **read** (39 of 39 cipher words = **100.0%** exact; 171 of 171 cipher tokens = **100.0%** decoded verbatim with zero slips and zero holes; 5,000-trial Spanish character-trigram permutation control: `Z = +13.65`, `0/5000` random keys match or beat the real key).

**Not a first break (`first_break: false`).** Daniel Bourdeau (23 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico2/held.json`. The work in this folder was done without it.

**Same key as `larranaga1869`.** All 21 values here equal the values of General Larrañaga's key (catalogue 13019), whose table Roberto Narváez printed in *Historia Mexicana* 65/2 (2015), p. 856. The key was first worked out here from the ciphertext and matched with that table in the review of PR #4659. One key, one entry: this folder belongs with `larranaga1869`.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/14609`, vol. 3, PDF p. 91 (f. 00450) and p. 136 (f. 00480), via Memórica México.
- **Image conditions:** Clean, high-contrast ink on blue graph paper; every two-digit cipher token is crisp and unambiguous. Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Key Recovery
- **System:** Pure 1-to-1 monoalphabetic numerical substitution using 21 attested two-digit integers in `12..95` (`12=s, 16=l, 18=q, 24=j, 27=r, 32=a, 33=f, 36=h, 39=t, 41=b, 44=d, 45=u, 48=i, 53=c, 57=o, 66=e, 73=n, 74=g, 86=y, 94=p, 95=m`). Numbers are dot-separated; word boundaries are lightly spaced on the manuscript and omitted in the mechanical stream.
- **Historical note:** Both messages were dispatched from Linares on 7 October 1869, marked `(cifra del N.)` ("cipher of the North"?). They concern the health of Juan C. Doria (provisional governor of Hidalgo / close associate of Escobedo) — or use "el enfermo" / "el doctor" as cover phrasing — and arrange a special courier (*estraordinario*) stationed at Matehuala to bring Escoto's urgent reply to Doria's family. Note standard 19th-century Mexican orthography: `dirijeme` and `estraordinario`.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 21 plaintext values in `key.tsv` evaluated on the 171 tokens under Spanish character-trigram log-likelihood (`embedded_es_corpus`): real = `-9.1992`, null = `-9.8009 ± 0.0441` (max `-9.5879`), **`Z = +13.65`**, **`0/5000`** hits (`p < 0.00020`).

## Transcription doubts
- None. Two small ink cancellations by the scribe on p. 136 (immediately before `44.57.27.48.32` = *Doria* and before `86.32.12.48` = *y así*) are clearly struck through and omitted.

## Remaining gaps
- None; all 171 tokens (39 cipher words) are read verbatim. Rare Spanish letters (`k, ñ, v, w, x, z`) do not occur in these two messages.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json` (`#13036` open; hunt draft noted in `PRIOR_ART.md`).
- [x] Transcribed all 171 tokens directly from 220 DPI renders of `exp. XI/481.4/14609` vol. 3 pp. 91 and 136.
- [x] Verified 100.0% exact mechanical replay (`replay.py`, `0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +13.65`, `0/5000`).
