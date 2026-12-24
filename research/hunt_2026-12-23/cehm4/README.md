# cehm4: CEHM card lists read for cipher the cards do not mention

23 December 2026. Hosts www.cehm.org.mx and visor.cehm.org.mx only, one request at a time, at least 3 s apart, generic client name. No 403, 429 or bot check. Both hosts answer 404 for robots.txt. A few list pages timed out and were asked for again later.

Result after the second reading (`verified.json`): 1 ready, 28 held, 5 attached. Before it: 1 ready, 26 held, 7 attached. Second reading of catalogue 1465 and 11496 in `../mexico3/verified.json`.

## Routes

- Search: POST `https://www.cehm.org.mx/Buscador/Resultado` gives ids only. Card: `/Buscador/FichaBasica/<id>?Tipo=A`. The document type is searchable, so the list "telegrama m" crossed with a fondo's id list gives its telegrams without opening every card.
- Image: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/<shelfmark with / for .>/<shelfmark>.0001.jpg`. In CDLXXX.1 the path is `CDLXXX/<item>/CDLXXX.<item>.0001.jpg`.
- Search lists are full-text and noisy: the "XXI.1." list also holds cards of other fondos.

## What the cards hide

"Hidden" = cipher on the image and no word of cipher on the card.

| fondo | cards read | items opened | hidden |
|---|---|---|---|
| LXVIII-1 Pablo González | 610 of 4,678 (every tenth, plus chosen) | every twentieth item (123 first pages), the first pages of 23.3117-3177, and chosen items | 0 of 123 in the sample; 1 among the rest (23.3149.1) |
| DLXXIII Rubio Navarrete | 344 of 344 | about 215: all of 1.28, 1.29, 1.30, 1.32 and 2.41.1-41; 1.31.1-26 | about 10 (5%) |
| X-1 de la Barra | 137 of 3,098 (all of telegram type) | about 100 | 1 (2.100.1) |
| DCXXI Félix Díaz | 198 of 3,743 (the telegram series) | 48: 14 chosen, 34 by every fourth | 2 of the chosen, 0 of 34 in the sample |
| CMXV González Garza | 590 of 10,787 (489 telegrams) | 314 telegrams whose card is silent | 16 (5%); all in boxes 14-18, March-May 1911, where it is 16 of 149 (11%) |
| XXI Carranza | every tenth of 828 telegram hits in the noisy list | 26 | 0 |
| CDLXXX Carranza miscellany | 240 of 240 | the 10 clear telegram drafts among 1.25-1.41 | 0 |

First pages only, at sheet size, unless something showed; faint pencil forms were looked at again with contrast. A short coded word on a second page would be missed.
Every hidden telegram of CMXV has a period decipherment between the lines. Every CMXV telegram card read here that says "clave" was already in `research/latam_mexico/cehm_hits.json`.

## Finds

- **Ready:** LXVIII-1.23.3149.1, four telegrams signed Elías in dictionary code words.
- **Read here with a held or recovered key:** X-1.3.226.1 (key of `targets/mundic1912`); DCXXI.1.74.1 (key taken from the gloss on DCXXI.1.75.1).
- **Key material:** CMXV.25.2412.1, a fully glossed letter in "la clave del Presidente con Don Abraham" (Madero and Abraham González), about 45 values in `held.json`. DLXXIII.1.30.3-49, 2.41.14-41, 1.28.2-23, 1.32.2-41 and 1.32.41-41 give plain text or tables for open or known telegrams of catalogue 1468.
- **Attached:** five items to 1468. The second reader moved 2.41.23-41 (its own table) to `../cehm5/ready.json`, and solved XXI.39.4186.1-2 together with catalogue 10744 (`held.json`).
- **Too short for a record:** LXVIII-1.8.957.1-2, which opens now (404 in November): nine groups 75-40-78(76?)-67-66-78-63-44-75; no held key reads them.
- CMXV.26.2566.2-2, 26.2557.1, 26.2560.1-2 and 26.2568.1 are the known `targets/saltillo1912`.

Keys tried on the unread items: the 1913 Pablo González key and the other tables in `mexico/`, `mexico2/`, `mexico3/` and the Mexican targets, as far as the sign type fits.

## Left

- LXVIII-1: 4,068 cards not read. The sample says little is hidden there.
- DLXXIII: items outside the ranges above; 1.31.27-29 not seen; 1.30.20-23 and 1.31.30 have no document online.
- X-1, DCXXI: letters not opened; 111 DCXXI cards of the telegram search not read (nearly all letters).
- CMXV: about 480 telegram cards, mostly 1912-1920, not read; a one-in-ten sample of that series showed nothing hidden. Second pages in boxes 14-18 are the best place to continue.
- XXI: only the sample above. The id list was cut at 35,600.
