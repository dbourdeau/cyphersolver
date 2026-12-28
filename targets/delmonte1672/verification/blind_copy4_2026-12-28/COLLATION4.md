# Four-way collation with the blind fourth copy, 28 December 2026

**The copies.**

- **A**, the first copy: `../../dudout/test/RELEVE-AVEUGLE-delmonte.tsv`, made on 1 December 2026 by an AI sub-agent
  run by Brice Dudout (issue #1135) that did not have the table, frozen before the measurement.
- **B**, the blind second copy: `../blind_copy_2026-12-28/` (28 December 2026), an AI agent with no repository access
  and no key (`COLLATION.md`, 61 -> 49 of 70 sure words).
- **C**, the blind third copy: `../blind_copy3_2026-12-28/` (28 December 2026), an AI agent with no repository access,
  no key and no sight of A or B (`COLLATION3.md`, 49 -> 54 of 70).
- **D**, the blind fourth copy: the files beside this one (`t9_v128.txt` f. 110r, `t9_v131.txt` f. 113r,
  `t9_v149_left.txt` f. 130v, `t10_v260.txt` f. 259r entries 101-111 and 206-225; its notes in `README.txt`), made on
  28 December 2026 from the Foli@ IIIF images by an AI agent with no repository access, no key and no sight of A, B or
  C. The files are not edited. f. 133 (view 151) was not asked for and has one copy only, as before.

**Rule** (maintainer decision of 28 December 2026, `../../NOTES.md`, "Maintainer decisions", extended to four copies):
a place where A and B agree and neither doubts is settled, and a different reading or a doubt in C or D alone does not
unsettle it. A place where A and B differ, or where either doubts, is settled when at least two copies read it undoubted
and agree, and no other reading has as many undoubted copies; otherwise it stays unsettled. A word is sure when it was
sure before the collations and every place of its groups is settled with the value the first parse uses. A place
settled against that value leaves its word a hole. Nothing is settled by a look at the image or by the decode.

**Method.** `collate4.py` imports A, B, their doubts, the parse and the words from `../blind_copy_2026-12-28/collate.py`
and C, its doubts and the aligner from `../blind_copy3_2026-12-28/collate3.py`, unchanged; it takes D's digits as
written (ticks, bars through 4s and separators dropped, struck digits dropped, a figure written "a/b?" taken as a and
doubted), aligns every copy on A's digit string (difflib, no grouping) and classes every place. Output:
`result_collation4.txt` (`python3 -I collate4.py`).

D's doubts: every sign it marks "?" or "a/b?" and every remark that puts a digit's identity or count in question. On
f. 110 run 2 its "10?" is counted against both digits of the 10 (it changes nothing for the 0, which A and C read
undoubted). On f. 113 run 5 D writes "9:/q.?", a 9 or a q before the colon: taken as a doubted 9. On f. 113 run 9 its
remark on the letter/digit boundary of "portari9142691" is counted against the first 9. Not counted: ticks and their
positions, bars through 4s, the ";" after f. 110 run 10, "no gap seen before the final 5" (f. 110 run 9), and f. 113
run 2 "a short stroke also touches the 5", which names no other figure (A and B agree undoubted there, so counting it
would change nothing).

## Digits

22 runs, 388 digits of A, and 2 places where a copy has a digit A lacks: **390 places**.

| Class | Places |
|---|---|
| agree4 (A, B, C and D the same, none doubts) | 361 |
| A and B agree undoubted, C or D differs or doubts (still settled) | 1 |
| A and B agree undoubted, C and D agree undoubted against them (a tie) | 0 |
| settled (A and B differ or one doubts; at least two copies agree undoubted, no rival reading as many) | 20 |
| unsettled | 8 |

Of the 28 places that the three-way collation left settled two of three (17) or unsettled (11), all 17 stay settled and
3 of the 11 are settled now. D brings no new disagreement where A and B agree undoubted: the one place of that class
is still C's extra 1 in f. 110 run 2 (`401591,159`), which D, like A and B, does not have.

### Newly settled (3)

| Where | A | B | C | D | Settled | Word |
|---|---|---|---|---|---|---|
| f. 110 run 2, digit 46 | 1 * | none | 1 | 1 | 1 (C and D) | Bruxelles |
| f. 110 run 11, digit 9 | 4 * | 4 * | 4 | 4 | 4 (C and D) | la |
| f. 113 run 4, digit 25 | 1 * | 1 | 1 * | 1 | 1 (B and D) | di |

### Still unsettled (8)

| Where | A | B | C | D | Word | Why |
|---|---|---|---|---|---|---|
| f. 110 run 2, digit 37 | 1 * | 1 * | 1 * | 1 * | di | all four doubt the 1 of "10" (a hook, "lo", "io", "1o/io") |
| f. 113 run 4, digit 16 | 4 * | 4 * | 4 * | 4 * | all'Internunzio | the blotted 4 after 629: all four doubt it (4 or 9; D "a 4 written into/over a 9") |
| f. 113 run 4, digit 33 | 5 * | 5 * | 5 * | 5 | Bru{xe}lles (a hole before) | only D reads it undoubted |
| f. 113 run 4, digit 34 | 5 * | 6 | 6 * | 5 * | Bru{xe}lles (a hole before) | only B reads it undoubted (D "5/6?") |
| f. 113 run 5, digit 1 | 9 | 9 * | none (q) | 9 * | e | one undoubted 9 (A), one undoubted q (C); B and D doubt "9 or q" |
| f. 130v run 1, digit 10 | 1 * | 1 * | 1 * | 1 * | et | the 1 at the end of the strike, doubted by all four |
| f. 130v run 1, before digit 10 | none * | none * | 1 * | 1 * | et | C and D write a third 1 (11159...), both doubting it (D: "the first 1 is the long-tailed stroke: 1?") |
| f. 130v run 1, digit 18 | 5 * | 5 * | 5 * | 5 * | {temer} (a hole before) | the last digit, half in the gutter in all four |

(* = doubted.) f. 113 run 5 digit 2 (A's 1, B, C and D a colon) stays settled against A, so *e* (91) is a hole whatever
the 9 is.

## The two corrections made after the measurement

- **{mele}, f. 113 run 9.** D, like B and C, writes `portari9142691` with no 1 before the 9 (it doubts only where the
  word ends and the digits begin). Three copies are against the 1 the correction needs; {mele} stays a hole.
- **{temer}, f. 130v run 1.** D writes `1115911914 5[gutter]`, the third 1 that the correction needs, as C does, but
  doubts it ("a long 1 whose tail runs down into a loop (the loop may belong to the stroke)"), and nothing after the
  final 5, half in the gutter. Unsettled; {temer} and *et* stay holes.

## Words

| Letter | Before the collations | Two copies | Three copies | **Four copies** | Settled by the fourth copy | Holes left by the collations |
|---|---|---|---|---|---|---|
| f. 110, 6 Aug | 28 of 28 | 21 | 25 | **27** (0.964) | Bruxelles, la | di (run 2) |
| f. 113, copy of 16 Jul | 13 of 16 | 9 | 10 | **11** (0.688) | di (run 4) | all'Internunzio (run 4); e (run 5) |
| f. 130v, Oct | 7 of 8 | 6 | 6 | **6** (0.750) | - | et (run 1) |
| f. 133, 8 Oct (one copy) | 13 of 18 | 13 | 13 | **13** (0.722) | not collated | - |
| **All four** | **61 of 70** | **49** | **54** | **57 of 70 (0.814)** | 3 | 4 |

The `--lenient` choice of the three-way collation (C's dotted 1 on f. 113 run 4) no longer matters: B and D read that
1 undoubted. The words that were holes before the collations stay holes: l'{Hollanda} (name 221), Bru{xe}lles (f. 113,
the copyist's 55 47 or 56 47), {mele}, {temer}, and on f. 133 {Religione Cattolica} twice and ‹de›.

## The name list f. 259r

Visible letters are compared (every name loses its first letters in the gutter in B, C and D). The letters use 106,
111 and 221 on this stretch.

| Entry | A | B | C | D | Class |
|---|---|---|---|---|---|
| 101 | [Al]emagna? | [..]lemagna. | [..]lemagna. | [..]emagna ("l"?) | settled |
| 102 | [biffé] | [..]fian?a | [..]fian?a | [..]spa?na | unsettled (not used) |
| 105 | [Amb]asciatore? | [..]mb^re | [..]mbre | [..]mbre | settled |
| 106 | Amb.re di Francia | [..]b^r. di francia | [..]b?^r. di Francia | [..]b^r. di francia | A and B agree; C and D agree (used) |
| 107-110 | none | none | none | none (103, 104, 107-110 absent) | agree4: no name 107, the parse 11 107 of f. 133 run 7 stays rejected |
| 111 | [A]mici | [..]mici | [..]mici | [..]mici | agree4 (used) |
| 204 | Francesi | [..]ancesi. | not copied | [..]ancesi | A and B agree |
| 206 | Gelosia? | [..]losia | [..]losia. | [..]losia | settled |
| 210 | [?] | [..]?h^e / [..]b^e? | [..]?re | [..]n?be | unsettled |
| 211 | Governo | [..]uerno | [..]uerno (or [..]merno) | [..]ueino / [..]uerno | A and B agree |
| 212 | Hollanda | [..]olandà | [..]olandà | [..]olandà | agree4 on "-olanda" |
| 216 | none | [..]rantia | [..]rantia (or [..]nantia) | [..]rantia (above a struck 216 entry) | settled "-rantia" (B and D; not used) |
| 217 | [Gu]erra? | [..]uerra | [..]uerra | [..]uerra | settled |
| 220 | Hamburgo | [..]ambio? | [..]ambio | [..]ambio | settled "-ambio" (C and D), against A (not used) |
| 221 | [?]landa | [..]rlanda | [..]rlanda (or [..]landa) | [..]?landa (r/i before landa) | **unsettled (used)**: "-landa" in all four; the letter before it B r, C and D doubt; {Hollanda} stays probable |
| 224 | [?] | [..]p?s^e / [..]ys^e? | [..]yp^e? | [..]yss^e | unsettled |
| 225 | Imperio | [..]rpe?o | [..]rpe?io | [..]?eu?io | unsettled |

D also sees three struck entries (one after 102, "[..]mb^r. di francia."; one before 206 with a struck number 2?6;
one under 216, "[..]rantia" with a struck 216?).
