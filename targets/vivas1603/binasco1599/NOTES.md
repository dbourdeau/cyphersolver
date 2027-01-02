# binasco1599: two passages in Cp.39 in letters of the Count of Binasco, Genoa, 25 October and 17 November 1599 (AGS EST,LEG,1430,55 and 59)

Status: no write-up (2 January 2027). Both passages were deciphered at the time, and the two decipherments are in the same legajo (nos. 56 and 60), so there is no new reading. They test the key of `../key.tsv` and give 25 new values. Carlos Ortega (coforfe), with Claude, issue #6062, 1 January 2027; CC BY 4.0, repository [carta-binasco-1599](https://github.com/coforfe/carta-binasco-1599).

## Documents

| | shelfmark | PARES | what it is |
|---|---|---|---|
| cipher | AGS EST,LEG,1430,55 | 3662586 | letter to Philip III, Genoa, 25 October 1599, in clear; it ends with a passage in cipher (images 3 and 4) |
| clear | EST,LEG,1430,56 | 3662589 | headed "Descifrado", another hand: the decipherment of that passage |
| cipher | EST,LEG,1430,59 | 3662598 | duplicate of a letter of 17 November 1599, one passage in cipher (image 2): nine lines can be read, **eight lines are struck out** with loops of ink |
| clear | EST,LEG,1430,60 | 3662600 | decipherment of the whole passage, the struck-out lines too; the decipherer probably had the original, not this duplicate (inferred) |

Images seen by the contributor in the PARES viewer. None is in this folder, and none was opened in the review.

## What they say

- 25 October: from Florence there is much hope that the King of France will marry Princess Maria. Others say that his wife will be French. Money is being put together, and the spending of his person and his house is being cut. (Inferred: Maria de' Medici, whom Henri IV married in 1600.)
- 17 November: Binasco suspects a trick. People who know speak of a league of the Venetians in disguise and think that other princes of Italy are in it. Count Martinengo keeps men ready in several parts of Italy, with Venetian money.

## Test of the key

The plan was written first (`PROTOCOL.md`, in Spanish): the table closed on nos. 55 and 56, then no. 59 copied without no. 60, then one comparison. By the dates of the contributor's commits this order was kept. His result is `heldout_test.txt`.

We counted again with our own script and `../key.tsv` as it stands (SHA-256 16b71cce...):

| | groups | with a value | letters | in the same order in the decipherment | whole words (ours) | whole words (his, by groups) |
|---|---|---|---|---|---|---|
| no. 55 against 56 | 135 | 121 | 292 | 283 | 50 of 72 | 56 of 70 |
| no. 59 against 60 | 118 | 98 | 215 | 210 (he has 208, with another alignment) | 36 of 61 | 41 of 62 |

In our word count a difference of spelling (c and z, double letters) is a miss. The shuffled tables of his test were not run again.

## What it adds to the key

`key_additions.tsv`: 25 values that are in no row of `../key.tsv`, such as 269: *fundamento*, 384: *occasion*, 328 *gas*, 396 *jun*. They stay in this file: the scripts of `../binasco1600/` count by the status of the rows, and a new row there would change the counts of 1430,169 and 170.

`key_checks.tsv`: 26 values of the key that were not sure are right here. Most had been seen before beside a decipherment of the time; two marked `proposed`, 554 *po* and 851 *ze*, are tested here for the first time.

Eight clashes:

| code | `../key.tsv` | here |
|---|---|---|
| 625 | re (seen once) | ri, in *Maria*: slip for 626, or the value is wrong |
| 697 | ta | te, in *materias*: probably a slip for 698 |
| 726 | tes | tas, in *destas* |
| 629 | ro (seen once) | re, underlined, in *reformando* |
| 103 | ad (seen once) | *sospecha*; perhaps 103 with two dots, which are not seen |
| 224 | der (proposed) | dir, in *persuadir* |
| 896 | che | zen, in *dizenme* |
| 851 | ze (proposed) | ze in *dize*, but zi in *hazian* |

The value column of `../key.tsv` was not changed for any of them. Whether the tested values may now count as sure in the letters of 1600 is Brice Dudout's decision; the counts there stay as they are.

## Transcription doubts

- `629_` (no. 55, 4.4) - read: re; checked: decode, clear leaf; doubtful.
- `946` (no. 59, R6) - read: uran; checked: decode, clear leaf; *vran* is as good.
- `909 901 628` (no. 59, R2) - read: claro; checked: decode, clear leaf; *cla* cannot be shared out between the first two groups.
- `2?4` (no. 59, R4), `r?` (R7) - read: de, i (from the clear leaf); checked: image (contributor).
- Four signs of no. 55 were looked at again after the key was applied: `transcription_55_v1.txt` is the first copy, `transcription_55.txt` the second.

## Remaining gaps

- The eight lines struck out in no. 59. Blocker: illegible. Their text is known from no. 60.
- The images against the copy. Blocker: workable; one AI agent copied both, and no person has checked.

## Files

`transcription_55_v1.txt`, `transcription_55.txt`, `transcription_59.txt`, `clear_56.txt`, `clear_60.txt`, `compare_55_56.tsv`, `compare_59_60.tsv`, `key_additions.tsv`, `key_checks.tsv`, `PROTOCOL.md`, `heldout_test.txt`, `test_heldout.py` (made for the layout of his repository; it does not run here), `reading_notes_es.md` (his reading line by line, in Spanish).
