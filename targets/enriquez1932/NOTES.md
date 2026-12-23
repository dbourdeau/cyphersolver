# enriquez1932: R. E. Enríquez, Tapachula, to General Calles, 30 December 1932

Status: read in part. 5 of 8 cipher words are sure (62.5%); three are probable and count as holes.

FAPECFT, Archivo Fernando Torreblanca, Fondo Plutarco Elías Calles, inv. 567 (5), fol. 555 (catalogue 11830). [Scan, UNM item 8189, p. 75](https://econtent.unm.edu/digital/api/collection/fapecft/id/8189/download#page=75). Linked, not copied (rights with FAPECFT, scans under CC BY-NC-ND 4.0). [Spanish](reading.md) · [English](translation.md)

## Key
Rebuilt from the same sender's telegram of 30 April 1932, which survives in cipher (Colmex MX CM_CFCE_0020_0560_9, [PDF p. 112](https://repositorio.colmex.mx/downloads/c821gn891?locale=es#page=112)) and in clear (MX CM_CFCE_0020_2298, [PDF p. 43](https://repositorio.colmex.mx/downloads/fq977z896?locale=es#page=43), headed "DECIFRADO"). Number (15), word count (13) and time (18.15) match. The cipher sheet also has a "17." that the clear copy lacks. Enríquez signs it as constitutional governor of the state.

The two line up one for one, 35 signs to 35 letters, when CH is one sign ([pair-april.tsv](pair-april.tsv)). Every repeated sign keeps its value except U, which stands for X and for J. U is not in the December telegram.

The April key gives 37 of the 41 letters, and one more (E) with a value that does not fit. H, T and D do not occur in April. Their values come from the sense, so they are not in [key.tsv](key.tsv).

## Transcription doubts
- `E` (XEXWH, 2nd) - read: E; checked: image, decode, transcription; E is D in April, and *salgo* needs S
- `H` (XEXWH, 5th) - read: H; checked: image, decode, transcription; April writes plain G as N
- `U` (BRUKL in April) - read: U; checked: image, decode, transcription; the clear copy has J

The typing is clear on both sheets. A GPT model given only the typed lines read all 41 letters of December as here, and 35 of the 36 letters of April ([its reading](verification/blind-reader.txt)). The other was K in BRUKL, read X with K as its second choice. K fits the clear copy.

## Limits
- 41 letters and one line. H, T and D occur once each, so nothing else tests their values.
- *Salgo* departs from April in two of its five letters. It rests on the April telegram, where Enríquez writes *salgo esa ... saludarlo*.
- `docs/_validate.py` calls the text too short to test.
- No person has checked the reading.

## Remaining gaps
- *salgo* - blocker: no-key-material; E does not fit and H is not in the April key
- *y* - blocker: no-key-material; T is not in the April key
- *recibir* - blocker: no-key-material; D is not in the April key

## Escalation
- [x] siblings - the April telegram of the same sender; no third one in this key was found
- [x] clear-pages - only the close and the signature are in clear
- [x] known-keys - no key sheet for Enríquez is known
- [x] print - no edition or decipherment found on 23 Dec 2026
- [x] key-rebuild - 16 signs placed from the April pair
- [x] retry - second reading by another model, 41 of 41 letters the same
