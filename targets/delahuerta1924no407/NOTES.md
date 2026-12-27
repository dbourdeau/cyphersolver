# delahuerta1924no407: Adolfo de la Huerta to "Yuco", radio message no. 407, 5 March 1924

Status: read in part (Andrew Beling, with AI agents, 26 Dec 2026). 16 of 23 cipher words come straight from the key. The other seven each have one or two figures wrong, lost or hidden, and all are certain in context. No person has checked the transcription.

[Reading](reading.md) · [English](translation.md) · [output of the key](decryption.txt) · [key](key.tsv) · [word by word](words.tsv)

> Como [dije] a [usted] en [mensaje] anterior, debe [depositar] fondos a nombre del licenciado Rafael [Zubarán], [avisándole] a éste cuando haya verificado [operación].

> As I [told] [you] in an earlier [message], you must [deposit] funds in the name of the lawyer Rafael [Zubarán], and [let him know] when you have carried out the [operation].

([ ] = mended.)

## The document

- FAPECFT, Archivo Plutarco Elías Calles, El Colegio de México, MX CM_CFCE_0020_1739, [PDF p. 23](https://repositorio.colmex.mx/downloads/0c483n915?locale=es#page=23), last six lines, and p. 24, first two ([record](https://repositorio.colmex.mx/concern/archival_documents/cf95jg201?locale=es)). The scan is linked, not copied.
- Heading in clear: "Frontera Marzo 5 yuco. Núm 407." Close: "Saludolo Afectte. A dela Huerta."
- 126 number groups, two of them under paper patches. Typed at the government radio station at Torreón (F. L. Pineda), which took down the rebels' traffic for General Calles.
- On p. 24 a message of 6 March to Hegewisch in New Orleans asks him to get the same message to "Yuco del Rio": "02 48.68.etc.etc". The operator did not type it again. It bears the number 414, like another message to Hegewisch on p. 23.
- Not in the catalogue. Issue #3492 says that it had not been worked on.

## How the cipher works

Two figures stand for one letter. Four rows run through the 26-letter alphabet, each from its own first letter, so that a letter has up to four numbers:

| Numbers | First letter |
|---|---|
| 01-26 | B |
| 27-52 | T |
| 53-78 | X |
| 79-00 | Z |

One word: `05.48.69.37.94.18` = f-o-n-d-o-s, *fondos*. 48 is *o* in the second row, 94 is *o* in the fourth.

It is the common Mexican table of the period. [huerta1920](../huerta1920/NOTES.md) (T-G-U-Z) and [garciavigil1920](../garciavigil1920/NOTES.md) (F-G-U-P) have it with other first letters. *B-T-X-Z* spells nothing we recognise.

## How it was found

From the ciphertext alone, by a search over the four first letters, scored on four-letter groups of Spanish. Then all 26 × 26 × 26 × 26 = 456,976 settings were tried ([control.py](control.py), from the repository's own word list).

**Could it be an accident?** B-T-X-Z is the best of all settings at -4.78; the second best is -5.22. On 100 shuffled copies the best of all settings never gets above -5.91 (mean -6.28, sd 0.14). The repository's general test (`docs/_validate.py`) returns *underdetermined*. It lets every number take any letter, and with 57 different numbers in 123 such a free key can be fitted to anything. This key is not free: four first letters fix all 100 numbers.

## The mended words

| word | groups | the key gives | what is wrong |
|---|---|---|---|
| dije | 03 42 **66** 84 | dike | 66 for 65 |
| usted | 20 52 **754 85** | us?f | 754 is 75 *t* and an *e* (04 or 84) with a figure lost; 85 for 83 |
| mensaje | 68 60 **15** 74 34 09 38 | mepsaje | 15 for 13 |
| depositar | 37 84 15 48 52 08 99 34 **??** | deposita? | last group under a patch |
| Zubarán | 33 **10** 81 26 51 80 13 | zkbaran | 10 for 20 |
| avisándole | 34 29 64 **32** 80 13 03 70 11 84 | aviyandole | 32 for 52 |
| operación | 14 49 60 17 80 02 88 **??** 93 | operaci?n | eighth group under a patch |

Each visible error is one figure wrong or one figure lost.

## What was happening

**The writer.** Adolfo de la Huerta led the revolt that began in December 1923 against President Obregón and his chosen successor, Calles. By March 1924 his supreme command was at Frontera, Tabasco (Plasencia de la Parra 1998, [p. 240](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/353_04_05_RebelionSureste.pdf#page=19)). He left it on 10 March, five days after this message ([p. 255](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/353_04_05_RebelionSureste.pdf#page=34)).

**The money.** Rafael Zubarán Capmany was high commissioner for the interior in the rebel cabinet ([p. 45](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/353_04_02_RebelionOriente.pdf#page=26)). He is also linked with the search for arms. He held concessions for chicle and timber in Quintana Roo and knew the growers there, who helped to run arms in from British Honduras; in April 1924 the press named him in a report of arms coming, it seemed, from England ([p. 250](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/353_04_05_RebelionSureste.pdf#page=29), with n. 72). Plasencia found that the rebels had some success in getting arms only in England, directly or through Belize (same page). The message does not say what the funds were for. That they were for arms is our guess.

**"Yuco".** Not identified. No. 472, on the same page, is addressed to Froylán Manjarrez "cuidado yuco", in care of Yuco. Manjarrez was getting arms in Cuba in these weeks ([p. 250](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/353_04_05_RebelionSureste.pdf#page=29), with n. 71), and no. 422 of 6 March is for him at Havana ([hegewisch1924](../hegewisch1924/NOTES.md)). Yuco was therefore probably in Cuba too; that is our inference. "Fondos Yuco" stands in a message of 26 February in [hegewisch1924](../hegewisch1924/NOTES.md), followed by a mended word read there as *Heredia*.

Book: Enrique Plasencia de la Parra, *Personajes y escenarios de la rebelión delahuertista, 1923-1924* (UNAM and Porrúa, 1998; [open edition, 2018](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/rebelion_delahuertista.html)). It does not mention this message in the chapters opened (the east, the south-east, the epilogue).

## What was checked

A second AI agent copied the message from the image before it saw the first copy or the reading ([transcription_second.txt](transcription_second.txt)). 125 of 126 groups agreed, the two hidden ones included. The other was looked at again and changed to the second copy's figure. The same agent then tested the key and the words. The first copy was hashed before the solver ran, but the hash was not published.

## Transcription doubts

- 5th copied line, last group - read: 29; first figure damaged, 89 or 39 possible; 29 gives the *v* of *avisándole*, 89 would give *j*; checked: image, decode, independent transcription. The word is counted as mended in any case.
- p. 24, first line, last group - read: 88; 68 possible under the ruled line; 88 gives the *i* of *operación*; checked: image, decode, independent transcription. The word is counted as mended in any case.
- 754 - read: 754; three figures, plain; 75 gives the *t* of *usted*; checked: image, decode, independent transcription.
- An 8 struck out at the end of the 2nd line of groups - read: not part of the text; the sentence runs on without it; checked: image, decode, independent transcription.

## Remaining gaps

- **Two groups under paper patches** (the *r* of *depositar*, the *o* of *operación*) - blocker: needs-physical-access; the sheet itself, or another copy.
- **The five words with a wrong or lost figure** - blocker: needs-physical-access; the errors are typed plainly in the Torreón copy. The sender's draft or the copy sent through Hegewisch would settle them. None is known online.

## Escalation

- [x] siblings: every message on PDF pp. 22-24 looked at. No. 466 (catalogue 11466) is also in figures: this key gives no Spanish there, nor on no. 20 of 28 February (MX CM_CFCE_0020_0810, p. 45, catalogue 11464), where no setting of the four rows does. No. 477 is in [delahuerta1924no477](../delahuerta1924no477/NOTES.md).
- [x] clear-pages: no decipherment on pp. 22-24.
- [x] known-keys: the tables of huerta1920 and garciavigil1920 are two of the 456,976 settings tried; delahuerta1924no134 has another kind of table.
- [x] print: Plasencia 1998 (three chapters) and web searches; no text of this message. Taracena 1960 and Monroy Durán 1924 were not seen.
- [x] key-rebuild: all settings of the four rows tried.
- [x] retry: second copy from the image; the one difference settled on an enlargement.
