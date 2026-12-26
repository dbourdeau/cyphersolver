# ogazon1877: the word code of the Mexican War Ministry, 1877-1879, and three telegrams (catalogue 11497, 11498, 11484 p. 36)

Status: in progress. Decoded, not read: 18 of 38 cipher words sure (47.4%); the other 20 are probable, by their place in an alphabetical list and by the sense.
The key itself rests on clear copies of the time. No person has checked the images or the texts.

From issue #4237 by Joshua Farrow (warrofua) with Anthropic Claude, 26 Dec 2026, CC BY 4.0.

## The documents

AHSEDENA, Fondo Operaciones Militares, on Memórica México. The scans are linked, not copied.

| id | shelfmark | date | from, to | catalogue | words sure |
|---|---|---|---|---|---|
| 11826-107 | exp. XI/481.4/11826, [PDF p. 107](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11826.pdf#page=107) | 9 July 1877 | Minister Ogazón to General Tolentino, Tepic | 11497 | 12 of 26 |
| 11826-108 | the same, p. 108 (answer p. 109) | 9 July 1877 | the same | 11498 | 5 of 9 |
| 9920-36 | exp. XI/481.4/9920, p. 36 | 26 May 1878 | Mier y Terán, Veracruz, to the Minister | 11484, one of three | 1 of 3 |

Patiño's telegram of 10 April 1878 (catalogue 11483) is in [patino1878](../patino1878/NOTES.md), Treviño's of 1878 in [trevino1878b](../trevino1878b/NOTES.md): the same list, other numberings.

## The code

One alphabetical word list, numbered differently for each correspondent. `key.tsv` has seven columns: Patiño, Treviño, Mier y Terán, Tolentino, Flores, Guerrero, Guanajuato (Mena). A star marks a number
computed from the shift and not seen.

- **Words.** Between two numberings the difference is one constant for each first letter. Tolentino against Mier y Terán: c +1150, d +1130, f +1074, m +922, p +869, s +688.
- **Syllables** are one list with one constant: Tolentino = Patiño - 25, Mier y Terán = Patiño - 10, Treviño = 328 - Patiño (reverse order).
- **Numerals, ordinals, states** are lists too: 1 is 8310 for Patiño, 8315 for Mier y Terán, 1456 for Tolentino; the ordinals start 40 places later; 314 Guanajuato, 319 Michoacán, so 326 Sinaloa.
- A small number with *cs* is a verb ending; *qs qs* is the plural.

Grades in `key.tsv`: A and A2 from a clear copy or gloss of the time, B by counting along a list, C by place and sense (probable), D conjecture. Only A, A2 and B count as read.

## How far to trust it

- By the contributor: 99 of 102 testable numbers agree with the rule, with 67 fitted constants; with one telegram hidden at a time, 53 of 59 predictable numbers are exact. The rule was found after the pairs were
  made; it is not a pre-registered test. These figures were not rerun in the review: the pairs are not posted one by one.
- In the review (26 Dec 2026, an AI agent): in the posted table the numbers seen are in alphabetical order, without exception in six numberings and with 5 of 5,995 pairs out of order in Patiño's. The shift is constant for each letter,
  except h and r of Tolentino, which are one or two off. The numbers of the three telegrams and of Patiño's telegram of 10 April agree with the scan.
- The probable words are not tested. Between the two known neighbours stand 11 to about 700 Spanish word forms, by the contributor's count.

## Who found what

1. Brice Dudout, 22-23 Dec 2026: partial keys for Patiño and Treviño; the remark that the two are one list numbered twice, with a difference that depends on the first letter.
2. Vincent Johansson, issue #3559 (reviewed 24 Dec 2026): the same rule for catalogue 11484; Flores's telegram matched with its clear copy; three of nine numbers of p. 36.
3. Joshua Farrow, issue #4237, 26 Dec 2026, 14:14 UTC: seven numberings, the lists of numerals, ordinals and states, and the first texts of catalogue 11497, 11498, 11484 p. 36 and 11483 (10 April).

## Transcription doubts

- `5349` (11826-108) - read: 5349; the contributor's second copy allows 5342
- `2123` (11826-107) - read: 2123, clear on the scan; the sense wants 3123, *dicte*: a conjecture, a hole
- `177` (9920-36) - read: 177; the note in trevino1878b had 147 or 177; 177 is *me*, which the word needs

## Remaining gaps

- 19 words known only by place and sense, and *dicte* with a changed figure - blocker: workable; each needs a telegram with a clear copy that has the word
- Tolentino's two telegrams of 1878 (catalogue 11482), López's of 11 June 1878 (11484, p. 42), Patiño's of 9 April 1878 - blocker: workable; not tried with the full table

## Escalation

- [x] siblings: 17 telegrams with clear copies in exps. 9920, 9924, 11676, 11816, 11826, 11958 used
- [x] clear-pages: the answer of 14 July 1877 (exp. 11826 p. 109) used
- [x] known-keys: patino1878, trevino1878b
- [ ] print: Archivo del General Porfirio Díaz vols. 25 and 29 asked through a reading tool, not page by page
- [ ] key-rebuild: the remaining clear copies of exps. 11816, 11826 and 11958
- [ ] retry: after the next clear copies

## Credit

Joshua Farrow (warrofua) with Anthropic Claude: seven numberings, transcription, texts. Brice Dudout and Vincent Johansson: the partial keys and the rule it starts from. Daniel Bourdeau: catalogue entries. The clerks of the Ministry: the clear copies.
