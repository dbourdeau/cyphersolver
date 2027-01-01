# AGS EST,LEG,1419,7: duplicate of Pedro de Mendoza's letter to Philip II, Genoa, 21 June 1587. Second test of Cg.12: not passed (0.832 for 0.85)
Catalogue 754; PARES 6706518, images 1-4 (not included; images 5 and after not taken). The other exemplar, 1419,5, is in `mendoza1587_1419_5` (pull request #5665). Nothing here is a reading of the letter.

## Result (rule written and hashed first, one run, `MEASURE.txt`)
Rule: agreement >= 0.85, and >= the best of 200 shuffled keys + 0.30, with a value for at least 70 % of the signs. Measured on lines a01 to a16 (part) of image 1, 276 signs: the text of a01-b01 in 1419,5, which had been neither decoded nor measured.

| key | signs with a value | agreement | best shuffled | result |
|---|---|---|---|---|
| Cg.12 (`sfondrati1583`), which decides | 93.1 % | **0.832** | 0.346 | **not passed** (level under 0.85; margin +0.486) |
| Cp.30 (`genova1580`) | 81.8 % | 0.053 | 0.283 | not passed |

"Agreement" is with the Spanish language, not with a known text: we know of no clear text of this message. It is the share of valued signs whose letters lie in dictionary words, words being cut at sign boundaries only. The other four keys of #5665 gave a value to under 70 % of the signs there and were not run again. The run was not repeated and the rule was not softened.

## The corrected sheet of shapes
The old sheet told the copyists that a first figure shaped like a v is a 2. The new one says: narrow v or hook without a flat foot = 1; curved head with a flat foot = 2; judge each case. The reasons, taken from shapes, are in `SHEET-EVIDENCE.md`.
**Check by the other exemplar, no key used** (`VERSIONS.txt`): of the 28 signs with base 23 in the old copy, 23 face a 13 in the new copy, one a 23, one a 15, and three have no partner.
**Effect on the result: next to none on this portion.** The old copy of the same text in 1419,5, made with the old sheet, gives 0.829 (measured afterwards, descriptive). So the wrong sheet does not explain the shortfall here, contrary to what #5665 supposed for its own portion.

## The two exemplars against each other (no key, `VERSIONS.txt`)
| | facing pairs | same token | same base and right mark | same base |
|---|---|---|---|---|
| whole letter | 953 | 85.5 % | 88.9 % | 91.3 % |
| held-out portion | 271 | 83.8 % | 87.1 % | 88.6 % |

With the signs in random order, at most 18.2 % same token (20 draws). 71 signs of 1419,5 and 87 of 1419,7 have no partner. The figures mix three things: true differences between the exemplars, copying errors on either side, and the change of sheet. Ten times a `{` of 1419,5 faces a 17 of 1419,7; Cg.12 gives both the same value (y).

## Seen after the run (decides nothing)
- Rest of 1419,7, 746 signs: Cg.12 0.861, best shuffled 0.293 (`DESCRIPTIVE.txt`). It is above 0.85, but it is the same text as lines already measured in 1419,5, so it is no held-out test.
- Under Cg.12 stretches of the held-out portion are plain Spanish: a07 "que en la di cha ci u da d", a15 "lle go a lon dres".
- **Our judgement, not a test result:** Cg.12 is probably the cipher of this letter. The rule was not met in either test.
- **Hypothesis, not tested:** 19 signs of the portion have no value (letter groups with marks, numbers such as 51, 57, 62 and 95, doubtful signs). They cut the text into short pieces, which this measure counts badly. On another letter the right key Cg.12 passed in only 8 of 12 windows of ten lines (`CALIBRATION.txt` of #5665).

## Copies
62 lines, 1,040 tokens, 262 different, 106 seen once (`COUNT.txt`). Two blind copyists, strips cut at different heights: 960 of 1,046 tokens agreed (91.7 %). Of the 60 spots sent to the blind arbiter, 24 are real differences, 12 are signs both doubted, 24 are pairs checked for spacing. 22 signs stay doubtful. All are the same model, so their agreement does not measure accuracy.

## Deviations and limits
- The writer of the corrected sheet is not blind: he knew the key tables and the suspicion about 13 from #5665. One of his five pairs (b10) was not checked again at high enlargement.
- The protocol says the copyists are not told that the sheet was changed. In fact `SIGNS.md` contains the words "corrected sheet" and names `SHEET-EVIDENCE.md`; they were told to open neither that file nor any other, and report that they did not.
- The folder name (Mendoza, 1587) and some words in clear Spanish were visible to copyists and arbiter.
- Copyist A had not finished its second pass. After hashing, and before any comparison, it was asked to finish it (`AMENDMENT-1.md`, `copies/A2`); seven signs or doubt marks changed.
- The brief of copyist A announced strips f/s04 which do not exist; its three strips of that block show all 12 lines.
- The arbiter answered one spot "(nothing) 7!", which the merging script kept as a token in line f01. The frozen copy was not touched, so the true count is 1,039. The line is outside the measured portion.
- The source note kept with the images says "images 1-2" in one line and "images 1 to 4" in the next; four images were received and their hashes agree.
- Issues and pull requests on GitHub were not searched again on that day (no network). DECODE, the CODOIN and Devos (1950) were not consulted.
- Not included: images, word lists, key tables and the old copies (hashes in `FREEZE-0.txt`; the old copies are in #5665). The hashes have no outside time stamp.
- Sheet writer, copyists and arbiter are Claude models; no person has checked the copies.

## Next step
All cipher lines of both exemplars have now been measured, so neither can give another held-out test under this measure. A clear copy of the message, or the reply to it, would allow a test against a text.

Credits: tttzqw (Cg.12 table); S. Tomokiyo (Cp.30 table as published on Cryptiana). Origen de los datos: Ministerio de Cultura (PARES, Archivo General de Simancas).
