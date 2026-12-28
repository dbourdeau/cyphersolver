# Three-way collation with the blind third copy, 28 December 2026

**The copies.**

- **A**, the first copy: `../../dudout/test/RELEVE-AVEUGLE-delmonte.tsv`, made on 1 December 2026 by an AI sub-agent
  run by Brice Dudout (issue #1135) that did not have the table, frozen before the measurement. Its doubts are its
  column `incertitudes`.
- **B**, the blind second copy: `../blind_copy_2026-12-28/` (28 December 2026), an AI agent with no repository access
  and no key; collated with A in `../blind_copy_2026-12-28/COLLATION.md` (61 -> 49 of 70 sure words).
- **C**, the blind third copy: the files beside this one (`t9_v128.txt` f. 110r, `t9_v131.txt` f. 113r,
  `t9_v149_left.txt` f. 130v, `t10_v260.txt` f. 259r entries 101-111 and 206-225; its notes in `README.txt`), made on
  28 December 2026 from the Foli@ IIIF images by an AI agent with no repository access, no key and no sight of A or B.
  The files are not edited. f. 133 (view 151) was not asked for and has one copy only, as before.

**Rule** (maintainer decision of 28 December 2026, `../../NOTES.md`, "Maintainer decisions"): a place where A and B
agree and neither doubts is settled, and a different reading or a doubt in C does not unsettle it (two of three still
agree). A place where A and B differ, or where either doubts, is settled only when C reads it undoubted and agrees with
an undoubted reading of A or of B, so that two of the three copies agree undoubted; otherwise it stays unsettled. A
word is sure when it was sure before the collations and every place of its groups is settled with the value the
first parse uses. A place settled against that value leaves its word a hole. Nothing is settled by a look at the image
or by the decode.

**Method.** `collate3.py` imports A, B, their doubts, the parse and the words from `../blind_copy_2026-12-28/collate.py`
unchanged, takes C's digits as written (separators dropped, struck digits dropped; the q of "q:" and the i of
"portari" are letters), aligns B and C on A's digit string (difflib, no grouping), and classes every place. A digit
that B or C has and A lacks is a place of its own, placed before A's digit i (its doubts are those of A's digits i-1
and i; it goes with the word of digit i). Output: `result_collation3.txt` (`python3 -I collate3.py`).

C's doubts: every sign it marks "?" or names in its "Doubtful readings" or "Doubts" lines, and every remark that puts a
digit's identity or count in question ("or", "could be", "looks like", "half in the gutter"). Not counted, as for B:
remarks on commas, ticks, spacing or grouping (f. 110 run 9 "6990 grouping", the final 5 "slightly apart"; the dot
between 05 and 26 in f. 110 run 11), and the letters of a clear word (f. 113 run 9 "portari ... possibly portarli").
One choice is shown both ways: C's "1 with a dot above ('i')" in f. 113 run 4 is counted as a doubt, as A's "porte un
point au-dessus" and B's "looks like 'lo'" were, although C does not list it among its doubtful readings
(`collate3.py --lenient` leaves it out).

## Digits

22 runs, 388 digits of A, and 2 digits that C has and A and B lack: **390 places**.

| Class | Places |
|---|---|
| agree3 (A, B and C the same, none doubts) | 361 |
| A and B agree undoubted, C differs (still settled) | 1 |
| settled 2 of 3 (A and B differ or one doubts; C undoubted agrees with an undoubted A or B) | 17 |
| unsettled | 11 |

Of the 27 digits that the two-copy collation left in question (3 that differ, 24 doubted), 17 are settled and 10 are
not; the 11th unsettled place is the extra 1 that C writes on f. 130v.

**The new disagreement brought by C alone.** f. 110 run 2: C reads `401591,159` (a 1 more than `40159159` in A and B)
inside *all'Internunzio*. A and B agree there and neither doubts, so the place stays settled with their reading; C
does not unsettle it.

### Settled 2 of 3 (17)

| Where | A | B | C | Word |
|---|---|---|---|---|
| f. 110 run 2, digits 8-9 | 2 2 | 2 2 (doubts "two or three 2s") | 2 2 | consegnate |
| f. 110 run 2, digit 38 | 0 | 0 (doubts "lo") | 0 | di (still a hole, digit 37) |
| f. 110 run 2, digit 39 | 1 (doubts "petit crochet") | 1 | 1 | Bruxelles (still a hole, digit 46) |
| f. 110 run 9, digits 8-9 | 9 9 (doubts "deux 9 (pas trois)") | 9 9 | 9 9 | visita |
| f. 110 run 11, digits 6-8, 10-11 | 4 5 4 . 5 4 | the same (doubts the count of 4s) | the same | lui, mano |
| f. 113 run 1, digit 10 | 1 (doubts "crochet du 5") | 1 | 1 | Anversa |
| f. 113 run 4, digits 7 and 10 | 1, 1 (doubts "trait/crochet du 5") | 1, 1 | 1, 1 | all'Internunzio (still a hole, digit 16) |
| f. 113 run 4, digit 27 | 1 (doubts "petit crochet") | 1 | 1 | Bru{xe}lles (a hole before) |
| f. 113 run 5, digit 2 | 1 (doubts "1 ou :") | none (a colon) | none (a colon, "q:") | *e*: settled **against** A; the word stays a hole |
| f. 113 run 9, digit 1 | 9 (doubts the sign before it) | 9 | 9 | {mele}: B and C both write no 1 before 9142691 |

### Unsettled (11)

| Where | A | B | C | Word | Why |
|---|---|---|---|---|---|
| f. 110 run 2, digit 37 | 1 * | 1 * | 1 * | di | all three doubt the 1 of "10" (a hook, "lo", "io") |
| f. 110 run 2, digit 46 | 1 * | none | 1 | Bruxelles | C agrees with A, but A doubts its 1 (a dot above it); B has no digit |
| f. 110 run 11, digit 9 | 4 * | 4 * | 4 | la | only C is undoubted (A: possible overwrite 5 -> 4) |
| f. 113 run 4, digit 16 | 4 * | 4 * | 4 * | all'Internunzio | the blotted 4 after 629, doubted by all three |
| f. 113 run 4, digit 25 | 1 * | 1 | 1 * | di | C's dotted 1 (with `--lenient`, settled: B and C undoubted) |
| f. 113 run 4, digits 33-34 | 5 5 * | 5 * 6 | 5 6 * | Bru{xe}lles (a hole before) | all three doubt the S-shaped sign |
| f. 113 run 5, digit 1 | 9 | 9 * | none (the letter q of "q:") | e | A and C disagree, B doubts |
| f. 130v run 1, digit 10 | 1 * | 1 * | 1 * | et | the 1 at the end of the strike, doubted by all three |
| f. 130v run 1, before digit 10 | none * | none * | 1 * | et | C writes a third 1 (11159...); A saw a long stroke there and did not count it, B doubts the 1 there |
| f. 130v run 1, digit 18 | 5 * | 5 * | 5 * | {temer} (a hole before) | the last digit at the gutter |

(* = doubted.)

## The two corrections made after the measurement

- **{mele}, f. 113 run 9.** The correction needs a 1 before 9142691. B and C both write 9142691 after the clear word
  (B *portarli*, C *portari*, "possibly portarli"), with no 1. Two of three copies are against it; {mele} stays a hole.
- **{temer}, f. 130v run 1.** The correction 11 15 91 19 14 5[9] needs a third 1 before 1159 and a 9 in the binding.
  C writes the third 1 (`11159119145`), the one place where it differs from A and B on this run; A noted a long
  stroke there that it did not count, and B doubts the 1 after the strike, so the place is unsettled (only C reads it
  undoubted). C, like A and B, writes nothing after the final 5, which is half in the gutter. {temer} and *et* stay holes.

## Words

| Letter | Before the collations | After two copies | After three copies | Words settled by the third copy | Holes left by the collations |
|---|---|---|---|---|---|
| f. 110, 6 Aug | 28 of 28 | 21 | **25** (0.893) | consegnate, visita, lui, mano | di, Bruxelles (run 2); la (run 11) |
| f. 113, copy of 16 Jul | 13 of 16 | 9 | **10** (0.625) | Anversa | all'Internunzio, di (run 4); e (run 5) |
| f. 130v, Oct | 7 of 8 | 6 | **6** (0.750) | - | et (run 1) |
| f. 133, 8 Oct (one copy) | 13 of 18 | 13 | **13** (0.722) | not collated | - |
| **All four** | **61 of 70** | **49** | **54 of 70 (0.771)** | 5 | 7 |

With `--lenient` (C's dotted 1 on f. 113 run 4 not a doubt) f. 113 *di* is settled too: f. 113 11 of 16 (0.688), all
four 55 of 70 (0.786). The tier result is the same either way (under 80%).

The words that were holes before the collations stay holes: l'{Hollanda} (name 221), Bru{xe}lles (f. 113, the
copyist's 55 47 or 56 47), {mele}, {temer}, and on f. 133 {Religione Cattolica} twice and ‹de›.

## The name list f. 259r

Visible letters are compared (every name loses its first letters in the gutter in B and C). The letters use 106, 111
and 221 on this stretch.

| Entry | A | B | C | Class |
|---|---|---|---|---|
| 101 | [Al]emagna? | [..]lemagna. | [..]lemagna. | settled 2 of 3 |
| 102 | [biffé] | [..]fian?a | [..]fian?a | unsettled (not used) |
| 105 | [Amb]asciatore? | [..]mb^re | [..]mbre | settled 2 of 3 |
| 106 | Amb.re di Francia | [..]b^r. di francia | [..]b?^r. di Francia | A and B agree (used) |
| 107-110 | none | none | none | agree3: no name 107, so the parse 11 107 of f. 133 run 7 stays rejected |
| 111 | [A]mici | [..]mici | [..]mici | agree3 (used) |
| 204 | Francesi | [..]ancesi. | not copied | A and B agree |
| 206 | Gelosia? | [..]losia | [..]losia. | settled 2 of 3 |
| 210 | [?] | [..]?h^e / [..]b^e? | [..]?re | unsettled |
| 211 | Governo | [..]uerno | [..]uerno (or [..]merno) | A and B agree |
| 212 | Hollanda | [..]olandà | [..]olandà | agree3 on "-olanda" |
| 216 | none | [..]rantia | [..]rantia (or [..]nantia) | unsettled (not in A) |
| 217 | [Gu]erra? | [..]uerra | [..]uerra | settled 2 of 3 |
| 220 | Hamburgo | [..]ambio? | [..]ambio | unsettled |
| 221 | [?]landa | [..]rlanda | [..]rlanda (or [..]landa) | **unsettled (used)**: name 221 stays probable {Hollanda} |
| 224 | [?] | [..]p?s^e / [..]ys^e? | [..]yp^e? | unsettled |
| 225 | Imperio | [..]rpe?o | [..]rpe?io | unsettled |

C also sees three struck lines (one after 102, "[..]nb?e? di Francia"; two among 206-216) with no readable number.
