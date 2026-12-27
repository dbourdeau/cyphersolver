# French legation, Peking 1900: is the "admiral system" Sittler's dictionary of 1879 with its tables renumbered? No.

Status: tested, negative. No values, no reading.

**Credit.** George Lasry, The WWI Cipher Repository: transcriptions, the seven systems and every value used here ([French diplomatic code, Peking 1900](https://www.ww1ciphers.com/code/french-diplomatic-1900)). The Belgian legation's book J was found to be Sittler's *Dictionnaire abréviatif chiffré*, 4th edition, 1879 (PR #4045; two telegrams read with it in PR #4260). Sittler lets its users number the tables as they agree among themselves, so we asked whether another book from Peking is Sittler with the tables renumbered.

## Test
George Lasry's admiral system is a book of its own, with numbers from 0000 to 9999. Five of its seven values are single words: 2071 and 6964 *et*, 2447 *détachement*, 5356 *français*, 6464 *russe*, 9108 *anglais*. If the book were Sittler with the tables renumbered, the last two figures would be Sittler's line, whatever the table. The predicted lines and the criterion (at least 3 of 5 words on their line) were hashed before any line of the book was read.

| word | predicted line | line in Sittler 1879 |
|---|---|---|
| et | 71 or 64 | 33 (*Et*); *Et vos* is 64, one of about fifteen *Et* + word entries |
| détachement | 47 | 62 (*Détacher, détachement*) |
| français | 56 | 24 |
| russe | 64 | 35 |
| anglais | 08 | 20 |

One weak agreement in five: **negative.** Systems 1, A and B do not fall on Sittler's lines either (for example *français* 1981 and 5409, *anglais* 1727, *détachement* 6046, 1302 and 4048).

A structure check on the same values points the same way, but it is only descriptive. No French system (1, A, B, C, Tokyo) shows alphabetical order within its hundreds or thousands, and no two systems share a constant offset. This fits George Lasry's description of the systems as independent two-part codes.

## Source
Sittler, *Dictionnaire abréviatif chiffré*, 4th ed., 1879, Google Books lFZ9RQuvWCMC; read from the OCR layer, where the printed line numbers stand next to the words. The lines were read by an AI agent, not checked by a person on the page images.
