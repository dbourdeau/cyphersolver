# Díaz and Governor Joaquín Obregón González (Guanajuato), November 1910: a letter table, tested on two telegrams

Status: decoded; the text was already known. The archive's online record prints the clear text of every telegram used here.
What this folder adds is the number-to-letter table, which we did not find in this repository, and a test of it on two telegrams kept apart.
The copies, the arbitration and the analysis were made by Claude models. No human has checked them against the images.

## Facts

Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales, *Archivo Porfirio Díaz, Telegramas 1910*.
Each telegram mixes clear Spanish with two-digit numbers. No image is copied here.

| folio | date | direction | numbers | letters written under the numbers | use |
|---|---|---|---:|---|---|
| 4561 | 19 Nov 1910 | governor to Díaz | 27 | yes | training |
| 4722 | 21 Nov 1910 | governor to Díaz | 37 | yes | training |
| 4490 | 18 Nov 1910 | Díaz to governor | 117 | no | training, aligned with the record's text |
| 4977 | 24 Nov 1910 | Díaz to governor | 103 | no | held out |
| 4520 | 18 Nov 1910 | Díaz to governor | 45 | no | held out |
| 4040 | 20 Dec 1910 (date on the form) | governor to Díaz | 24 | yes | exploratory only |

The record of 4520 prints two messages. Only the first is on the sheet we have, as its clear words show; the second was not used.

## Method

The rules were written and hashed before any image was opened. The table, the copies and the measuring script were hashed before
the records of 4977 and 4520 were read. Each page was copied by two blind copyists and settled by an arbiter who saw both copies,
so the arbiter is a check and not a third independent reading. On the two held-out sheets the two copies gave the same value for
every cipher number.

A place teaches a letter when a contemporary letter is legible under the number, or, for 4490, when the number stands in a stretch
where numbers and letters of the known text count the same between two fixed points. A value needs three quarters of its places to agree.
A doubtful contemporary letter that disagrees with the record of the same message teaches nothing (three places, all in 4722:
33, 13 and 43). This last rule was added, and hashed, after the images had been seen and before the table was built.

`key.tsv` holds 44 numbers: 36 letters seen at least twice, 7 seen once, and one conflict (87) left without a letter.

## Result

A case is a place whose number is in the frozen table and was copied without doubt. The bar was 0.85, and 0.30 above the best of
200 tables with the same letters shuffled among the same numbers; each shuffled table got its own best alignment. One run per telegram.

| | 4977 | 4520 |
|---|---:|---:|
| cases right | 90 of 90 | 36 of 36 |
| best shuffled table | 0.3778 | 0.3889 |
| minimum needed | 77 | 31 |
| strict count, by distinct numbers | 35 of 35 | 24 of 24 |
| only values seen at least twice | 84 of 84 | 35 of 35 |
| numbers on the sheet | 103 | 45 |
| verdict under the rules | passes | passes |

Ten places of 4977 (*no perder de*) had been given to us by an earlier manual look. Without them the count is 80 of 80.

Words. From the frozen table alone, 15 of the 26 enciphered words of 4977 and 5 of the 9 of 4520 come out complete; that is well under 95 %.
The other words are known from the record, not from the table.

## Analysis made after the test (exploratory)

- **Shape.** The tens digits fall into three rows, {1,3,4}, {2,5,9} and {6,7,8}; within a row the units digit fixes the letter.
  All 32 comparable pairs inside a row agree, and none of the 65 pairs across rows does. The tables in `targets/trevino1910`,
  `targets/luque1910` and `targets/castello1910` have the same three-by-ten shape with other rows and other letters.

| row | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, 3, 4 | c | a | b | i | (ch) | g | e | d | h | (f) |
| 2, 5, 9 | l | | | q | | o | n | m | p | |
| 6, 7, 8 | s | r | (rr) | (z) | t | u | (v) | | y | |

  Letters in brackets are not in `key.tsv`. They are hypotheses: v from 66, 76 and 86 (six places in the held-out sheets), z from 73 (*aplazado*),
  ch from 34 (*mucho*), rr from 72 (*tierras*, 4490), f from the letter under 19 in 4040. The u of the third row is in `key.tsv` at 77 only.
- **Numbers outside the table.** The row rule predicts 12 of the 20 such places in the held-out sheets, and 11 agree with the record.
  The exception is 35, g by the rule, where the record prints *viaje*; the clerk may have written *viage*, which the sheet cannot settle.
  With the row rule, 22 of 26 and 5 of 9 enciphered words come out complete.
- **4040.** The letters under the numbers agree with the table at all 21 places that can be compared, out of 24.
- **The other way round.** Letters taken from 4977 and 4520 agree with 46 of 51 legible letters written under 4561 and 4722.
  The five others are all in 4722 and were all marked doubtful by the arbiter (33, 25, 13, 43, 87).
  At 87 the record of 4722 wants r (*menor*) and the other telegrams give u; a slip for 81 is possible.
- **Neighbours.** Counting equal letters on shared numbers: `trevino1910` 1 of 36, `luque1910` 0 of 32, `luque1911` 1 of 32,
  `castello1910` 0 of 33, `gomez1910` 4 of 29, `hernandez1910` 1 of 23, `berriozabal1896` 0 of 21. This fits one table per correspondent
  in this group; it does not prove it. These neighbour counts are the only figures `replay.py` does not recount.

## Limits

- The record's text is a modern or office clear text, not a check of the sheet letter by letter.
- The coordinator saw all the images, and the letters under 4040, before the table was frozen; 4040 was meant to be opened after the test.
  The table is computed by script from the training copies alone. The copyists saw neither records nor table.
- Prior work was searched in this repository only: neither these folios nor this governor turned up in `targets/`, `research/` or `catalogue.json`.
  Printed editions and studies were not searched.

## Files

`pairs.tsv`: one line per number copied (kind N); for the two held-out telegrams also the clear letters of the sheet (W) and the
letters of the known text left without a partner (C). `key.tsv`: the frozen table. `replay.py`: recounts the figures above from these
two files, without network, and exits 0 when none differs.

SHA-256: rules `3eba226c1976aaf531353068fafcba431e9c04cc5085ce544e27316dfea61d6a`, addendum `44531371651b39d40274085ab7115b6cd8f88b45d97b8dc27ca94919ee7f2d6d`,
frozen table `74731d68530579c7f940ced16a25794409fcd2dc9e8f0d22735bba99a2bda5a7`, measuring script `e5218e7e7c73ee709b514a9c83d0a47b511f5ae62b7bb44cf92362f7189fb50f`.
