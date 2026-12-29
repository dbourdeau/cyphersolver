# thompsonliberty: "Official Cipher of the Confederate States Army 1861-1865", a typed copy attributed to M. Jeff Thompson, key "Liberty or death"

Status: in progress. Key only: two tables, a key phrase, directions and one worked example. The folder holds no enciphered message, so there is no decipherment here.

## Source

Meriwether Jeff Thompson Papers #01566, folder 1, pages 52 to 56 of the scan, Wilson Special Collections Library, UNC-Chapel Hill. The library sent the scans free of charge. We used them for research and do not republish them: this folder holds values and transcribed text, no image.

| Page | Content |
|---|---|
| 52 | Folder, in pencil: "Key - puzzle -" and "Confederate code invented by M. Jeff Thompson" |
| 53 | 26 by 26 table in black and red ink; below it, typed: the key, the directions and an example |
| 54 | Back of p. 53, typed: title and provenance |
| 55 | A second 26 by 26 table in pencil, with no key and no directions |
| 56 | Back of p. 55: a small pencil drawing, no legible text |

The typed title reads "Official Cipher of the Confederate States Army. 1861-1865 / Copied from the original found in the archives of Gen. M. Jeff Thompson, C. S. A. (the inventor)".

## Attribution

The attribution to Thompson is the copy's own, and we take it no further. The table is the ordinary Vigenère table, which is much older than Thompson. The copy does not say what "the inventor" covers: the table, the key phrase, or the use of either. We have not checked the claim, or the word "Official", against another source. Nothing in the folder shows that this key was ever used.

`targets/thompson1864` is a different case: a letter from Jacob Thompson to Jefferson Davis.

## The two tables

- **Page 53** (`table_p53.tsv`): row A, column A is a. Every cell follows the ordinary Vigenère rule except one: row Y, column R is clearly written o where the rule gives p. We kept the o.
- **Page 55** (`table_p55.tsv`): row A, column A is b, so the whole table is shifted by one place. No cell read as a letter departs from that rule. We do not know why the two tables differ, or which was made earlier.

In both files the row is the capital at the left and the column is the capital at the top. `[x?]` marks a doubtful letter and `[_]` a lost one.

## Key, directions and example

`key.txt` holds the typed text, and `example.tsv` the example letter by letter. The key is "Liberty or death." The directions say to write it continuously under the sentence, find the key letter at the top of the table, go down to the row of the clear letter, and take the letter found there.

The example enciphers "Send more ammunition" as `dmoh dhps rpqugpeqhr`. With the table of p. 53, 17 of its 18 letters come out as typed. With the table of p. 55, none does.

Two departures from the rule, unrelated to each other:

1. **The 17th letter is typed h.** The table gives p (clear o, key b). This is a visible typing slip. The second block, "To translate the Cipher", stops after 16 letters and so does not repeat it.
2. **Cell Y/R of p. 53 is o instead of p.** The example does not use that cell. Its seventh letter (clear r, key y) uses row R, column Y, which is right.

## How it was read

Two AI-agent readings of each table, the second made without opening the first, with the criterion (95% of cells) set beforehand:

| Table | Cells with the same value and the same doubt mark |
|---|---|
| p. 53 | 676 of 676 |
| p. 55 | 665 of 676 (98.4%) |

In the 11 cells of p. 55 that differ, one reading gave a letter and the other marked it doubtful or lost. The two never gave two different letters. The files keep the doubt in every case.

## Limits

- No person has checked the readings against the images.
- The two readings are only partly independent. A regular table can be guessed from its rule; the earlier reading was generated from the rule and then compared by eye. The second reader had been told of cell Y/R and of the 17th letter of the example.
- The date and the hand of both tables are unknown. The "1861-1865" of the title is not the date of the copy.
- The key has not been tied to any message. We tried it once on 58 lines of Confederate cipher text (2 tables, 14 starting offsets, 200 control keys, criterion fixed and hashed before the computation): no success. On the 19 lines not yet read or only partly read, 13 failed and 6 were too short; the best rank was 36 of 201. The bar of 10 consecutive English words was too hard: with the true key it is not reached in any of the 38 repaired control pieces, because copying errors cut the word runs, although the true key ranks first of 201 in 37 of them. The main unread passage (taylor1865 fr. 0046, top) is not informative, since the transcriptions disagree. Not tried: reversed table, Beaufort, a key that also advances over plain words, a key restarted at each word, a key jump.
- Prior art: one standard web search (29 December 2026) found nothing on "Liberty or death", Jeff Thompson or "Official Cipher of the Confederate States Army"; we did not search printed works. The keys usually cited in the literature are Manchester Bluff, Complete Victory and Come Retribution: this one is none of them.

## Transcription doubts

Page 55 has 14 marked cells: the 11 above, and three that both readings marked (M/Z, Y/Z, Z/Z). Row is given before column.

- u (D/Q, E/P, F/O, G/N, I/L, L/I, Q/D, S/B) - read: [u?]; checked: image; u and n look alike in this hand. A separate agent shown the cells alone, without the rule, leaned to n in seven of the eight. The rule gives u. Unresolved.
- o (B/M) - read: [o?]; checked: image; worn, a possible.
- w (J/M) - read: [w?]; checked: image; the middle of the letter is lost in the fold.
- m (M/Z) - read: [m?]; checked: image; right edge lost.
- y (Y/Z) - read: [y?]; checked: image; lower part cut off.
- Z/Y and Z/Z - read: [_]; checked: image; the lower right corner of the sheet is missing.

## Remaining gaps

- The 14 marked cells of p. 55 - blocker: `illegible`. They do not affect the table of p. 53, the key or the example.

## Name of this folder

Most folders here are a surname and a year. The copy is undated, so we used the surname and the key phrase in place of a year.

## Credit

Scans: Wilson Special Collections Library, UNC-Chapel Hill. Prepared with Claude agents, for Brice Dudout.
