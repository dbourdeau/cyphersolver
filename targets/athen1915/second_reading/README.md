# Second reading of the seven telegrams of part 2 (Brice Dudout, with Claude agents)

The seven telegrams of NARA RG 242, T1022, roll 854, ff. 280, 410, 443, 457, 477, 521 and 539 (catalogue 12028) were read twice on 24 December 2026, separately. The reading of the target is that of Vincent Johansson (`reading_part2.md`, PR #3548, opened 14:31 UTC). This folder keeps the reading that Brice Dudout published in PR #3561 (15:52 UTC). Its author states that it was finished at 14:04 UTC, before PR #3548 was open; that time rests on the author's own record. It makes no claim of priority.

Both readings use the Mackensen Satzbuch published by George Lasry on The WWI Cipher Repository. This one also started from the key table of part 1 (Vincent Johansson, PR #3490). Agreement between the two checks the copying of the figures, not the values of the book.

## Result

A word is one code group or one word in cipher letters. *Sure* means a value of the book, or a letter word, that also fits the sentence.

| Frames | Sure | Sure / probable / open |
|---|---|---|
| 280-281 | 44/57 | 44 / 5 / 8 |
| 410 | 12/14 | 12 / 2 / 0 |
| 443-445 | 75/86 | 75 / 11 / 0 |
| 457 | 15/17 | 15 / 2 / 0 |
| 477 | 56/59 | 56 / 2 / 1 |
| 521 | 7/14 | 7 / 5 / 2 |
| 539 | 34/39 | 34 / 5 / 0 |
| All | 243/286 (85.0%) | 243 / 32 / 11 |

The count of the target (257 of 287) is higher because it counts every group with a published value, also where the word fits the sentence badly.

## Compared with the reading of the target

- The copies agree in all 287 groups. On f. 443 this copy had `78084` (*Schweiz*) and PR #3548 first had `73084`; PR #3548 was corrected to `78084` after the review by Brice Dudout.
- Two errors of this copy, found through PR #3548 and left in the text: `33995` (f. 539) is the number 639, not figures in clear; `0158` (f. 280) is the sign of the past participle.
- f. 457: here in part, because *Kraft* - *in* - *ob* is only probable as an address. The target counts it as read, since every group has a published value.
- `comparison_3548.tsv` lists every difference from the first version of PR #3548 (commit 00a17e8).

## Files

`transcription.tsv` (copied from the screen of the NARA viewer; the notes are in French), `decryption.txt`, `reading_de.md`, `translation_en.md`, `key_attested.tsv` (only the 160 groups that stand here), `comparison_3548.tsv`. The working files, with their hashes, are in PR #3561. No person has checked the readings.
