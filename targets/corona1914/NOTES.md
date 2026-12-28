# corona1914: Two telegrams to General Ignacio M. Corona on the San Luis Potosí-Tampico railway, February 1914

Status: read in part. 20 of 30 cipher words are given by the key (66.7%).
Found by Tarruck Wheeler (issue #4761, 28 December 2026). Method: key recovered from ciphertext-only.
Catalogue: #12987.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [check](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/252, tomo I, PDF pp. 289-290; tomo II, PDF p. 15. The scans are linked, not copied.

| pages | from, to | date | signs | cipher words | not given by the key |
|---|---|---|---|---|---|
| [exp. 252, t. I, pp. 289-290](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_252_1.pdf#page=289) | Tamasopo to Cárdenas | 11 February 1914 | 72 | 23 | 8 |
| [exp. 252, t. II, p. 15](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_252_2.pdf#page=15) | Rascón to Cárdenas | 16 February 1914 | 30 | 7 | 2 |

The first telegram has General Corona as addressee at Cárdenas in the catalogue; the second names Cárdenas on the sheet.

## The key

The numbers run in the order of the alphabet, three times: single letters (1 to 23, with ch, ll and ñ), pairs and groups of letters (38 to 222), whole words (235 up). Every value in [key.tsv](key.tsv) stands in that order.

The whole words 235, 237, 238, 262, 263, 282 and 294 have no value in the key file. The words in brackets are guesses from the sense and the order. 237 seems to be *ata* before *que*, but *ataque* on p. 290 is 237 41 215, and 41 is *aq*.

## Test

The contributor made no test on shuffled numbers. 

## Words that differ from the key

- R03: 238 gives *{238}*, read *[atacaron]*
- R06: 237 gives *{237}*, read *[atacan]*
- R13: 110 1?? 86 178 gives *hi{1??}eron*, read *hi[ri]eron*
- R14: 263 gives *{263}*, read *[huyeron]*
- R15: 262 gives *{262}*, read *[heridos]*
- R18: 237 41 215 gives *{237}aque*, read *[ata]que*
- R21: 235 gives *{235}*, read *[artilleria]*
- R22: 282 gives *{282}*, read *[parque]*
- R27: 237 19 6 gives *{237}qe*, read *[ata]q[u]e*
- R29: 294 gives *{294}*, read *[tren]*

## What was checked

- The key was run over all 102 signs by script.
- All numbers of the three pages compared with the scans: no difference. The tunnel's number is 168, a crossed-out word, 111.
- Not searched: the printed literature, DECODE. No person has checked the images or the reading.

## Transcription doubts

- p. 289: the number after 110 is covered; only its first 1 is seen. *Hirieron* and the order want 199 (ri).

## Remaining gaps

- 235, 237, 238, 262, 263, 282, 294 - blocker: no-key-material; whole words; no key sheet is known and the number stands too seldom.
- hi[ri]eron - blocker: illegible; the number is covered on the scan.

## Escalation

- [x] siblings: the contributor looked through the file; what is in this key is here.
- [x] clear-pages: the contributor found no clear copy in the file.
- [x] known-keys: compared by script with the key files of the repository on 28 December 2026; none is the same.
- [x] print: one web search by the contributor; printed editions were not searched.
- [x] key-rebuild: every sign that has a sure value has it.
- [x] retry: the doubtful signs were looked at again on the scan in the review.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #4761, CC BY 4.0): the transcription, the key, the reading and the translation. Files and counts: the review (AI agent).
