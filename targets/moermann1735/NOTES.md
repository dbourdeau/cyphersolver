# Vienna, 1735 and early 1736 (BayHStA, Gesandtschaft Wien 245, 246, 253): the large French code of the Bavarian envoy Mörmann, key confirmed on words of the time and extended, four openings read in part

Status: in progress; read in part. No page yet: only one image in four of these volumes was seen, and each text is a fragment. 266 cipher words in four openings without words above the numbers: 136 sure, 84 probable, 15 weak or supplied, 31 open.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien. Drafts of Franz Hannibal von Mörmann, Bavarian envoy in Vienna, to Count Törring in Munich (the name stands on Wien 245 image 101 and Wien 246 image 053), French, numbers mixed with clear text.

| Volume | Image | Date | Words above the numbers? |
|---|---|---|---|
| Wien 245, https://www.gda.bayern.de/mets/9c94c2ce-0ee4-49ec-a337-2acf186d353f | 253 | 1735 (volume) | **yes**, the whole opening |
| Wien 245 | 105 | 1735 (volume) | no |
| Wien 246, https://www.gda.bayern.de/mets/e935c4a7-3391-47ca-8ad8-6d2492d610c3 | 045 | about November 1735 | no |
| Wien 246 | 057 | about November 1735 | no |
| Wien 253, https://www.gda.bayern.de/mets/5da633a8-601a-4dbb-a238-d3451df1a93a | 081 | early 1736 | no |

None of the five openings carries its own date. A draft between the two of Wien 246 (image 053) is dated Vienna, 12 November 1735; one after that of Wien 253 (image 089) is dated 1736.

The same code is used in Wien 215, 226 and 227 (1733 and 1734), the documents of catalogue entry 582 and their neighbours. That entry stays open: its letters are not read here.

## What they say

An envoy's report of talks, not established facts. {Words in braces} are probable.

- **Wien 246, image 057.** Someone (O.115) told him that he had {learned}, {after the arrival} of the {last courier} from France, that the {peace} is {in fact} made, and that the Emperor has had an {answer} given to France. At court here they {are waiting} for the {answer} of France.
- **Wien 246, image 045.** The {court} here has sent a {courier} to {Switzerland}; it is not known whether he {goes to} the representative of b.13. One should still {wait for} the {answer} of France. The {resolution} of the Emperor follows, partly in the second code.
- **Wien 253, image 081.** He cannot {report} anything in {time} about {these secret papers}. It is {too certain} that they do not feel {assured} here with something of France (562, second code), and that they lean to {uniting} with e.23.
- **Wien 245, image 105.** On a {project} communicated to e.91, and a memory more than thirty years old: that two [houses, second code] ought to {unite}.
- **Wien 245, image 253** (words of the time). The ministers told him that if the Emperor had lost a battle, the Elector would have "opened his scene"; he answered that the Elector wishes harm to nobody.

**Our analysis, not checked in printed works.** The peace of the drafts of November 1735 would be the preliminaries of Vienna of 3 October 1735 between the Emperor and France.

## The code

One part, alphabetical in blocks: 16 to 49 and 50 to 84 single letters and nulls, 100 to 1399 syllables, 1400 to about 2099 words, 3000s and 4000s small words and forms of *avoir* and *être*; persons and powers have a letter before the number.

**The strokes under a figure (seen on image 253 and used here).** Strokes under the first figure drop as many letters from the start of the word: 1473 is *autrefois*, with five strokes *fois*; 4080 is *ils ont*, with three strokes *ont*. Strokes under the last figure drop letters from the end: 1624 with five strokes is *dernier* if the entry is *dernièrement* (our inference). A two-figure number underlined as a whole is a null.

**A second code** stands between the writer's own brackets `/:* ... :/`; it gives German words (791 *Minister*, 822 *niemand* on image 253). It is not read here.

## Tests

Protocols, keys, copies and programs were hashed locally before each run (`verification/GEL-*.txt`); each test was run once.

| Test | Result | Controls | |
|---|---|---|---|
| 1. **Earlier key (K6, from Wien 215, 226, 227) against the words written above the numbers on Wien 245 image 253** | **75 of 81 places exact** (0.926); sure and probable values alone 61 of 63 | best of 5,000 shuffled keys 0.247; 0.444 | passed |
| 2. Key with those words added (K7), on the four openings without words | -2.151 per letter, 295 of 423 numbers with a value | best of 2,000 shuffled -2.454; z 6.9 | passed |
| the same with K6 | -2.295 | best -2.456; z 5.3 | passed |
| 3. 77 values added from the sense here, tried on older copies of Wien 215, 226, 227 (147 places, 47 values) | -1.8995; K7 alone -1.9040 | only the added values shuffled: best of 2,000 -1.9183; z 8.4 | passed |

Known before the tests: image 253 and image 105 had been looked at once, and a few agreements (1061 *que*, 382 *de*, O.140) were plain to the eye; K6 dates from 3 December 2026 and was not changed. Test 3 uses transcriptions that helped to build K6; parts of them were seen again before the test, and seven values with a possible link were left out. The model of French letters is of order 5, trained on printed French letters of the Rákóczi correspondence (early 18th century).

**Copies.** Two copies, the second by an agent without the key. On the 142 numbers of image 253 and the 431 of the other four (423 without the second code) they give the same figures everywhere; six places carry a question mark in the second copy.

## Counts

| Opening | Cipher words | Sure | Probable | Weak or supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| Wien 245, 105 | 44 | 18 | 13 | 3 | 10 | 0.409 | 0.704 |
| Wien 246, 045 | 45 | 23 | 17 | 1 | 4 | 0.511 | 0.888 |
| Wien 246, 057 | 84 | 52 | 22 | 2 | 8 | 0.619 | 0.880 |
| Wien 253, 081 | 93 | 43 | 32 | 9 | 9 | 0.462 | 0.806 |

"Sure" means that every number has grade A or B. Shares are cut, not rounded. The opening with words of the time is not counted.

## Key (`key.tsv`)

285 entries. A (108): written above the number at the time, or its null. B (39): from Wien 215, 226, 227, probable before this work. C (84): from the sense and the alphabetical order; those from the new openings were tested as a set by test 3. D (54): weak.

- **Second reader** (`verification/second-reader/`): an agent with K7 only, without our reading, proposed values for the open numbers. It agrees on most of them. *dessus*, *rien* (1129 *ri*) and *lu* (781) are its proposals.
- **1626** was *défens* in the earlier key; the word above it on Wien 226 image 007 reads *dessus*.
- **210** on image 253 has *barb* above it, where the sentence wants the start of *interceptées*: probably a slip of the writer.
- **305** on Wien 253 has a corrected middle figure. The sense (*croit*) wants 365; it is left open in the copy.
- **55** for 56 in *j'envoye* (Wien 253) and **67** for 69 in *réponse* (Wien 246, 057) look like slips. On image 045 the writer cancelled the same 67 and put 69.

## Prior work

- In this repository: no key of this code. Catalogue entry 582 describes Wien 201 and 215; `research/dudout_leads_2026-12-05_issues1193_1215` announced the earlier key. The folders `moermann1698` to `moermann1726e` and `torring1718` to `torring1726` use other codes. No pull request on Wien 245, 246 or 253 was found on 26 December 2026.
- The earlier key began with an independent reading by Fable (Anthropic API, 11 November 2026), checked and extended by Brice Dudout with Claude Opus.
- **Not consulted for these volumes:** DECODE, Cryptiana, printed works on Bavaria in 1735.

## What remains

- The images between those seen (three in four) of Wien 245, 246, 253, to join the fragments. On small images cipher shows in Wien 245 from 089 to 157, Wien 246 on 005, 029, 041, 053, 165, 193, 197, and Wien 253 on 017 to 029, 069 to 101, 121 to 149.
- Wien 215, 226, 227 with the extended key.
- Wien 235 and 254 (1734 to 1736) also have drafts without words above the numbers; their code was not checked.

## Transcription doubts

- 305 (Wien 253, 081 right, line 6) - read: open, 365 by the sense; checked: image, decode.
- J.47 (Wien 246, 045 right, line 2) - read: a looped letter with two strokes under it, then 47; checked: image.
- 1664 (Wien 245, 105 right, line 7) - read: *elle*; checked: image, decode; blotted.

## Remaining gaps

- Persons and powers with a letter before the number (e.91, e.93, e.23, b.13, b.31, u.80, u.91, u.148, O.115, O.126, J.47) - blocker: workable; other pages with words above the numbers may name them.
- The second code between `/:*` and `:/` - blocker: workable; words above such numbers stand in Wien 219, 220 and 234.
- 1399, 1927, 1791, 1181, 2008, 1028 and the start of Wien 246 image 057 right - blocker: workable; no sense found that fits the order.
- The pages between the openings - blocker: workable; not seen.
- Letters as received in Munich - blocker: needs-physical-access; not seen, may carry a decipherment.

## Escalation

- [x] siblings: Wien 215, 226, 227 have the same code; the key comes from them.
- [ ] clear-pages: not finished, one image in four seen.
- [x] known-keys: the keys of the 1698 to 1726 folders have other number ranges.
- [ ] print: not searched for these letters.
- [x] key-rebuild: 1 page of words of the time added, 77 values from the sense tested on other volumes.
- [ ] retry: not done on full letters.
