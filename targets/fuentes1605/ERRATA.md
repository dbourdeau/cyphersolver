# Errata, 23 December 2026, 02:57 CET

Written after the three tests, with their scores already known (0.796, 0.766, 0.764), and with the descriptive figures of `v4/DESCRIPTIVE.txt` known too. The hashed files (`FREEZE.txt`) are unchanged, errors included. Corrected texts are new files in `v4/transcriptions/`; use those.

## What was checked

Seven letters had one transcription only: N6, N8, N9, N16, N17, N19, N20. Another AI agent reread them from the images.

- **Cipher.** Five lines per letter were drawn and the draw hashed before any image was opened. The 35 lines (686 groups) were written and hashed before our cipher files, key files and alignments were opened. The reader did know the sign notation and the values quoted in `NOTES.md`. Draw and reading: `v4/reread/`. The other lines were compared afterwards with our text in view, enlarged for N19 and part of N20, at page scale for the rest.
- **Clear leaves.** All seven were transcribed whole, and hashed, before our clear files were opened (`v4/reread/clear/`), but after the cipher files had been seen.

## Cipher: result of the 35 lines

| letter | errors of ours in the five lines |
|---|---|
| N8, N9, N16, N17 | none (one sign of N17 l. 12, *cus* or *aus* under the null curl, is not settled) |
| N6 | l. 8: 52x should be 72x (co-rri-e-se, *corriesse*) |
| N19 | l. 7: "Zf 97 84 61" should be "fi^ 97 8 E 61" (*estos tienen*); l. 17: "8 Ces" is not cipher but the closing stroke and *De* (Valladolid) |
| N20 | l. 1: "99 q" should be "q 9" (*tocante*); l. 2: 9 should be q; l. 3: 20 and 94 should be 20~ (*mucho*) and 94:; l. 4: 9 should be 94: (*levantalles*); l. 6: 99_ should be 99 |

In three places the reader had v or r where we had D (= d); the sense shows ours is right. In N20 l. 1 we had "fe e" and the reader "fee"; it is *fel* (*venecianos*).

Because of these, N19 and N20 were gone through whole. Further errors:

- **N19, first lines.** Our lines 1-4 do not follow the leaf. "95 81 290" is not there at all. "q 24 9 10 1 f 26" is the end of the second line of the leaf, not a line of its own, and 233_ stands at the end of the third (*con otra*), not after *don*. The leaf has 16 lines of cipher, our file 17.
- N19, elsewhere: 4, not E (first line, and *se ofrece*); 225, not 22 (*ofendido*); 276_ 97^ 96_, not 64_ 97 96~; 81:, not 81.
- N20: 504 in l. 7 is under the curl (null); 70 in l. 8 has two dots.
- N6: the last "L" is the closing stroke, not a group.

## Clear leaves: words that are not on the leaf

| letter | our file | leaf |
|---|---|---|
| N19 | con *esta* os envio | con *otra* |
| N19 | os *escrivi* en dos cartas | *escrivo* |
| N19 | *prenderle* | *prendarle* |
| N19 | 15 de *diziembre* | *deziembre* |
| N16 | rebeldes de *las islas de* Holanda | rebeldes de Holanda |
| N9 | diziendo *a* aquel rey; y *a* assigurar | no *a* |
| N9 | las razones ... es de lo bien | "personas es", struck out, stands before *razones* |
| N8 | con tiempo *las* sin que | *las* is struck out |

- The words in N16 and the *las* of N8 are in the **cipher**. Our clear texts had been completed from it, which makes the fit of the key look slightly better than it is.
- N6 and N20: no wrong word.
- Spelling was also regularised towards the cipher or modern use (casamiento for cassamiento, ofresce for offreze, hereges for erejes, dejara for dexara, and so on). The new files follow the leaf.
- Not settled: N8 *quando* or *quanto* pudieredes (letter written over; the cipher has *quando*); N16 a quien *li cae* (the cipher has it; *toca*, written above, looks struck out).
- The clear files leave out, without saying so, words that stand in clear in the letter: the openings of N8 (*como*), N9 (*en lo*), N16 (*hase entendido que*) and N17 (*por vuestra carta ... que*), *os encargo y mando prezissamente* in N17, and the end of N20 from *os encargo y mando*. This is right for comparing with the cipher. The whole leaves are in `v4/reread/clear/`.

## Tests 1 and 2

- **Test 1 (N6): the reference was sound.** No wrong word. In the cipher, one wrong sign (52x) and one stroke counted as a group; neither had a value in key v1.
- **Test 2 (N19): faulty on both sides.** The reference had the wrong words above, and the cipher had its first lines out of order, with three groups that are not on the leaf. The 0.766 therefore says less about key v2 than it seemed to.
- Both tests stay **fails**. Neither was scored again: a new score now would not be a held-out test.

## Key v4

No value of `v4/key_v4.tsv` turned out to be wrong because of these errors. Three were missing because of them and are added, each seen once: **72x** *rri* (N6), **225** *ofendido* and **233_** *otra* (N19). The key now has 277 values. The counts in the third column were redone. `v4/align_v4.txt` is the alignment made before this rereading.

Seen but not added: 304, which reads *d* twice in N19 (*advirtais*, *en dos*); 104 (*qu-*, in *quan*); 336 in N9.

`v4/DESCRIPTIVE-2.txt` has the fit after the corrections. It is **not a test**: every letter was used to build the key, and the old figures were known. N19 goes from 0.836 to 0.910 and N20 from 0.894 to 0.933; N8, N9, N16 and N17 go down by 0.001 to 0.014, since the words taken from the cipher are gone.
