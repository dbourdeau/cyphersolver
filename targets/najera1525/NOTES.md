# najera1525: the Abbot of Nájera to Charles V, Milan, passages in cipher of 1522, 1525 and 1526

Status: read in part. 397 of 409 words are read (97.1%). The letter of 5 July 1525, original and duplicate, is read; no earlier reading of its two passages was found. In that of 18 May 1526 nine letter groups are known by the sense only. The other two letters were already read.
By Carlos Ortega (coforfe) with Claude, issue #4985, 29 December 2026, CC BY 4.0. Method: key recovered based on adjacent plaintext.
Catalogue: 2876 is about other letters of the same writer (Real Academia de la Historia). None of them is read here.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [signs](transcription.txt) · [word by word](words.tsv) · [check](decode.py) · [the author's repository](https://github.com/coforfe/cartas-najera-1523)

## The letters

Fernando Marín, Abbot of Nájera, commissary of the imperial army in Lombardy. Biblioteca Nacional de España, MSS/20213/21. Only a few lines of each letter are in cipher.

| id | letter | date | signs | words | holes | read |
|---|---|---|---|---|---|---|
| 25c10o | [letter 10 of 1525](https://bnedigital.bne.es/bd/es/viewer?id=1202052e-ab4b-460b-8e92-66f3ccba9314) | 5 July 1525, Milan | 186 | 67 | 1 | 98.5% |
| 25c10d | [letter 10 of 1525, duplicate](https://bnedigital.bne.es/bd/es/viewer?id=1202052e-ab4b-460b-8e92-66f3ccba9314) | 5 July 1525, Milan | 183 | 66 | 1 | 98.5% |
| 26c09 | [letter 9 of 1526](https://bnedigital.bne.es/bd/es/viewer?id=ee5ce468-6b8e-4e9e-abe1-184871afdc3f) | 18 May 1526, Milan | 475 | 186 | 10 | 94.6% |
| 26c05 | [letter 5 of 1526](https://bnedigital.bne.es/bd/es/viewer?id=225f5bd9-f297-4998-bace-285e2422b85d) | 10 March 1526, Milan | 149 | 52 | 0 | 100.0% |
| 22c18 | [letter 18 of 1522](https://bnedigital.bne.es/bd/es/viewer?id=73eba83c-734c-4f05-bcdd-e4dbaa8ba2f9) | 29 April 1522, Milan | 79 | 38 | 0 | 100.0% |

- **5 July 1525.** Pascual de Gayangos (*Calendar of State Papers, Spain*, III-1, 1873, no. 124) summarises the letter, skips both passages, and notes a contemporary deciphering, which nobody here has seen. The duplicate is enciphered again with other signs and gives the same text. On the same day Caracciolo wrote from Venice that the Pope was not satisfied about Reggio and Rubiera (no. 125).
- **18 May 1526.** Deciphered at the time: the clear copy is in the Real Academia de la Historia, Salazar A-37, f. 277 (not seen). Gayangos (no. 428) had only that copy; the letter itself is the one in the Biblioteca Nacional. His summary and the Spanish words of his note 7 agree with the reading.
- **10 March 1526 and 29 April 1522.** Already read, by a slip of the 19th century and by a note of the time. The key gives the same text.

## The key

Signs for letters, several for the common ones; groups of two to four ordinary letters for words, in alphabetical order; a few signs and the Latin words *amplius*, *lacis*, *cotidie* for nothing.

**The alphabet was first published by Olga Kolosova** (*El lenguaje secreto de la diplomacia de Carlos V (1521-1527)*, Universitat de València, 2017, [hdl 10550/66216](http://hdl.handle.net/10550/66216), "cifra 3"), from letters of 1521-22. Carlos Ortega made the table again from letters of 1523 to 1526 with a decipherment of the time. 42 of the 45 signs that both have agree; the others are r or rr, s or ss, s or u. The copyist had seen that figure before. The list of words is not in the published thesis.

`key.tsv` has the values of his second table and three grades: *clear* (seen with a decipherment of the time), *source* (given by Gayangos) and *context*. A word with a group of the last grade is a hole here.

## Tests

By the author, on letters kept back, each forecast written down in its own commit first: 0.591 (bar 0.624) and 0.509 (bar 0.612), both missed; then, after similar signs were copied apart, 0.810 (bar 0.684) and 0.890 (bar 0.708), both passed. The hands of the last two were already in the training set. The figures were read in the review, not rerun.

In the review:

- The key was run over the 1072 signs of the five texts by script. The output is the author's, letter for letter.
- The first passage of 5 July 1525 was compared, original and duplicate, with the photograph in the author's repository by an AI agent: 163 signs and groups, no difference. The other passages were not compared.
- The statistical test of the repository (`_validate.py`, model es-golden-age-nospace) passes: the reading scores -1.952 per letter, the best key fitted to the shuffled signs -2.567, the best of 200 random keys -3.109.
- Print: Rodríguez Villa, *Italia desde la batalla de Pavía hasta el saco de Roma* (1885) prints letters of the abbot of 1525 and 1526, among them one of 8 July 1525. Searched by words in the scanned text: neither passage of 5 July, nor the text of 18 May 1526, is there.

## For catalogue 2876

The same key should open the twelve letters of the Academia listed there; nine of them are in print (Pacheco y de Leyva, 1919). Not tried: the letters are not online.

## Transcription doubts

- `7?` in 25c10d2 - read: a; checked: image (author), decode; the word is *pagada*, where the original has *pagado*
- *tods* (26c09) - read: no sign for the second *o*; checked: image (author), decode; the word is *todos*

## Remaining gaps

- nine words of 18 May 1526 (*parecer*, *fuerzas*, *contra*, *guerra*, *grandeza*, *su santidad*, *ni*, *breve*) and *quiera* of 5 July 1525 - blocker: no-key-material; these groups occur in no letter with a decipherment that has been seen; the clear copy of 18 May 1526 is in Madrid (Academia, Salazar A-37, f. 277), not online
- *todos* - blocker: no-key-material; a letter is missing on the sheet

## Escalation

- [x] siblings: the 22 letters of the abbot in the Biblioteca Nacional (author)
- [x] clear-pages: all decipherments kept with them used
- [x] known-keys: the alphabet of Kolosova agrees
- [x] print: Gayangos and Rodríguez Villa searched; Pacheco y de Leyva (1919) ends before 1525; Cadenas (1974) not seen
- [x] key-rebuild: nine letters of 1521-22 added for the list of words
- [x] retry: the doubtful groups were looked for in those nine letters

## Credit

Carlos Ortega (coforfe) with Claude: transcription, table, tests, reading and translation (CC BY 4.0). Olga Kolosova: the alphabet. The clerks of the Emperor: the decipherments. Images: Biblioteca Nacional de España, CC BY 4.0, linked, not copied.
