# Vienna, 1735 and early 1736 (BayHStA, Gesandtschaft Wien 245, 246, 253): the large French code of the Bavarian envoy Mörmann, key confirmed on words of the time and extended, four drafts of November 1735 and two fragments read in part

Status: in progress; read in part. No page yet. 962 cipher words without words above the numbers: 513 sure, 322 probable, 32 weak or supplied, 95 open. Four drafts of 9 and 12 November 1735 (Wien 246, images 042 to 060) were seen from start to end and are read in part; the two openings of Wien 245 and 253 are fragments.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien. Drafts of Franz Hannibal von Mörmann, Bavarian envoy in Vienna, to Count Törring in Munich (the name stands on Wien 245 image 101 and Wien 246 image 053), French, numbers mixed with clear text.

| Volume | Image | Date | Words above the numbers? |
|---|---|---|---|
| Wien 245, https://www.gda.bayern.de/mets/9c94c2ce-0ee4-49ec-a337-2acf186d353f | 253 | 1735 (volume) | **yes**, the whole opening |
| Wien 245 | 105 | 1735 (volume) | no |
| Wien 246, https://www.gda.bayern.de/mets/e935c4a7-3391-47ca-8ad8-6d2492d610c3 | 042 right to 048 left | Vienna, 9 November 1735, whole letter, three sheets | no |
| Wien 246 | 048 right | Vienna, 9 November 1735, whole short letter with a postscript | no |
| Wien 246 | 053 right, 054 left | Vienna, 12 November 1735, whole short letter with a postscript | no |
| Wien 246 | 055 right to 060 left | Vienna, 12 November 1735, headed "P. S.", three sheets, with a last postscript | no |
| Wien 253, https://www.gda.bayern.de/mets/5da633a8-601a-4dbb-a238-d3451df1a93a | 081 | early 1736 | no |

Two hands write the drafts of Wien 246: the first (042 right, 043 left, 053, 054, and small corrections on 044) writes 8 lying on its side, the second an ordinary 8. The two openings of Wien 245 and that of Wien 253 carry no date of their own; a draft after that of Wien 253 (image 089) is dated 1736. Images 049 to 052 of Wien 246 were not seen.

The same code is used in Wien 215, 226 and 227 (1733 and 1734), the documents of catalogue entry 582 and their neighbours. That entry stays open: its letters are not read here.

## What they say

An envoy's report of talks, not established facts. {Words in braces} are probable.

- **9 November 1735.** {Another} {courier} from France; [last] {Sunday} a {conference} at the Emperor's. The informant (O.115) says the Emperor has {resolved} to make {peace} at {any} {price} and that the {regiments} are told not to {fill} {vacant} {posts}. J.47 offers the Emperor the \*562 of the \*908 on {condition} that he {gives} [satisfaction] to e.25 and the Elector for {his} {claims} on the {lands} of u.78; the Elector {claims} {nothing} {before} the {death} of the Emperor. The {resolution} of the Emperor concerns b.16 and J.158, and, if there are {no} {sons}, b.17 and the {brother} of J.158 (the verb is in the second code).
- **12 November 1735.** He is {very} {uneasy} about his letter of the {ninth} and asks whether it was [unsealed]: the {post} {officer} {turned} it over {three} {times}. The {peace} is {in fact} made. O.115 thinks the Elector would have done {well} to have [accepted] {Flanders}. France {uses} {its} {allies} [as long] {as} she {needs} them.
- **Wien 253, image 081.** He cannot {report} anything in {time} about {these secret papers}. It is {too certain} that they do not feel {assured} here with something of France (562, second code), and that they lean to {uniting} with e.23.
- **Wien 245, image 105.** On a {project} communicated to e.91, and a memory more than thirty years old: that two [houses, second code] ought to {unite}.
- **Wien 245, image 253** (words of the time). The ministers told him that if the Emperor had lost a battle, the Elector would have "opened his scene"; he answered that the Elector wishes harm to nobody.

**Our analysis, not checked in printed works.** The peace of the drafts of November 1735 would be the preliminaries of Vienna of 3 October 1735 between the Emperor and France. The \*562 of the \*908 would suit the guarantee of the Pragmatic Sanction, and the passage on b.16, b.17, J.158 and his brother would suit the marriages of the two archduchesses with the brothers of Lorraine. Neither is counted as read. *Nocker* may be the Munich banking family Nockher.

## The code

One part, alphabetical in blocks: 16 to 49 and 50 to 84 single letters and nulls, 100 to 1399 syllables, 1400 to about 2099 words, 3000s and 4000s small words and forms of *avoir* and *être*; persons and powers have a letter before the number.

**The strokes under a figure (seen on image 253 and used here).** Strokes under the first figure drop as many letters from the start of the word: 1473 is *autrefois*, with five strokes *fois*; 4080 is *ils ont*, with three strokes *ont*. The lines of `key.tsv` give the value with its usual strokes. Strokes under the last figure drop letters from the end: 1624 with five strokes is *dernier* if the entry is *dernièrement* (our inference). A two-figure number underlined as a whole is a null.

**Alphabetical runs met in the letters:** 330 *conf*, 332 *cong*, 339 *consi*, 340 *conso*, 343 *conte*; 1624 *dernier*, 1626 *dessus*, 1628 *devant*, 1631 *dimanche*; 1713 *fils*, 1719 *Flandre*, 1720 *fort*, 1723 *France*; 4168 *je suis*, 4170 *il est*, 4173 *ils sont*, 4188 *il a été*, 4206 *il sera*, 4212 *soit*; 1343 *un*, 1344 *uni*, 1346 *voi*, 1349 *vou* (u and v are one letter); 4264 *deux*, 4265 *trois*, 4271 *neuf* (the letter it names is dated the 9th).

**A second code** stands between the writer's own brackets `/:* ... :/`; it gives German words (791 *Minister*, 822 *niemand* on image 253). It is not read here.

## Tests

Protocols, keys, copies and programs were hashed locally before each run (`verification/GEL-*.txt`); each test was run once.

| Test | Result | Controls | |
|---|---|---|---|
| 1. **Earlier key (K6, from Wien 215, 226, 227) against the words written above the numbers on Wien 245 image 253** | **75 of 81 places exact** (0.926); sure and probable values alone 61 of 63 | best of 5,000 shuffled keys 0.247; 0.444 | passed |
| 2. Key with those words added (K7), on the four openings without words | -2.151 per letter, 295 of 423 numbers with a value | best of 2,000 shuffled -2.454; z 6.9 | passed |
| the same with K6 | -2.295 | best -2.456; z 5.3 | passed |
| 3. 77 values added from the sense here, tried on older copies of Wien 215, 226, 227 (147 places, 47 values) | -1.8995; K7 alone -1.9040 | only the added values shuffled: best of 2,000 -1.9183; z 8.4 | passed |
| 4. **The key of the first commit, unchanged, on the thirteen new images of Wien 246** (no value of it comes from them) | -2.078 per letter, 839 of 1,063 numbers with a value | best of 2,000 shuffled -2.388; z 6.81 | passed |
| 5. The values added from these letters, grade C, on the older copies of Wien 215, 226, 227 (75 places, 34 values) | -1.9044; key without them -1.8980 on fewer letters | only the added values shuffled: best of 2,000 -1.9047; z 3.87 | passed, by 0.0003 |

Tests 4 and 5: protocol `verification/PROTOCOL-4.md`, hashes `FREEZE-5.txt` to `FREEZE-8.txt`, local only. Test 5 is weak evidence: few places, and the older copies have figures wrongly copied (see Key). In the list it used, 4188 was *il étoit*; the image of Wien 226 then gave *il a été*, and the key follows the image. Test 4 taken image by image: rank 1 of 201 on twelve images, rank 3 on the shortest text (054, 15 numbers).

Known before the tests: image 253 and image 105 had been looked at once, and a few agreements (1061 *que*, 382 *de*, O.140) were plain to the eye; K6 dates from 3 December 2026 and was not changed. Test 3 uses transcriptions that helped to build K6; parts of them were seen again before the test, and seven values with a possible link were left out. The model of French letters is of order 5, trained on printed French letters of the Rákóczi correspondence (early 18th century).

**Copies.** Two copies, the second by an agent without the key. On the 142 numbers of image 253 and the 431 of the other four (423 without the second code) they give the same figures everywhere; six places carry a question mark in the second copy. On the thirteen new images of Wien 246 (about 1,080 signs, clear words apart) the two copies differ at four places: the 55 written again above the line on 044, the strokes of 687 and 4077 on 056, one stroke under 953 on 048. All four were settled on the image before any decoding by program; the agent of the first copy knew the key.

## Counts

| Opening | Cipher words | Sure | Probable | Weak or supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| Wien 245, 105 | 44 | 18 | 16 | 1 | 9 | 0.409 | 0.772 |
| Wien 246, letter of 9 November | 382 | 201 | 127 | 11 | 43 | 0.526 | 0.858 |
| Wien 246, short letter of 9 November | 38 | 23 | 12 | 1 | 2 | 0.605 | 0.921 |
| Wien 246, short letter of 12 November | 36 | 24 | 10 | 0 | 2 | 0.666 | 0.944 |
| Wien 246, postscript of 12 November | 369 | 204 | 121 | 13 | 31 | 0.552 | 0.880 |
| Wien 253, 081 | 93 | 43 | 36 | 6 | 8 | 0.462 | 0.849 |

For Wien 246 the class of each word is computed from its numbers (`verification/alignment-wien246.tsv`); a passage in the second code counts as one open word.

"Sure" means that every number has grade A or B. Shares are cut, not rounded. The opening with words of the time is not counted.

## Key (`key.tsv`)

402 lines. A (105): written above the number at the time, or its null. B (33): from Wien 215, 226, 227, probable before this work. C (221): from the sense and the alphabetical order; those of the first commit were tested as a set by test 3, those of the letters by test 5; 303, 1140 and 1340 by no test. D (43): weak.

- **Ten ghosts taken out.** The first hand writes 8 as a lying 8. The older copies of Wien 215, 226 and 227 took it for 00 or 01, and the key had 700, 1005, 1201, 3002, 3012, 7500, 10005, 10015, 10100 and 41000 beside the true 78, 1085, 1281, 382, 758, 1018 and 4188. Seen again on Wien 226 image 007 for 701, 1005, 1201, 3012 and 41000; inferred for the others, whose values are the same. The older copies in `verification/older-copies` keep their figures, as hashed; new ones are in `targets/moermann1733`.
- **701** was *t* (grade A) for the same reason; in the letters it is *inf* (*inf-or-mé*, twice).
- **Values changed:** 1028 *prét* (was *pré*), 1995 *pays* (with one stroke *pay-x*), 1198 *ses* (with one stroke *se*), 930 *our* (with one stroke *ou*), 4206 *il sera*.
- **Seen again after the new copies of Wien 215, 226 and 227** (`targets/moermann1733`, 26 December 2026), each on the image and against the alphabetical order. Of these numbers only 1346 and 303 stand in the letters read here; no word changes class.

  | Number | Before | Now | On the image |
  |---|---|---|---|
  | 303 | *chez* (B) | *che* (C) | Wien 227, 010: "Lorsque ie fus hier 303. 84. b. 34"; the 8 of 84 lies on its side. Wien 246, 043: 303 with one stroke, 84, b.34, *{trouvé} {chez}* the same person. *che-z*, as 302.84 |
  | 629, now 623 | *gag* (A) | 623 *gag* (A); 629 taken out | Wien 215, 158: *gag* stands above 623, the last figure is a 3 |
  | 1140 | *ri* (D) | *roi* (C) | Wien 227, 010: 55.1140.42, *l'en-d-roi-t*; 011: 71.1140.370.531, *p-ro-cur-er*, where *roi* has a letter too many; *ri* is 1129, and 1138 is *rod*, 1141 *rom* |
  | 1340 | *voi* (A) | *visi* (C) | Wien 226, 024: 414.1340.1267.77, *des visi-te-s*; the last figure is blotted, 0 fits the order |
  | 1346 | *voy* (B) | *voi* (A) | Wien 215, 158: *voi* stands above 1346, *r* above 76; the last figure is a 6 |

  4206 and 701 were seen again too and stay: 4206 with two strokes, *s'il ne sera pas trop tard* (046); 701 with a dotted 1, no lying 8, *informé* (042, 059, and Wien 226 image 031).
- **Not settled here:** 600 *m'* (B), 1001 *re(s)*, 1680 *exprès* and 2004 *avis* (D) are not met in any of the new copies. 600 and 1001 look like 68 and 1081 misread; the four lines are kept until each place is seen again.
- **883, 884:** *No-c-ke-r* is written with 883 three times and 884 once; on 047 the second number is 12 where 54 is expected.
- **Second reader, first commit only** (`verification/second-reader/`): an agent with K7 only, without our reading, proposed values for the open numbers. It agrees on most of them. *dessus*, *rien* (1129 *ri*) and *lu* (781) are its proposals.
- **1626** was *défens* in the earlier key; the word above it on Wien 226 image 007 reads *dessus*.
- **210** on image 253 has *barb* above it, where the sentence wants the start of *interceptées*: probably a slip of the writer.
- **305** on Wien 253 has a corrected middle figure. The sense (*croit*) wants 365; it is left open in the copy.
- **55** for 56 in *j'envoye* (Wien 253) and **67** for 69 in *réponse* (Wien 246, 057) look like slips. On image 045 the writer cancelled the same 67 and put 69. 55 for 56 comes back in *passé* (042).

## Prior work

- In this repository: no key of this code. Catalogue entry 582 describes Wien 201 and 215; `research/dudout_leads_2026-12-05_issues1193_1215` announced the earlier key. The folders `moermann1698` to `moermann1726e` and `torring1718` to `torring1726` use other codes. No pull request on Wien 245, 246 or 253 was found on 26 December 2026.
- The earlier key began with an independent reading by Fable (Anthropic API, 11 November 2026), checked and extended by Brice Dudout with Claude Opus.
- **Not consulted for these volumes:** DECODE, Cryptiana, printed works on Bavaria in 1735.

## What remains

- The images not seen of Wien 245, 246 (all but 042 to 048 and 053 to 060) and 253. On small images cipher shows in Wien 245 from 089 to 157, Wien 246 on 005, 029, 041, 165, 193, 197, and Wien 253 on 017 to 029, 069 to 101, 121 to 149.
- Wien 215, 226, 227 were copied again with the lying 8 in mind in `targets/moermann1733`; its further values are not taken over here.
- A second reader without our reading for the letters of Wien 246: not done.
- Wien 235 and 254 (1734 to 1736) also have drafts without words above the numbers; their code was not checked.

## Transcription doubts

- 305 (Wien 253, 081 right, line 6) - read: open, 365 by the sense; checked: image, decode.
- J.47 (Wien 246, 045 right, line 2) - read: a looped letter with two strokes under it, then 47; checked: image.
- 2049 to 42 (Wien 246, 044 left, margin) - read: *présentement*, inserted after *rien*; checked: image; blotted.
- 290 (Wien 246, 056 left) - read: supplied, *décachetée*; checked: image, decode; a blot over the 0, no value fits.
- J.85 (Wien 246, 044 right) - read: J at the end of a line, 85 at the start of the next; checked: image.
- 1664 (Wien 245, 105 right, line 7) - read: *elle*; checked: image, decode; blotted.

## Remaining gaps

- Persons and powers with a letter before the number (e.23, e.25, e.36, e.41, e.91, e.93, b.13, b.16, b.17, b.31, b.34, b.40, u.78, u.80, u.91, u.138, u.148, O.49, O.106, O.112, O.115, O.126, J.30, J.47, J.85, J.110, J.158) and the man written 224.20.1171.1061 - blocker: workable; other pages with words above the numbers may name them.
- The second code between `/:*` and `:/` - blocker: workable; words above such numbers stand in Wien 219, 220 and 234.
- 281, 282, 372, 796, 819 with 827, 1108, 1277, 1381, 1385, 1399, 1671, 1678, 1791, 1181, 1890, 1927, 1965, 3032, 4143 and the start of Wien 246 image 057 right - blocker: workable; no sense found that fits the order.
- The other images of the three volumes - blocker: workable; not seen.
- Letters as received in Munich - blocker: needs-physical-access; not seen, may carry a decipherment.

## Escalation

- [x] siblings: Wien 215, 226, 227 have the same code; the key comes from them.
- [ ] clear-pages: not finished, one image in four seen.
- [x] known-keys: the keys of the 1698 to 1726 folders have other number ranges.
- [ ] print: not searched for these letters.
- [x] key-rebuild: 1 page of words of the time added, 77 values from the sense tested on other volumes.
- [x] retry: done on the whole letters of Wien 246, 127 new lines of key.
