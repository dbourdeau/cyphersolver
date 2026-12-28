# Four-way collation, 28 December 2026

**What was compared.** The five telegrams added on 24-25 December 2026 (9919 f. 6, f. 15-16 and f. 25; 9922 p. 37;
11652 p. 7) now have four copies:

1. `../../transcription_<id>.txt`, made by the AI agent that then decoded them and knew the key;
2. `../blind_copy_2026-12-25/`, a blind copy by an AI agent with no access to the repository, the key or the readings;
3. `../blind_copy_2026-12-28/`, a third blind copy by an AI agent with no repository access, no key and no sight of
   copies 1 and 2 (collated three ways in `../blind_copy_2026-12-28/COLLATION3.md`);
4. the files beside this one (`README.txt` and the five `.txt` files, not edited), a fourth blind copy made on
   28 December 2026 by an AI agent with no repository access, no key and no sight of copies 1 to 3, from 300 dpi
   renders of the same Memórica PDF pages (17 doubtful figures marked, mostly 7 against 9 on pp. 21-22; a stain on
   9919 p. 32 line 5 may hide one group). `?` = unreadable, `x?` = doubtful, `a/b?` = either.

`collate4.py` aligns copies 2, 3 and 4 with copy 1, group by group (Needleman-Wunsch, as `collate.py` and
`collate3.py`; output `result_collation4.txt`). Copy 4 has no group that copy 1 lacks and lacks none. One remark of
the copyist is applied as written: the `??` after `45?` on 9919 p. 32 line 5 ("a gap after it may hold one lost
figure group") is read as one unread group, as copy 3's `?.` is.

**Rule** (maintainer decision of 28 Dec 2026, four copies, NOTES.md). A place is *settled* when at least two copies
read it undoubted and agree, and no other reading has as many undoubted copies; otherwise it stays a hole. A word is
sure when every one of its groups is settled and the key gives the word on the settled groups with no wrong, missing,
extra or unvalued number. The conventions of `collate3.py` are kept: a word that was a hole in the first count becomes
sure only if the key gives it exactly on the settled groups (*persecución*, *obligar*), and a supplied word stays a
hole. Nothing was settled by a look at the image.

## Places

| Telegram | Places | Agree in all four | Settled | Unsettled |
|---|---|---|---|---|
| 9919-06 | 108 | 99 | 6 | 3 |
| 9919-15 | 502 | 491 | 9 | 2 |
| 9919-25 | 171 | 154 | 12 | 5 |
| 9922-37 | 26 | 24 | 1 | 1 |
| 11652-07 | 43 | 41 | 2 | 0 |
| **Five** | **850** | **809** | **30** | **11** |

9919-25 counts the two marks of copy 1 under the stain (`?5` and `?`) as places.

**Settled (30).** The 14 places settled two of three on 28 Dec stay settled (COLLATION3.md). Six of the eight places
where copies 1 and 2 agreed undoubted and copy 3 alone differed or doubted stay settled, copy 4 reading with copies 1
and 2 or doubting: 9919-06 18 twice and 27; 9919-15 29; 9919-25 1 and 89. Seven places of 9919-15 that all three
earlier copies read alike are doubted by copy 4 alone (29 three times, 9 three times, 89; its 7/9 doubts) and stay
settled. Three places unsettled on 28 Dec are settled by copy 4:

| Telegram | Word | Copy 1 | Copy 2 | Copy 3 | Copy 4 | Settled |
|---|---|---|---|---|---|---|
| 9919-25 | fuerzas | 10? | 10 | 40/10? | 10 | 10: the word is sure |
| 9919-25 | salte | 19? | 17 | 19 | 19 | 19: the word is sure |
| 9922-37 | que | 48? | 48/18? | 48 | 48 | 48: the word is sure |

**Unsettled (11):**

| Telegram | Word | Copy 1 | Copy 2 | Copy 3 | Copy 4 | Why |
|---|---|---|---|---|---|---|
| 9919-06 | fuerza | 89? | 87 | 89/87? | 89 | 89 by copy 4 alone undoubted, 87 by copy 2 (word a hole either way) |
| 9919-06 | que | 42? | 42/92? | 42/92? | 42 | one undoubted copy (word a hole either way) |
| 9919-06 | ruda | 7 | 7 | 9 | 9 | two against two; 9 = a gives *ruda*, 7 = o gives *rudo* |
| 9919-15 | atención | 41? | 41? | 41? | 41? | all doubt 41 / 4 1 (word a hole either way) |
| 9919-15 | puntualidad | 21? | 27/21? | 27/29? | 21? | all doubt (word a hole either way) |
| 9919-25 | [stain] | ?5 | 45? | ? | 45? | stain |
| 9919-25 | [stain] | ? | - | 45? | ? | stain |
| 9919-25 | en | 19 | 19/12? | 12/19? | 12 | one against one; 19 and 12 both have the value *e* in the key |
| 9919-25 | una | 27 | 27 | 29 | 29 | two against two; 29 = n gives *una*, 27 = m gives *uma* |
| 9919-25 | vez | 19? | 11 | 19/11? | 19 | one against one (word a hole either way: 87) |
| 9922-37 | acompañan | 51 | 51/57? | 51/57? | 51? | one undoubted copy |

Two places that were settled two of three on 28 Dec, because copies 1 and 2 agreed undoubted, are now even: copies 3
and 4 read 9 against 7 in *ruda* (9919-06) and 29 against 27 in *una* (9919-25). Both words were holes in the first
count and stay holes; in both the reading of copies 3 and 4 gives the word.

## Recount of the words

| Telegram | Cipher words | Sure 28 Dec (two of three) | Sure, four copies | Share | Change |
|---|---|---|---|---|---|
| 9919-06 | 19 | 13 | 13 | 0.684 | none |
| 9919-15 | 94 | 83 | 83 | 0.883 | none |
| 9919-25 | 32 | 20 | 22 | 0.688 | *fuerzas*, *salte* sure |
| 9922-37 | 6 | 3 | 4 | 0.667 | *que* sure |
| 11652-07 | 8 | 7 | 7 | 0.875 | none (1 hole: read by the short-text floor) |
| **Five** | **159** | **126** | **129** | **0.811** | **3** |

With the first four telegrams (112 of 134, unchanged) the nine come to **241 of 293 cipher words (0.823)**, against
238 of 293 by the two-of-three rule. 9922-37, at 4 of 6 (0.667), is over the 60% floor per document of the "read in
part, open avenues" tier and enters the count again: no telegram is under 60%, and the count for the tier is the
same 241 of 293.

Four words stay holes on unsettled places that a person reading the 300 dpi scans could still settle, the decodes
not in view: *ruda* (9919-06), *en* and *una* (9919-25), *acompañan* (9922-37). The other seven unsettled places fall
in words that are holes whichever reading holds, or under the stain. The key was not changed.
