# Three-way collation, 28 December 2026

**What was compared.** The five telegrams added on 24-25 December 2026 (9919 f. 6, f. 15-16 and f. 25; 9922 p. 37;
11652 p. 7) now have three copies:

1. `../../transcription_<id>.txt`, made by the AI agent that then decoded them and knew the key;
2. `../blind_copy_2026-12-25/`, a blind copy by an AI agent with no access to the repository, the key or the readings
   (collated with copy 1 in `../blind_copy_2026-12-25/COLLATION.md`);
3. the files beside this one (`README.txt` and the five `.txt` files, not edited), a third blind copy made on
   28 December 2026 by an AI agent with no repository access, no key and no sight of copies 1 and 2, from 300 dpi
   renders of the same Memórica PDF pages (`?` = unreadable, `x?` = doubtful, `a/b?` = either).

`collate3.py` aligns copies 2 and 3 with copy 1, group by group (Needleman-Wunsch, as `collate.py`; output
`result_collation3.txt`). Copy 3 has no group that copy 1 lacks and lacks none.

**Rule** (maintainer decision of 28 Dec 2026, NOTES.md). A place where copies 1 and 2 differ, or where either doubts,
is *settled* when copy 3 reads it undoubted and agrees with an undoubted reading of copy 1 or of copy 2, so that two of
the three copies agree undoubted; otherwise it stays a hole. A place where copies 1 and 2 agree undoubted stays
settled whatever copy 3 reads: two of three still agree, so a disagreement introduced only by copy 3 does not unsettle
it. A word is sure when every one of its groups is settled one of these two ways and the key gives the word on the
settled groups with no wrong, missing, extra or unvalued number. Nothing was settled by a look at the image.

## Places

| Telegram | Places | Agree in all three | 1 and 2 agree, 3 differs or doubts | Settled 2 of 3 | Unsettled |
|---|---|---|---|---|---|
| 9919-06 | 108 | 99 | 4 | 3 | 2 |
| 9919-15 | 502 | 498 | 1 | 1 | 2 |
| 9919-25 | 171 | 154 | 3 | 8 | 6 |
| 9922-37 | 26 | 24 | 0 | 0 | 2 |
| 11652-07 | 43 | 41 | 0 | 2 | 0 |
| **Five** | **850** | **816** | **8** | **14** | **12** |

9919-25 counts the two marks of copy 1 under the stain (`?5` and `?`) as places.

**Copy 3 alone differs or doubts (8, kept as copies 1 and 2 read them):** 9919-06 18 (16/18?) twice, 7 (copy 3: 9),
27 (copy 3: 29); 9919-15 29 (29?); 9919-25 1 (copy 3: 7), 89 (89/87?), 27 (copy 3: 29). Most are the 7/9 and 27/29
pairs the copyist names as the commonest doubt of this hand.

**Settled, two of three (14):**

| Telegram | Word | Copy 1 | Copy 2 | Copy 3 | Settled |
|---|---|---|---|---|---|
| 9919-06 | Méndez | 46 | 76 | 46 | 46 (word still a hole: *2 7* for 27) |
| 9919-06 | caballos | 17 | 14 | 17 | 17 |
| 9919-06 | competente | 17? | 17 | 17 | 17 |
| 9919-15 | reforzándolas | 29 | 27 | 29 | 29 |
| 9919-25 | fuerzas | 46 | 45 | 46 | 46 (word still a hole: its 10 is unsettled) |
| 9919-25 | persecución | 33 | 53 | 53 | 53 |
| 9919-25 | el | 19? | 19 | 19 | 19 |
| 9919-25 | se | 19? | 19 | 19 | 19 |
| 9919-25 | á (before Linares) | 6 | 8? | 6 | 6 |
| 9919-25 | obligar | 37 | 57 | 57 | 57 |
| 9919-25 | gobierno | 19? | 19 | 19 | 19 (word still a hole: 4 = i for r) |
| 9919-25 | gobierno | 33 | 53 | 53 | 53 (the same word) |
| 11652-07 | treinta | 2? | 2 | 2 | 2 |
| 11652-07 | treinta | 29? | 29 | 29 | 29 (*2 29*, not *229*) |

**Unsettled (12):**

| Telegram | Word | Copy 1 | Copy 2 | Copy 3 | Why |
|---|---|---|---|---|---|
| 9919-06 | fuerza | 89? | 87 | 89/87? | copy 3 doubts (word a hole either way) |
| 9919-06 | que | 42? | 42/92? | 42/92? | all doubt (word a hole either way) |
| 9919-15 | atención | 41? | 41? | 41? | all doubt 41 / 4 1 (word a hole either way) |
| 9919-15 | puntualidad | 21? | 27/21? | 27/29? | all doubt (word a hole either way) |
| 9919-25 | [stain] | ?5 | 45? | ? | stain |
| 9919-25 | [stain] | ? | - | 45? | stain |
| 9919-25 | fuerzas | 10? | 10 | 40/10? | copy 3 doubts |
| 9919-25 | en | 19 | 19/12? | 12/19? | copy 3 doubts |
| 9919-25 | vez | 19? | 11 | 19/11? | copy 3 doubts (word a hole either way: 87) |
| 9919-25 | salte | 19? | 17 | 19 | copy 3 agrees only with a doubted reading |
| 9922-37 | que | 48? | 48/18? | 48 | copy 3 agrees only with doubted readings |
| 9922-37 | acompañan | 51 | 51/57? | 51/57? | copy 3 doubts |

## Recount of the words

Two words that were holes in the first count become sure because their only fault was a figure of copy 1 that copies 2
and 3 both read otherwise: *persecución* (9919-25, 53 = n, not 33 = p) and *obligar* (57 = l, not 37 = s). The key gives
them exactly on the settled groups. *Méndez*, *fuerzas* and *gobierno* have settled groups but stay holes for other reasons.

| Telegram | Cipher words | Sure 25 Dec (two copies) | Sure 28 Dec (two of three) | Share | Words now sure |
|---|---|---|---|---|---|
| 9919-06 | 19 | 11 | 13 | 0.684 | caballos, competente |
| 9919-15 | 94 | 82 | 83 | 0.883 | reforzándolas |
| 9919-25 | 32 | 15 | 20 | 0.625 | persecución, el, se, á, obligar |
| 9922-37 | 6 | 3 | 3 | 0.500 | none (que and acompañan unsettled) |
| 11652-07 | 8 | 6 | 7 | 0.875 | treinta (1 hole: read by the short-text floor) |
| **Five** | **159** | **117** | **126** | **0.792** | **9** |

With the first four telegrams (112 of 134, unchanged) the nine come to **238 of 293 cipher words (0.812)**, against
229 of 293 on 25 Dec. 9922-37, at 3 of 6, is under the 60% floor per document of the "read in part, open avenues" tier:
it is marked *decoded, not read* and left out of the count, and the other eight come to **235 of 287 (0.819)**.

Five words stay holes on unsettled places that a person reading the 300 dpi scans (or a further blind copy) could still
settle: *fuerzas*, *en*, *salte* (9919-25), *que*, *acompañan* (9922-37). The key was not changed.
