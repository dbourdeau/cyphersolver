# Two garbled code telegrams from Madrid to Manila, 10 June 1895 (AHN, ULTRAMAR,5339,Exp.49)

Status: no write-up (already read in 1895). The clear drafts and Manila's own decipherment are in the file. Added here: transcription, English, and the 32 code groups with their values.
Key state: partial (32 groups of a four-digit code book).

Archivo Histórico Nacional, Madrid, ULTRAMAR,5339,Exp.49, "Telegramas a Filipinas mal cifrados por desconocimiento del español". Images: [PARES 1542233](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/1542233) (40 views); linked, not copied.

[Transcription](transcription.txt) · [code groups](key.tsv) · [key output](decryption.txt) · [reading](reading.md) · [English](translation.md) · [order test](order_test/order_test.json)

Three telegrams of 1883 in the same book, with other numbers: [manila1883](manila1883/NOTES.md).

## What happened

On 10 June 1895 the Minister of Ultramar sent two telegrams to the Governor General of the Philippines, mostly in clear, with the telling words in four-digit groups. One asks how many Mexican pesos the treasuries hold. The other asks about the steam engine of the Manila Mint and whether its staff can assemble the new presses.

Manila deciphered them on 11 June and got nonsense in places: "existencia sesiones profundo" for *existencias pesos mejicanos*, "apalear" (to beat) for *aparatos*, "telegramas" for the end of *conocidas*. It asked for a repetition, which came on 12 June with new errors. On 24 June Governor General Ramón Blanco complained to the minister. He put the errors down mainly to foreign telegraph stations with no staff who knew Spanish. In August the ministry had the Madrid telegraph office copy the telegrams as sent, and on the 13th ordered the correct text to be sent to Manila.

## The cable errors

| Sent (Madrid copy) | Received | Repetition | Meant | Manila read |
|---|---|---|---|---|
| 6310 | 7310 | not repeated | pesos | sesiones |
| 5549 | 6549 | 5549 | mejicanos | profundo |
| 4594 | 7594 | 4594 | -idas | telegramas |
| 9049 | 9048 | 7049 | aparatos | apalear |
| 7251 | 7251 | 7255 | sean | sean |

## The code

- One four-digit group stands for a word, a syllable or an ending. *Conocidas* is 9920 4594, *indubitadas* contains 9421 7559 3114 (bi-ta-da).
- The book is in alphabetical order. It does not start at 0000: A begins near 8786, C passes 9920, *cuyas* is 3044, *vapor* 7941 and the full stop 8281.
- Test: the 15 whole words whose value does not depend on the order are in perfect alphabetical order around the circle (score 1.00; best of 100,000 shuffles 0.90). All 31 groups with a value, word parts included, are in order too, but some of those were split by us with the order in view. The order had been noticed by eye before the test was written, so the test measures chance, not prediction. [Protocol](order_test/PREREG.md), sealed before the run.
- No group is below 3044. From *conozca* (9920) to *cuyas* (3044) there are 3,124 numbers, against 1,134 from *actu-* to *conozca*. Part of the range below 3044 was probably unused or held something other than the word list. The two telegrams cannot settle it.
- The title and maker of the book are not known.

## Remaining gaps

- 4777 and 3723: Manila read *individualidad* and *enviados*; the draft needs *indu-*, the start of *indubitadas*. Both numbers are the same in every copy.
- 5654: Manila read *momentáneo* (all endings); the draft needs the start of *montar*. The alphabet supports Manila: 5654 stands before *moneda* (5659).
- The splits actu-al-es and aproximad-ado are ours.
- No other telegram in this code is known to us. The file has no enciphered text without its clear text. The repository's other Spanish number telegrams of the period (`diaz1886`, `diezgutierrez1878`, `campos1897`, `toreno1897`) use other systems.

## How it was done

Claude agents read the images in the PARES viewer and wrote the files, for Brice Dudout. One reading of the images, with the doubtful digits enlarged and compared across the two or three copies of each telegram. No person has checked it.

Two spots in the Madrid copy of 14266 are overwritten: 3044 (first digit) and 3114 (first digits). The Manila sheet has both clearly.
