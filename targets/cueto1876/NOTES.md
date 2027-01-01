# cueto1876: Colonel J. B. Cueto, Veracruz, to the Minister of War, 20–21 October 1876 (Catalogue #13033)

Status: **read in part, open avenues** (63 of 71 cipher words = 88.7% exact; 8 words with a telegraph slip are bracketed; 308 of 315 letters exact; 5,000-trial Spanish trigram permutation control: `Z = +15.53`, `0/5000`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break (`first_break: false`).** Daniel Bourdeau (23 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico/held.json`. The work in this folder was done without it.

**Same key as `martinez1876`** (catalogue 13041; 21 of 21 shared values). One key, one entry: the two folders belong together.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11636`, PDF pp. 210, 229, 233, via Memórica México.
- **Image conditions:** Crisp 220 DPI renders and zoomed crops of all three Veracruz telegraph forms; linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Key Recovery
- **System:** Pure reciprocal (involution) monoalphabetic letter substitution (`K(K(x)) = x`) across all 22 attested letters: `a<->c, b<->u, d<->d, e<->x, f<->i, g<->n, h<->h, j<->s, l<->z, m<->ñ, o<->v, p<->r, q<->q, t<->y`, with no word divisions inside cipher passages.
- **Independent corroboration:** Minister of War Mariano Escobedo's clear-text reply endorsed at the bottom of p. 229 (*"Puede ir [en] el vapor inglés mandando spre. una persona de secreto que lo observe"*) and the crossed-out draft reply on p. 233 (*"El Comisionado secreto de confianza que V. manda puede llevar las órdenes"*) independently confirm every operational detail of the deciphered messages regarding General Sóstenes Rocha's departure from Veracruz aboard the English steamer to Tampico and New Orleans.

## Clerk Slips & Transcription Doubts
- **L1 token 7 (`o`=`v` in `tomada[s]`):** Clerk slip for `j`=`s`.
- **L4 (`u`=`b` in `[q]ue`; `r c p p`=`parr` for `par[a la]`):** Telegraph/clerk slips in `otro [q]ue salga par[a la] Habana`.
- **L6 (`o p r v e`=`vrpox` before `persona`):** Garbled 5-letter span in `en mismo [vapor otra] persona` (matching Escobedo's clear endorsement *"en el vapor inglés ... una persona de secreto"*).
- **L7 (`p`=`r` in `e[n]`):** Clerk slip for `g`=`n` in `por si desembarca e[n] Tampico`.
- **L9 (`n`=`g` in `Ta[m]pico`):** Missing tilde on `ñ`=`m`.
- **L12 (`á` in `que á v g y f g b x?`):** Cipher `a`=`c` of `continúe`, given an acute accent by the receiving telegraph clerk who mistook it for the clear Spanish preposition *á*.

## Transcription doubts
- The eight words listed under "Clerk Slips & Transcription Doubts" - read: `tomada[s]`, `[q]ue`, `par[a la]`, `[vapor otra]`, `e[n]`, `Ta[m]pico`; checked: image, decode; the slips stand on the forms in the contributor's transcription; the review compared pp. 210 and 233 (all signs equal) and did not compare p. 229.
- **L12, the `á` before `v g y f g b x`** - read: cipher `a` = `c` of *continúe*; checked: image, decode; the receiving clerk gave it an accent, as if it were the clear word *á*.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 22 plaintext values in `key.tsv` evaluated on the 315 mapped tokens of `#13033`: real = `-9.1713`, null = `-9.8072 ± 0.0409` (max `-9.5659`), **`Z = +15.53`**, **`0/5000`** (`p < 0.00020`).

## Remaining gaps
- 8 words with a telegraph slip - blocker: workable; the reading supplies one letter in each; a second copy of the telegrams could settle them

## Escalation
- [x] siblings: the other telegrams of the same key and file are in this folder or in the folder named above.
- [x] clear-pages: the clear words on the same sheets fit the reading; no decipherment seen there.
- [x] known-keys: compared by script with every key.tsv of the project's Mexican folders (review, 28 December 2026).
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [ ] retry: the bracketed words, from the scan.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, PRs, and issues (no prior write-up).
- [x] Downloaded `SEDENA_AH_XI_481_4_11636.pdf` and recorded URL and SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`0.0%` unmarked diff, 308/315 units exact) and 5,000-trial Spanish trigram permutation control (`Z = +15.53`, `0/5000`).

## Open avenues
- Compare every bracketed word with the scan again, writing down the sign on the sheet before looking at the key.
- Look for a second copy of the messages (sender's book, Ministry copies) in the same series.
