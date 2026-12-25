# Three telegrams of Pancho Villa's side, March to June 1914

**Status:** read in part. March 3 (17 of 18 cipher words) and May 16 (4 of 4) are read; June 15 is read in part (7 of 10). Every number has a value; the four open words are slips on the forms. Part of catalogue 1462.

Key state: complete grid, 70 numbers (Seth McIntyre, issue #2813), adopted 25 December 2026.

Ashton Allen reconstructed and applied the key with OpenAI Codex and Python. Seth McIntyre, with Claude Fable 5.2, found the grid behind it and the telegram of May 16. This filing uses the revised [contributor evidence](https://github.com/ashtonwallen/pancho-villa-telegram-decipherment/tree/0dc067a460fc66a9e36eb6c796ab7a4ba86d4779) and the [project review](https://github.com/dbourdeau/cyphersolver/issues/845). The CEHM manuscript images are linked.

## March 3, CEHM CMXV.31.3092.3-6

Villa tells Federico Gonzalez Garza what to say and record about Gustav Bauch. The text records Villa's instructions. It does not establish what happened to Bauch. The 86 numbers give 17 of 18 cipher words. The open one is *de*: the form has DA. The short-text floor is used.

[CEHM record](https://www.cehm.org.mx/Buscador/FichaCompleta/13105?tipo=A) | [Front](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/31/3092/3-6/CMXV.31.3092.3-6.0001.jpg) | [Spanish](march-reading.md) | [English](march-translation.md)

## May 16, CEHM CMXV.33.3231.2-2

Villa, at Hipólito, lets General Ávila in Ciudad Juárez use the engineer Bonilla as consulting secretary of the military command there, until a more important post is found for him. The 15 numbers were read on the [image](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/33/3231/2-2/CMXV.33.3231.2-2.0001.jpg) in the review of 25 December 2026 and are the same as in issue #2813. The grid gives *al Ing. Bonilla como* with nothing changed. This is a good test. March and June alone fix the order of the columns (a, b, c, d, e, f, g, h, i stand under 6, 3, 1, 4, 2, 8, 5, 0, 7, so 9 is left for ch). They do not have the numbers 11, 29 and 63; the grid says c, ll and b, and these are the letters that the text needs. Four of four cipher words.

[Transcription](may-transcription.tsv) | [Spanish](may-reading.md) | [English](may-translation.md)

## June 15, CEHM CMXV.34.3344.1

A pencil note on the back supplied the first values. The grid gives all 51 numbers a value, and now *Chao* and *Terrazas* come from the key. Seven of ten cipher words are sure. Three are slips on the form: ACOMQAÑE for *acompañe* (87 for a number of p), CAMPAÑ for *campaña*, and DICHHO for *dicho* (99 is ch; the pencil note has *dicho*). The words in brackets in the reading are supplied and are not counted.

[CEHM record](https://www.cehm.org.mx/Buscador/FichaBasica/13195?Tipo=A) | [Front](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/34/3344/1/CMXV.34.3344.1.0001.jpg) | [Reverse](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/34/3344/1/CMXV.34.3344.1.0002.jpg) | [Spanish](june-reading.md) | [English](june-translation.md)

## Transcription doubts

- March, first numeral of the date (overwritten) - read: 3; checked: image, decode (the date is in clear). The reply supports March 3.
- March, 16 twice in the first run - read: 16 = a, so DA for *de*; checked: image (both are visible), decode. DA remains literal in the replay and *de* is a hole.
- March 69 - read: ch; checked: image, decode. The value is from the grid (25 December 2026); before, from the name Bauch only.
- June 33, 37 and 99 - read: rr, z and ch; checked: image, decode. The values are from the grid.
- June 87 in ACOMQAÑE and the second h of DICHHO - read: as written; checked: image, decode. Both words are holes.

## Replay

Join the values of [key.tsv](key.tsv) in written order. The output is in the three `-literal.tsv` files. The earlier key with separate columns for March and June, and how it was made, is in the [contributor evidence](https://github.com/ashtonwallen/pancho-villa-telegram-decipherment/tree/0dc067a460fc66a9e36eb6c796ab7a4ba86d4779) and in the history of this folder.

## Key grid (Seth McIntyre, issue #2813, 20 Dec 2026)

Seth McIntyre, with Claude Fable 5.2, proposed that both telegrams use one fixed grid: the 30-letter Spanish alphabet in order in 3 rows of 10, row (tens) digits 1/6/9 = a b c ch d e f g h i, 2/5/8 = j k l ll m n ñ o p q, 3 = r rr s t u v w x y z, column (units) digits in the order 6 3 1 9 4 2 8 5 0 7. The grid is in `grid_mcintyre.tsv`, with each cell compared with `key.tsv`.

- Round-18 review (20 Dec 2026): of the 41 groups with a value in `key.tsv`, the grid agrees with 40; the one that differs is 87 (grid q, `key.tsv` p), which he reads as a clerk's slip for p in ACOMPAÑE. The grid gives the two unassigned June groups as 33 = rr and 37 = z (TERRAZAS), and 69 = 99 = ch (CHAO). Replayed on our own transcriptions (86 + 51 groups) it gives ASUNTODABAUCHE / ESEINDIVIDUOFUE / LIBERTADEN / SABESUPARADERO / OFICIAL / SIONYLIBERTADDE / INDIVIDUOPOR (March, unchanged) and CHAOACOMQAÑEAUD / CAMPAÑTERRAZAS / PELIGRO / VENGADICHHOGENERAL (June). The grid is structural: three alphabetical rows and one column order, with no free choice for each group.
- Slips under the grid: the first DA of March (16 = a where 12 = e is wanted), Q for P (87) in ACOMPAÑE, and DICHHO. They count as holes. The letters j, k, w, x do not occur, and the tens figures 4, 7 and 0 never occur.
- Adopted in `key.tsv` on 25 December 2026. `grid_mcintyre.tsv` keeps the comparison with the key of 22 November.

## Remaining gaps

- *de* (March), *acompañe*, *campaña*, *dicho* (June) - blocker: no-key-material; the numbers on the forms do not give these words

## Escalation

- [x] siblings: CMXV.33.3231.2-2 is read with the grid (above). The other telegrams of 1914 have other keys: CMXV.35.3433.1-2 ([dieguez1914](../dieguez1914/NOTES.md)), CMXV.35.3492.2-3 ([ornelas1914](../ornelas1914/NOTES.md)) and the word code CMXV.35.3464.1 ([carbajal1914](../carbajal1914/NOTES.md)).
- [x] clear-pages: the pencil reading on the June reverse is used. The reply to the March telegram, cited under Transcription doubts, was not searched for more plaintext; the one open word of March is a slip.
- [x] known-keys: CMXV.16.1557.1, image 2, is a printed form of the same kind (3 rows of 10) with other figures, by Seth McIntyre (rows 3,1,7 / 8,9,2 / 6,4,5; columns 4 9 3 7 8 0 2 6 1 5). The grid needs no other key.
- [x] key-rebuild (20 Dec 2026): McIntyre's full grid (`grid_mcintyre.tsv`), checked against the old key and the transcriptions; adopted 25 December 2026.
- [x] print: one web search on 25 December 2026 (Villa, González Garza, Bauch, Ávila, Chao, Terrazas, 1914): no printed reading of these telegrams, only the project's own issues. Editions of Villa's correspondence were not opened.
- [x] retry: all three telegrams decoded again with the full grid, 25 December 2026.
