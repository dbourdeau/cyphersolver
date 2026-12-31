# mendoza1581: Pedro de Mendoza to Philip II, Genoa, three letters of 1581

Status: **read** (1,594 of 1,641 cipher words, 97.1%)
Key state: known (Cp.30), with six values added; one code open

Catalogue 754, three of its 58 items. Simancas, Archivo General, Estado, legajo 1414:

| No. | Date | PARES | Signs | Cipher words | Read | |
|---|---|---|---:|---:|---:|---|
| 4 | 7 January 1581 | [3549587](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3549587) | 778 | 418 | 405 (96.9%) | deciphered at the time (no. 7) |
| 54 | 29 April 1581 | [3550149](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550149) | 614 | 317 | 314 (99.1%) | deciphered at the time (no. 55, margin) |
| 93 | 4 August 1581 | [3550453](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550453) | 1,738 | 906 | 875 (96.6%) | no decipherment found |

Pedro de Mendoza was the king's ambassador in Genoa. Method: read with known key.

## What the letters say

- **No. 4.** An agent of Alençon tries to raise money in Genoa on jewels, with sureties in Lyon and Venice. He says that Alençon means to visit Saluzzo in disguise and wants war, and that the king his brother holds him back. One of the two men he approached told Mendoza everything.
- **No. 54.** Vimioso's promise that Dom António was safe and coming to France with jewels has proved false, and people now clear themselves by speaking ill of him. A man of the Grand Duke of Tuscany inspected the city and coast for three days before the Signoria knew. Mendoza thinks it dangerous that the Signoria is undoing the criminal Rota.
- **No. 93.** The Republic has banished Nicolò Fabiano, the king's postmaster in Genoa. Mendoza protests, and two hours after he has spoken to the Senate the banishment is lifted. He asks that the king's despatches go only through the king's postmaster.

## The key

Philip II's cipher Cp.30, after Devos and Tomokiyo. `key.tsv` is `targets/genova1580/key.tsv` by Brice Dudout, values unchanged. `key-additions.tsv` has the six values added here:

- `.7` *ch*: mucho, dicho, hecho and others.
- `30` underlined *bl*: hablado, habla, hablarme. It follows the other underlined numbers (31, 33, 34, 35).
- `60*` *república*, `88*` *señoría*. The decipherments of the time have both words. The numbers fit the alphabetical order found in `farnese1580` (58 remedio, 60 república, 70 rey; 87 señor, 88 señoría, 89 servicio).
- `8*` and `3*`, a figure under the bar, are the figures 8 and 3. The decipherment of no. 54 confirms both.

Without them the counts are 397 of 418 (95.0%), 307 of 317 (96.8%) and 850 of 906 (93.8%).

**For genova1580:** `88*` stands there too, at p2_05, "queda aduertida de mi esta [88*]", and is the open code of that letter. *Señoría* fits it. That folder is not changed here.

`107*`, in no. 93, stays open. Genoa granted to 107 the right to keep its post to Rome in the city. 108 is *su Magestad* and 109 *su alteza*, so *su santidad* would fit.

## Transcription

Two AI readers copied every line from the PARES images without the key or the text. A third read 73 of the 189 lines, chosen because the first two differed there or the text did not read. The sign two readers share is taken, else the first reader's. The result was frozen before the counts and was not edited afterwards:

- `transcription_004.txt` SHA-256 b83e687edf967a7844201dae20b60f0835e48f937b1c2eacd08739319c7387c5
- `transcription_054.txt` SHA-256 07cf74fed7ef2147a4e60e7f7888335d43ba0e3475c5fe45b12319bddbfa4794
- `transcription_093.txt` SHA-256 4cd6fcd4b4f695dde35aeb9a91ed64a3dcc8b55bc62dd00c904099b01fff11fb

The hashes were made locally, with no outside time stamp. Gemini 4 Neon then reviewed the work against the images. It read twelve signs before it opened the transcription and agreed at eleven. No person has compared the transcription with the images.

## Count

`python decode.py count` checks that `words_NNN.txt` is exactly the output of the key, that `reading_NNN.md` has the same words, and prints the counts. A word is read only when the key gives every letter of it from the frozen signs. The code for *Vuestra Magestad* counts as two words. Clear text is not counted.

47 words are holes. 21 of them (4 in no. 4, 17 in no. 93) read with the sign of another blind reader; they still count as holes.

59 of the words counted as read hold a sign on which the readers differ (12 in no. 4, 4 in no. 54, 43 in no. 93). The merge rule settled these signs without the text. If they are all taken as doubtful, 1,535 of 1,641 words are left (93.5%): 393 of 418, 310 of 317 and 832 of 906.

## The decipherments of the time

They were opened after the readings of nos. 4 and 54 had been made.

- [No. 7](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3549613) is a clear copy of no. 4, headed *descifrada*. It agrees apart from spelling and gives the word supplied here at every hole (*agora* for *ahora*). It showed one more hole, *de los* read as *dellos*.
- [No. 55](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550155) is a second enciphered copy of no. 54, with the decipherment in the margin. The PARES notice does not mention the decipherment. It differs in two small words, *sea* for *sean* and *en que* for *de que*, and gives the word supplied at every hole.
- For no. 93 none was found on its eight images or in nos. 90 to 94. Its cover calls it a duplicate; the original is not identified. [No. 94](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550792) is the enclosure it announces, a letter of Gian Andrea Doria to the Republic, Torriglia, 2 August 1581, in clear Italian, on the ban on Nicolò Fabiano.

The clerks' texts are not transcribed here.

## Prior publication

Google Books was searched on 30 December 2026 for phrases and names of the three letters; no edition was found. Carnicer and Marcos, *Espías de Felipe II* (2005), tell the story of Fabiano's banishment and return. Only search extracts of the book were seen, so whether it uses no. 93 is not known.

## Transcription doubts

- 20 signs of no. 4, 4 of no. 54 and 69 of no. 93 where the blind readers differ, each with every reader's sign in `doubts_NNN.tsv` - read: the sign two readers share, else the first reader's; checked: image (two or three blind readers), decode
- the mark after *t*, a cross or a stroke, in no. 93 - read: by the same rule; checked: image, decode; it makes no hole
- g and q in no. 93 (agil for aquí, gilsimos for quisimos) - read: g, by the same rule; checked: image, decode; the words are holes

## Remaining gaps

- 21 words that read only with the sign of another blind reader - blocker: needs-physical-access; a sharper image would settle the shapes. The Gemini review sees the cross that makes *vandido* in no. 93
- 25 words where the signs give another letter than the word needs - blocker: illegible; slips of the encipherer or of the copy, the words are clear from the sentence
- the code 107 in no. 93 - blocker: open-codes; it stands once

## Escalation

- [x] siblings: genova1580, farnese1580 and idiaquez1577 were consulted for the key. No. 8 is the text of no. 4 enciphered again with other signs. PARES has about 20 more letters of Mendoza in cipher in legajo 1414, not tried here.
- [x] clear-pages: nos. 7, 55 and 90 to 94 were opened.
- [x] known-keys: Cp.30 settles the letters.
- [x] print: Google Books, no edition found.
- [x] key-rebuild: the added values are in key-additions.tsv.
- [x] retry: a third blind reader on 73 lines, and the Gemini review.

## Credit

Andrew Aymeloglu, with Claude Opus 5.6: transcription, use of the key, added values, reading and translation ([aaymeloglu/unsolved-ciphers](https://github.com/aaymeloglu/unsolved-ciphers/tree/main/mendoza-1581), CC0). The table: J. P. Devos and S. Tomokiyo (Cryptiana). `key.tsv`: Brice Dudout (genova1580). Review: Gemini 4 Neon.
