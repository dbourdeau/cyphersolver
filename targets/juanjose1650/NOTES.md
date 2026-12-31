# juanjose1650: Don Juan José de Austria, 27 May 1650, and Luis Méndez de Haro, 12 December 1653

Status: already solved. Both letters were deciphered at the time; new here are the key and the full text.
Found by Carlos Ortega (coforfe), with Claude (issues #5629 and #5654, 31 December 2026), CC BY 4.0. Method: key recovered based on adjacent plaintext (1650); read with known key (1653).
Catalogue: none. Lead 12933 (the file of Luis de Haro, found by Brice Dudout) stays open for its other 35 letters.

[Signs](transcription.txt) · [second and third originals](transcription_copies.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [decipherments of the time](period_text.txt) · [Spanish](reading.md) · [English](translation.md) · [the other letters of the file](letters_1652-1653.md)

## The two letters

| Text | Where | Signs | Cipher words | Read |
|---|---|---|---|---|
| letter7 | Madrid, BNE, MSS/20212/37, letter 7, [images 17-19](https://bnedigital.bne.es/bd/es/viewer?id=df2dc64c-53ea-4709-9d32-b21bcf776ea8&page=17) | 287 | 111 | 107 (96.4%) |
| haro1653 | Toledo, AHNOB, OSUNA,CT.17,D.1(1-36), [PARES 3939370](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3939370), images 128-129 | 539 | 203 | 199 (98.0%) |

- **1650.** Don Juan José, son of Philip IV, writes from the fleet before Porto Longone (Elba) to a "V.E." who is not named. The letter was received on 26 June. A secretary wrote the decipherment between the lines.
- **1653.** Luis Méndez de Haro, minister of Philip IV, writes to the Duke of Infantado, viceroy of Sicily. The letter went out in three originals (images 128-129, 130-131, 132-133), each enciphered for itself. The first is counted. The decipherment of the time is a loose sheet, image 134.

## The key

123 signs in the four copies. Written syllables keep the vowel and change the consonant: *sa* = pa, *xo* = to. With the vowel first they are read backwards: *at* = la, *er* = de. Numbers stand in rows of five for a, e, i, o, u: 50 b, 60 c, 70 h, 80 y, 90 r. Low numbers and single letters are letters. Numbers from 122 on are words in the order of their first letters: 122 armada, 140 bajeles, 151 Cataluña, 213 galera, 285 quanto.

- The table of 1650 was made from the second page and saved before the first page was copied. On the 44 signs of the first page it gives 80 of 88 letters (0.909); the best of 1,000 shuffled tables gives 0.500.
- That table, unchanged, gives a value to 87.96% of the signs of 1653 and 83.6% of the letters of the old decipherment. With the added values it is 96.6%, 96.5% and 97.1% for the three originals. The best of 1,000 shuffled tables scores -2.68 as Spanish, the table -2.10.
- The author saved the prediction, the copy and the old decipherment of 1653 in that order, but one to two minutes apart (13:30, 13:32, 13:33). That is weak proof that the copy was made without the sheet.
- Compared by script with every key table in `targets/`: at most 5 of 19 common signs agree (`albornoz1646`). It is the same kind of table, not the same key.

## Where the cipher and the old decipherments differ

- 1650: the cipher has *defensa* and *dinero*; the secretary wrote *forma* and *dineros*.
- 1653: all three originals say that the galleys must be in Catalonia *a fin de marzo* (at the end of March). The old sheet has *a principios de Marzo* (at the beginning) and does not name Catalonia there.
- 1653: *convenía* and *ocasiones de su servicio* in the cipher; *conuiene* and *ordenes de su seruicio* on the sheet. In the last place the second original has the sign 259, so 259 = ocasión is inferred.

## Transcription doubts

- Each copy was made once, by an AI model that knew the table or saw the old text. It is not blind.
- *s* and 5 are drawn alike, so *so* (po) and 50 (ba) can be told apart only by the sense. They carry ~ in the copy. In 128.10 the author's copy has *so*; the word is *inbadir*, so 50 stands here.
- Corrections by the author, all applied: 128.1 no. 5 to 22^; 128.12 nos. 9-10 to 208; 128.16 no. 15 from 169 to 189; 129.4 no. 17 to xi^7; 129.6 no. 8 and 131.3 no. 15 from um to am. Each has the support of another original.
- 1650: 30 stands where the o of *Piombin* is wanted; *vibas* is written 51 50 4 (be-ba-a), and the 51 is overwritten; the 1 of *pertrechos* may be a badly written 7.
- 1653: the s of *galeras* is missing; *apariencias* is written with the sign for po; *aquartelando* has one doubtful sign too many, added between the lines.

## Remaining gaps

| Gap | Blocker | Detail |
|---|---|---|
| 208 (1653) | open-codes | One word, the same in the three originals: "la nueba 208 que se va aquartelando en Rosellón". The old sheet leaves it out. More letters of the file could show it. |
| 78 and uz with a crossed sign (1650, line 18.12) | open-codes | Between *armada* and *[j]unto*. The secretary wrote nothing for them, so they are not counted as a word; counted as one, the letter has 107 of 112 words (95.5%). |
| 35 other letters of the Haro file | not-attempted | Lead 12933; see letters_1652-1653.md. |

## Escalation

- Siblings: the first letter gave the key of the second; the other 35 are listed in letters_1652-1653.md.
- Clear pages: both decipherments of the time are used.
- Known keys: compared with all key tables of this repository; none fits.
- Print: one web search for each letter found no edition and no key. Not checked: the printed letters of Don Juan José; R. Valladares, *Epistolario político de don Luis de Haro*.

## Not checked

The images (both archives refused a script; the review did not open the viewers). DECODE's and Tomokiyo's lists for these two letters. The day of the letter of 1653 ("12") is read with some doubt.
