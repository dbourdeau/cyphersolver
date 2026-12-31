# PROTOCOL genes-1416-190-191 (31 Dec 2026, written before any sign was copied by the copyists, decoded by script or measured)
Model: genes-1416-153-3012/PROTOCOL.md (the published `targets/sfondrati1583/genova1582`); decoder scripts/lib.py unchanged.

## Pieces
- 190: AGS EST,LEG,1416,190 (PARES 3579006), Juan Andrea Doria to Philip II, Genoa, 29 Oct 1582, 6 images. Cipher on images 1-4 (pages p1-p4).
- 191: AGS EST,LEG,1416,191 (PARES 3579013), "Dup.do", the duplicate, 8 images. Cipher on images 3-6 (pages p1-p4 of the copies).
Images are private and never published. Both letters are mixed: opening and closing formulas in clear, the body in cipher.

## Known beforehand (declared)
- The author of this protocol looked at the pages of both letters at reading size and had read the published keys. He recognised the look of Cg.12 (20e, rum, hil, ful, 98=, the triangle) and turned a few signs of the first cipher line into syllables in his head ("y por lo que toca a lo de"). So the choice of Cg.12 as candidate 1 is not blind; the copies, the run and the controls are.
- `targets/sfondrato1582/NOTES.md` and our own HANDOFF of 23 Dec had already named Cg.12 as likely for 190/191, unmeasured.
- 190 bears on its back an order to decipher, "Desçifrese" or "Desçifrose" (word to be read again), and "Reçebida en Lisboa a 29 de novienbre"; no decipherment is on the images held.

## Copies
Two blind copies of 190 (A, B) and two blind copies of 191 (A, B), by four separate copyists (AI models), from enlarged strips cut at two different heights, with SIGNS.md; no key, name, language or purpose.
For each letter another blind copyist settles by shape each spot where the two copies differ or both doubt. He sees only his own letter's strips.
Agreement = agreed tokens / longer copy, summed by line. The merged copies are hashed (FREEZE-2.txt) before anything is decoded, and are never changed.

## Run (scripts/measure.py, one run, seed 20261231, 200 controls per family)
Measured text: all cipher lines of 190 (merged copy). 191 is not measured: it is the same text, so it would not be a second test.
Candidate keys, all counted: (1) Cg.12, `targets/sfondrati1583/key.tsv` + addendum of 1 Dec 2026, unchanged (K0); (2) Cp.30 = Genoa table of 1577, `targets/genova1580/key.tsv`; (3) Doria 1572, `targets/doria1572/key.tsv`; (4) Doria 1592, `targets/ibarra1592doria/key.tsv`. `idiaquez1577/doria1577` uses the same table as (2) and is not counted again. K1 = K0 + next-letter rule is descriptive.
Measures: share of signs with a value; score = mean log-probability per letter, order-4 letter model on Don Quijote; word share = part of the decoded letters covered by Spanish words of 5 letters or more (scripts/words.py). Calibration of the word share on 1416,153, already read with Cg.12: 0.371 for the key, best shuffled key 0.198.
Controls: C = consonant values permuted, V = vowel values and marks permuted (for 3 and 4: all values permuted).
**PASS for a key if ALL hold:** at least 80 % of signs valued; score above all 200 C and all 200 V; z(C) >= 4; gap over the best V >= 0.30; word share >= 0.30 and above all controls; and (inner consistency) each half of the letter, p1+p2 and p3+p4, taken alone, also has 80 % valued and a score above all its controls.
Anything else = FAIL, said as such. No second run, no softer criterion.

## 190 against 191 (after the run, descriptive)
The two merged copies are compared sign by sign. Where they differ, both images are looked at again by a blind copyist, and each place is classed: copy error of ours, or real difference between the two exemplars. Corrections go to a separate file `copies/established/` with a list; the measured copy is not touched. The reading uses the established text.

## Reading (only if a key passes)
Two independent readers of the sense, given the K1 decoding and the code-word values already published by others or by us in the repository, listed in reading/CODES.tsv with source, frozen before reading.
Grades: certain / {probable} / [restored] / not read. Two counts: strict (certain for both; a code word is never certain) and by sense (certain + probable; a code word only if its value was published before from another letter).
Threshold: 95 % of words by sense for "read". Below: "read in part" from 60 %, else "decoded, not read". Never "solved", "new", "first", "unpublished".
If no key passes: exploratory attack on the cipher text, reported as hypothesis only.

## Known gaps
Hashes stay on this machine, with no outside time stamp. Copyists, arbiters and readers are Claude models; no person checks the copies or the reading. DECODE, CODOIN, Devos 1950 are not consulted (no network).
