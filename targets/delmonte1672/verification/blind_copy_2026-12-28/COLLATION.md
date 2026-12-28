# Collation of the blind second copy, 28 December 2026

**The first copy.** `../../dudout/test/RELEVE-AVEUGLE-delmonte.tsv` (29 runs, 467 digits) was made on 1 December 2026 by
an AI sub-agent run by Brice Dudout (issue #1135) that **did not have the table**, and was frozen before the
measurement (`MANIFEST-v1.sha256`, RFC 3161 token of 1 Dec 2026). It was not made by anyone who knew the key: the
agent that ran it had decoded run 1 of f. 110 ("alle gioie") while surveying the volume, which the pre-registration
declares, but the transcriber had no table. The two corrections made after the measurement, {mele} (f. 113 run 9)
and {temer} (f. 130v run 1), were made by the main agent, who knew the table and the expected sense; they are not
part of the first copy. The first copy lists its doubts in its column `incertitudes`.

**The blind copy.** The files beside this one (`t9_v128.txt` f. 110r, `t9_v131.txt` f. 113r, `t9_v149_left.txt`
f. 130v, `t10_v260.txt` f. 259r entries 101-111 and 204-225; its notes in `README.txt`) were made on 28 December 2026
from the Foli@ IIIF images by an AI agent with no repository access, no key and no reading. They are not edited. The
copy keeps the digits as written, without grouping, and copies the clear text of the three pages in full.

**Method.** `collate.py` compares the digit strings of each run (difflib, no grouping), then maps every difference and
doubt onto the groups of the first parse (`../../dudout/decryption.txt`) and the words of the reading
(`../../dudout/reading_1672.md`). Output: `result_collation.txt`.

**Rule** (as servin1923 and trevino1878, "two copies"): a cipher word is sure only if it was sure before this
collation and every digit of its groups is the same in both copies and doubted in neither. A digit that differs, that
one copy lacks, or that either copy doubts makes its word a hole. Nothing was settled by a look at the image or by the
decode. Doubts counted: every sign the first copy lists under `incertitudes`, unless the entry itself calls the sign
clear ("lisibles", "forme habituelle", "pas lu comme biffure"); every remark of the blind copy that puts a digit's
identity or the number of digits in question ("?", "or", "could be", "uncertain"), not its remarks on ticks below the
line, spacing or the crossbar of the 4. Three entries of the first copy were not counted as figure doubts: f. 113 run
2 (digits 3-4 "lisibles"), f. 113 run 7 ("pourrait être une date", which asks whether 1773 is cipher, not what its
digits are) and f. 130v run 1 ("11182 interlinéaire supposé remplacer le biffé", its place, which the blind copy
sees the same way).

## Digits

22 runs compared (f. 110 runs 1-11, f. 113 runs 1-9, f. 130v runs 1-2), 388 digits of the first copy.

| Letter | Runs | Digits (A) | Same, undoubted | Differ | Doubted, same in both |
|---|---|---|---|---|---|
| f. 110, 6 Aug 1672 | 11 | 235 | 221 | 1 | 13 |
| f. 113, copy of 16 Jul 1672 | 9 | 113 | 102 | 2 | 9 |
| f. 130v, Oct 1672 | 2 | 40 | 38 | 0 | 2 |
| **Three letters** | **22** | **388** | **361** | **3** | **24** |

The blind copy has no digit the first copy lacks. 14 of the 22 runs agree digit for digit with no doubt in either copy.

### The three differences

| Where | First copy | Blind copy | Word | Note |
|---|---|---|---|---|
| f. 110 run 2, digit 46 | `...4 7 1 9 1...` | `...4 7 9 1...` | Bruxelles | the first copy notes a dot above this 1; the blind copy has no digit there. With it, 71 91 = x e |
| f. 113 run 4, digit 34 | `...9 9 4 5 5 4 7...` | `...9 9 4 5 6 4 7...` | Bru{xe}lles | already a hole (the copyist's "ne s" for "xe", read 5 5 4 7 by Brice Dudout on 19 Dec 2026); the first copy itself noted "55 ou 56 ou correction" and the blind copy doubts the 5 before |
| f. 113 run 5, digit 2 | `9 1 9759144525` | `9: 9759144525` | e (prelato) | the first copy read the sign as 1 and noted "1 ou :"; the blind copy reads a colon |

### Doubts (24 digits, the same in both copies)

- f. 110 run 2: the 2s of 659224 (blind: "two or three 2s"); 10 in 441016 (first: both 1s "petit crochet"; blind:
  "looks like lo").
- f. 110 run 9: 99 of 469901 (first: "deux 9 (pas trois)").
- f. 110 run 11: 454454 (blind: "count of 4s: 3 or 4"; first: possible overwrite 5 -> 4 of the fourth digit).
- f. 113 run 1: the 1 of 949159 (first: "peut être le crochet du 5").
- f. 113 run 4: the 1s of 0159159 (first), the 4 of 629[4]9 (both), the 1s of 441101 (first: "petit crochet"), the 5
  of 9945 (both).
- f. 113 run 5: the first 9 (blind: "or q: abbreviation?").
- f. 113 run 9: the sign before 9142691 (first: i of the clear word, or a 1).
- f. 130v run 1: the 1 after the struck segment (first: a long stroke before it, not counted; blind: "may be part of
  the strike's end stroke"); the 5 at the gutter (first: "5 ou 9"; blind: "further digits may be lost").

## The two corrections made after the measurement

- **{mele}, f. 113 run 9.** The blind copy reads the clear word as *portarli* and the digits as **9142691**, with no
  1 before them; "14 sure". It agrees with the first copy's chosen reading, not with the correction 19 14 26 91, which
  needs a 1 that neither copy writes. {mele} stays a hole (it does not become sure).
- **{temer}, f. 130v run 1.** The blind copy reads **2120 [struck] [11182 above] 11591191 45 / 0026695550 4654**, the
  same final digits as the first copy, and doubts the first 1 after the strike and digits lost at the gutter. The
  correction 11 15 91 19 14 5[9] needs a third 1 before 1159 and a 9 in the binding; neither copy writes them. {temer}
  stays a hole, and *et* before it becomes one.

## Words

| Letter | Before | After | Words that become holes |
|---|---|---|---|
| f. 110 | 28 of 28 | 21 of 28 (0.750) | consegnate, di, Bruxelles (run 2); visita (run 9); lui, la, mano (run 11) |
| f. 113 | 13 of 16 | 9 of 16 (0.563) | Anversa (run 1); all'Internunzio, di (run 4); e (run 5) |
| f. 130v | 7 of 8 | 6 of 8 (0.750) | et (run 1) |
| f. 133 | 13 of 18 | 13 of 18 (0.722) | not collated: no blind copy |
| **All four** | **61 of 70** | **49 of 70 (0.700)** | 12 |

Sensitivity: if the first copy's shape remarks with no alternative named ("petit crochet", "point au-dessus",
"deux 9 (pas trois)") were not counted as doubts, f. 113 *di* and f. 110 *visita* would stay sure (51 of 70, 0.729;
f. 113 10 of 16). The tier result below does not change.

**f. 133** (view 151, 18 cipher words) has no blind copy; it was not asked for. Its words keep one copy only. README
Conventions carry no rule that a word needs two copies (the read bar counts holes from the reading; the "Doubtful
signs" rule of 20 Nov 2026 asks that each doubt be settled against "the image", "the decoded text" and "an
independent transcription where one exists"). The two-copy rule is a target-level rule, applied, as on trevino1878
(its first four telegrams) and seggerde1540 (R01-R10), only where a second copy exists; f. 133 stays at 13 of 18 with
that limitation disclosed.

## The name list f. 259r (entries 101-111, 204-225)

| Code | First transcription (`nomenclator_f259.json`) | Blind copy | Agree |
|---|---|---|---|
| 101 | [Al]emagna? | [..]lemagna | yes |
| 102 | [biffé] | [..]fian?a | no (blind reads a word under the leader line, "probably the dash") |
| 105 | [Amb]asciatore? | [..]mb^re | yes |
| 106 | Amb.re di Francia | [..]b^r. di francia | yes |
| 103-104, 107-110 | none | absent from the column | yes: nothing between 106 and 111, so no name 107 |
| 111 | [A]mici | [..]mici | yes |
| 204 | Francesi | [..]ancesi | yes |
| 206 | Gelosia? | [..]losia | yes |
| 210 | [?] | [..]?h^e or [..]b^e? | not read in either |
| 211 | Governo | [..]uerno | yes |
| 212 | Hollanda | [..]olandà | yes |
| 216 | none | [..]rantia, over a struck line | the blind copy has an entry the first does not |
| 217 | [Gu]erra? | [..]uerra | yes |
| 220 | Hamburgo | [..]ambio? | no |
| 221 | [?]landa | [..]**r**landa | no: the blind copy reads r before -landa; the second round of 28 Dec read "[..]landa, the stroke before landa perhaps an l" (not blind) |
| 224 | [?] | [..]p?s^e or [..]ys^e? | not read in either |
| 225 | Imperio | [..]rpe?o | no |

The codes the reading uses here, 106 and 111, agree. **221** stays probable at most: the blind copy's "rlanda" does
not support the l of "[Ho]llanda"; by letters it would suggest *Irlanda*, which the alphabetical place (before 225)
and the clear text ("alle quali si è ridotta l'[221]", Amsterdam named in the same letter, July 1672) do not favour.
It was a hole before and stays one. The absence of 107-110 in both copies confirms that the parse 11 107 of f. 133 run
7 has no name to stand on.

## Clear text

The blind copy transcribes the clear text of ff. 110r, 113r and 130v in full; it was not transcribed in this folder
before. It agrees with the clear words noted beside the runs by the first copy, with two differences, both on f. 113:
after run 4 it reads *in un cofanetto* (the first copy: *in un scrignetto*), and after run 8 and before run 9 it reads
*portarli* (the first copy: *portarsi* and *portar(s)i*; the main agent: *portar* + {mele}). The clear text is not
counted; the reading now gives both copies at these two places.

## What would settle the new holes

A third blind copy of the 27 digits listed above (3 that differ, 24 doubted) (`result_collation.txt`), made without the key, the decodes or the
readings, or a person reading those digits on the Foli@ images (t. 9 views 128 and 131, 149) or on the original at
Montpellier. Nothing outside the images is needed: the gaps are workable.
