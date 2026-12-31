# pacheco1879: General Carlos Pacheco, Cuernavaca, to the Minister of War, January to July 1879

Status: already known in clear. The clear texts of 1879 are in the same file. New here: the key, which is not in the file, and a test of it on a held-out
telegram. No person has checked the images or the readings.

30 December 2026: t1, t2, t3 and t4 set to read by the rule of issue #4889 (words given by a clear copy of the same message count). t3 (27 of 29) is read by the short-text floor: 2 holes under 40 words.

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/11800, on Memórica México
([PDF](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11800.pdf), 101 pages). Licence on the
record: « Uso educativo no comercial ». The scans are linked, not copied.

| Text | Cipher | Clear text of 1879 | Numbers | Cipher words | Given without a slip | With the clear text |
|---|---|---|---|---|---|---|
| [22 January](texts/reading_t1.md) ([English](texts/translation_t1.md)) | p. 43 (f. 36) | p. 44 (f. 37) | 83 | 16 | 15 | 16 |
| [31 January](texts/reading_t2.md) ([English](texts/translation_t2.md)) | p. 51 (f. 43) | p. 52 (f. 44) | 76 | 12 | 11 | 12 |
| [30 June](texts/reading_t3.md) ([English](texts/translation_t3.md)) | p. 65-66 (f. 56-57) | p. 67 (f. 58) | 151 | 29 | 26 | 27 |
| [1 July](texts/reading_t4.md) ([English](texts/translation_t4.md)) | p. 71 (f. 62) | p. 73 (f. 63) | 112 | 16 | 14 | 16 |

**Recount of 30 December 2026.** A word that stands in a clear copy of the same message counts as read (Daniel Bourdeau, issue #4889). The four clear texts were opened again and the seven open words looked up in them ([table](clear_words_2026-12-30.tsv)).
Five stand there between the same neighbours: *valer*, *con*, *mañana*, *hombres*, *infantería*. Two stay holes, both on 30 June: for *fuerzas* the clear text has *fuerza*, and for *cierto esto* it has *sea esto cierto*.
So 71 of 73 cipher words are read, 66 of them by the numbers alone. With the fifth telegram, below, it is 76 of 78, and 70 by the numbers alone. The key was taken from these clear texts, so the higher count says that the text is known; it does not test the key.

## A fifth telegram, 3 April 1879

From issue #4986 (tox5tox5 with Claude, CC BY 4.0, 29 December 2026), another file. [Reading](reading_pairs.md) · [English](translation_pairs.md) · [numbers](transcription_pairs.txt) · [word by word](words_pairs.tsv) · [check](decode_pairs.py)

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11869 p. 36](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11869.pdf#page=36) | Gen. C. Pacheco | Cuernavaca, 1879-04-03 | 11869 p. 37 | 38 | 5 | 4 | 1 | 0 |

Pacheco asks whether General Carbó is dead, "by a rising of the Eighth or in consequence of the duel". The key, unchanged, gives four of the five words whole. In *pronunciamiento* it gives *pronuncia?iento*; the clear copy settles it. Not compared with the scan in the review.

## Key

Each letter has three numbers, 30 apart. The table is three rows of ten, and each row starts at the figure 3:

| Numbers | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10-19, 40-49, 70-79 | a | b | c | d | e | f | g | h | i | j |
| 20-29, 50-59, 80-89 | (k) | l | ll | m | n | ñ | o | p | q | r |
| 30-39, 60-69, 90-99 | s | t | u | v | x | y | z | | | |

[key.tsv](key.tsv) holds the 57 numbers attested in the telegrams. The table also predicts the numbers that do not occur; `k` is only a guess from its place, and
nothing is known of 30-32, 60-62 and 90-92. The pattern was seen after the test and is not a preregistered result. 28 stands for *ñ* in *mañana*, but also for *n* in *orden* and *cuarenta*.

## Test

The key was taken by program from three telegrams, frozen, and applied once to the telegram of 30 June. 134 of its 151 numbers match the clear text (0.887); the best of 2,000
shuffled keys gives 0.258. The bar, fixed before, was 0.85 and 0.30 above the best control. The two numbers without a value (42, 97) count as errors.

Limits of the blinding. The one who wrote the protocol and ran the test had seen the image of the held-out clear text before the key was built. The key took no value by hand:
it is the output of [the program](verification/scripts/pacheco.py), hashed first. The hashes were kept locally, with no outside time stamp.

Most of the 17 numbers that do not match come from the clear text, which shortens the telegram: see below.

## Where the clear text of 1879 differs from the cipher

- **30 June.** The cipher has *fuerzas para que estén sobre él mañana y lo persigan*; the clear text has *fuerza sobre él mañana y los persigan*.
  The cipher ends *a las que yo mando*, the clear text *á los que yo mande*. The cipher has *cierto esto*, the clear text *sea esto cierto*.
- **30 June, a name.** The cipher gives *Carreon* on 30 June and on 1 July. The clear text of 30 June has *Carrion*, that of 1 July *Carreon*.
- **1 July.** *y uno* in the cipher form for *y una*.

## Other telegrams

The key was tried by program on 2,119 transcriptions in the repository made mostly of two-figure numbers, among them those of files 9919, 9922 and 9923 (trevino1878, charles1878).
None gives Spanish. DLI.34.6603.1, sent by Porfirio Díaz from Cuernavaca on 17 March 1901 with numbers 10 to 99, does not either.

## Transcription doubts

- Two copies by two agents: 415 of 423 numbers agree (the count includes the date 27, sent in clear). The other 8 were settled on the image, without key: T1 41, 73, 43, 89, 84; T4 47, 41, 93.
- `47` or `41`, 1 July, *infantería* - read: 47; checked: image, second reader, decode; 41 (i) would be right
- `25`, 31 January, last line - read: 25, written over another number; checked: image, second reader, decode; *con* wants 29
- `19` or `18`, 30 June, *fuerzas* - read: 19, written over another number; checked: image, second reader, decode; 18 (f) would be right
- `42` or `43`, 30 June, *mañana* - read: 42; checked: image, second reader, decode; 43 (a) would be right
- The copies were made from screen captures 400 to 490 pixels wide per page, not from the full scan.
- Clear texts: two copies by two other agents. They differ in one word, *por la* or *por lo* (30 June), and in *Us.* or *Ud.*; no key value depends on either.

## Remaining gaps

- *esto, fuerzas* (30 June) - blocker: illegible; one wrong or doubtful number each, and the clear text has another wording there. The full scan may settle *fuerzas* (19 or 18)

## Escalation

- [x] siblings: the four cipher telegrams of the file were used, three for the key and one for the test
- [x] clear-pages: all four clear texts are in the file and were copied twice
- [x] known-keys: 1,046 key tables in the repository compared by program, none agrees; the best has 9 values of 24 in common
- [ ] print: one web search, nothing. DECODE, Cryptiana, HCPortal and the printed Archivo del General Porfirio Díaz were not searched

## One more telegram (issue #5408, Tarruck Wheeler (github.com/Tarrucks))

The published key gives it.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11678 p. 283](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11678.pdf#page=283) | Carlos Pacheco | Cuernavaca, 1879-09-01 | p. 284 | 76 | 14 | 10 | 4 | 0 |

Together: 76 numbers, 14 cipher words, 10 from the key, 4 more from the clear copies, 0 not settled.

Files: [reading](reading_11678.md) · [English](translation_11678.md) · [word by word](words_11678.tsv) · [check](decode_11678.py)

Words with a slip (the word, and in brackets what the key gives):

- 11678 p. 283: *registrara* (rngistrara), *encuentro* (epcuentro), *papeles* (p?peles), *continuar* (contin?ar)

Checks:

- The key was run over all the signs by script (decode_11678.py --check): the counts are in the table.
- The other sheets were not compared with the scans in the review.
- No person has checked the images or the texts.
- A short web search on 30 December 2026 found no print of these telegrams. The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

Credit: Tarruck Wheeler (github.com/Tarrucks), with Claude (Anthropic) (issue #5408): the find, the copies and the readings.

## One more telegram, 22 February 1879 (issue #5578)

Added on 31 December 2026 from issue #5578 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_9925.md) · [English](translation_9925.md) · [numbers](transcription_9925.txt) · [word by word](words_9925.tsv) · [check](decode_9925.py) · [new cells](key_9925.tsv)

It speaks of the same colonel as the telegram of 31 January 1879. One cell is new: 46 d.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [9925 p. 40](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9925.pdf#page=40) | Carlos Pacheco | Cuernavaca, 1879-02-22 | p. 41 | 40 | 6 | 4 | 2 | 0 |

Together: 40 numbers, 6 cipher words, 4 from the key, 2 more from the clear copies, 0 not settled.

Words with a slip (the word, and in brackets what the key gives):

- 9925 p. 40: *Donaciano* (dnnacilno), *González* (eonzalez)

Checks:

- The key was run over all the signs by script (decode_9925.py --check): the counts are in the table.
- Compared with the scan in the review by an AI agent: 9925 p. 40: all 40 numbers and the clear copy.
- No person has checked the images or the texts.
- The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

Credit: tox5tox5, with Claude (Anthropic) (issue #5578): the find, the copies and the readings.
