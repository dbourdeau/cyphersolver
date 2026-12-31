# AGS EST,LEG,1419,5: Pedro de Mendoza, Genoa, to Philip II, 21 June 1587. Test of six published keys: none passes the rule
Catalogue 754; PARES 3665845, 6 images (not included). Nothing here is a reading of the letter.

## Result (rule written and hashed first, one run, `MEASURE.txt`)
Rule: agreement >= 0.85 and >= the best of 200 shuffled keys + 0.30, with a value for at least 70 % of the signs. Measured on lines b02 to b19 (image 2), 280 signs.

| key | signs with a value | agreement | best shuffled | result |
|---|---|---|---|---|
| Cg.12 (`sfondrati1583`; Mendoza 1582) | 92.8 % | **0.800** | 0.296 | **not passed** (level under 0.85; margin +0.504) |
| Cp.30 (Mendoza 1580-81) | 81.0 % | 0.030 | 0.207 | not passed |
| Genoa 1577 | 68.5 % | 0.083 | 0.188 | not passed, does not apply |
| Cg.13, partial table (1587) | 22.1 % | 0.338 | 0.609 | not passed, does not apply |
| Binasco 1592 | 16.7 % | 0.063 | 0.553 | not passed, does not apply |
| Cp.39 | 6.7 % | 1.000 | 1.000 | not passed, does not apply |

"Agreement" is with the Spanish language, not with a known text: no gloss or clear copy is known to us. It is the share of valued signs whose letters lie in dictionary words, words being cut at sign boundaries only. On other letters the right key gave 0.85 to 0.93 (`CALIBRATION.txt`).

The run was not repeated and the rule was not softened.

## What was seen after the run (decides nothing)
- Images 3-4, same statistics (`DESCRIPTIVE-CD.txt`): Cg.12 0.815, best shuffled 0.319, 452 signs.
- Decoded with Cg.12, stretches of the text are plain Spanish, for example b12-b13 "con el gran can ci ller su pri ua do y to do su go ui er no". So we think Cg.12 is probably the cipher of this letter, though our rule was not met. That is our judgement after seeing the output, not a test result.
- **A likely cause of the shortfall is our own.** Before copying, we added to `copies/SIGNS.md` a note that a first figure shaped like a v is a 2. Several signs copied as 23 look, from the sense, like 13 (`mer ca du bli as`, `di ne blo`). The copy was frozen, so it was neither corrected nor measured again, and we give no corrected figure.
- The minutes of May 1587 (1419,53 and 78-80, known to us by title only) announce a new cipher to the ministers in Italy. Nothing here shows that it was in use in this letter.

## Next step
Lines b02 to b19 and images 3-4 have been measured and cannot serve again as a held-out test. Lines a01 to b01 (image 1 and the first line of image 2) have been neither decoded nor measured. They, or the duplicate EST,LEG,1419,7 (PARES 6706518, which we do not have), could serve for a new test: fresh copies with a corrected sheet of shapes, and a new rule hashed before.

## Copies
67 lines, 1,024 signs, 265 different, 109 seen once (`COUNT.txt`). Two blind copyists, strips cut at different heights. The script counts 954 of 1,030 tokens as agreed (92.6 %); of the 52 spots sent to the arbiter, 15 are real differences and 37 are signs both doubted or pairs checked for spacing. Both copyists are the same model and tend to doubt the same signs, so their agreement does not measure accuracy.

## Deviations and limits
- The brief called images 3-4 clear text; they hold 31 lines with cipher. `AMENDMENT-1.md` (before copying) adds them without changing the measured portion. It names that portion "b01-b18 and b19, lines 19 to 36" by a slip: lines 19 to 36 are b02 to b19, as the script and the original rule have it.
- Neither copyist made the full second pass asked for. The arbiter opened 34 of 56 strips of the second cut; eight spots rest on one cut alone and eight tokens stay doubtful.
- The measure was tuned on four other letters before the protocol was hashed; the two Cg.13 letters used are those the partial table was built from.
- The word lists are not included (Don Quijote text; the Spanish dictionary of LibreOffice; a local word list; published clear texts of this repository), nor the copied key tables: hashes in `FREEZE-0.txt`.
- The hashes have no outside time stamp. DECODE, the CODOIN and Devos (1950) were not consulted. Copyists and arbiter are Claude models; no person has checked the copies.

Credits: tttzqw (Cg.12 table); S. Tomokiyo (Cp.30 and Cg.13 tables as published on Cryptiana). Origen de los datos: Ministerio de Cultura (PARES, Archivo General de Simancas).
