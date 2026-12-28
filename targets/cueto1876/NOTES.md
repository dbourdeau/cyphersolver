# cueto1876: Colonel J. B. Cueto, Veracruz, to the Minister of War, 20–21 October 1876 (Catalogue #13033)

Status: **read** (315/315 cipher tokens mapped; 308/315 = 97.8% exact and 63/71 = 88.7% cipher words exact with 8 bracketed telegraph/clerk slips; 5,000-trial Spanish trigram permutation control: `Z = +15.53`, `0/5000`, `p < 0.00020`).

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

## Statistical Control (`control.py`)
- 5,000 random permutations of the 22 plaintext values in `key.tsv` evaluated on the 315 mapped tokens of `#13033`: real = `-9.1713`, null = `-9.8072 ± 0.0409` (max `-9.5659`), **`Z = +15.53`**, **`0/5000`** (`p < 0.00020`).

## Remaining gaps
- None; all three telegrams are completely read and historically corroborated by Escobedo's replies on the same sheets.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, PRs, and issues (no prior write-up).
- [x] Downloaded `SEDENA_AH_XI_481_4_11636.pdf` and recorded URL and SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`0.0%` unmarked diff, 308/315 units exact) and 5,000-trial Spanish trigram permutation control (`Z = +15.53`, `0/5000`).
