# PROTOCOL genes-1416-171-172 (31 Dec 2026, written before any sign was copied, decoded or measured)
Model: targets/sfondrati1583/genova1582/PROTOCOL.md (cyphersolver, origin/main 316dda9f). Decoder scripts/lib.py = targets/genova1418/scripts/lib.py, unchanged.

## Pieces
AGS EST,LEG,1416,171 (PARES 3578918): Pedro Gonzalez de Mendoza to Philip II, Genoa, 19 Dec 1582, cipher on images 1-3. AGS EST,LEG,1416,172 (PARES 3578922): its duplicate, also in cipher.
Blocks: 171 a (19 lines), b (24), c (1); 172 a (19), b (24), c (2, second one partly clear). All cipher lines are measured, none held out.
1416,158 (28 Nov 1582), five lines with cipher in a clear letter: separate, see below.

## Known beforehand (declared)
- The author of this protocol has seen the key, all cipher pages of 171 and 172 at reading size, and page 1 of 158. He recognised the look of Cg.12 and saw that the duplicate writes some signs otherwise (`14e` in one, `ve` in the other): this gave the idea of test M2. No line was decoded.
- Statistics and thresholds were tried on the published copy of 1416,153 only (CALIBRATION-153.txt).

## Tables (depot/, SHA-256 in FREEZE-1.txt), values unchanged
K0 = Cg.12, targets/sfondrati1583/key.tsv + addendum. K1 = K0 + next-letter rule (Tomokiyo), as in genova1418 lib.py. A base y or j without a right mark is the figure 7.

## Copies
For each letter two blind copyists (Claude models), independent, strips cut at different heights, SIGNS.md; no key, name, language or purpose. No copyist sees both letters. A third blind copyist settles, on the image and by shape, each spot where they differ or both doubt, for one letter, without the other letter. Merged copies hashed (FREEZE-2.txt) before anything is decoded, and never changed.

## One run (scripts/measure.py, seed 20261231), 200 shuffled keys per family (C consonants, V vowels and marks, L letters)
- M1, each letter alone, K0: PASS if signs >= 300; valued >= 80 %; score (order-4 letter model on Don Quijote) above all 200 C and 200 V; z(C) >= 4; margin over best V >= 0.30; and share of letters covered by Spanish words of 4+ letters above all 400 controls by >= 0.10.
- M2, the two letters against each other, K1: signs aligned without any key; among the places where the two letters have DIFFERENT signs (blocks of up to 4) and both sides have a value, share where both sides give the same letters. PASS if >= 20 such places, share >= 60 %, above all 400 C and L controls. (V: descriptive.)
The key applies to 171/172 if M1 passes for both letters and M2 passes. Any other outcome is said as such. No second run, no softer criterion.

## Reading (after the run)
Two independent readers of the sense, given the K1 decoding of BOTH letters side by side and the code words already published by others (reading/CODES.tsv, frozen before reading). A hole of one letter may be filled by the signs of the other: both are the same message.
Grades: certain / {probable} / [restored] / not read. A code word with a value published before is at best probable. Cancelled signs (small ring) are not words.
Counts on the cipher words of the common text: STRICT = certain for both readers. COUNT = strict + probable for both (a published code word counts; our own guess at a code word never counts). A word given by a clear copy of the SAME message would count; none is known here. Threshold 95 % (COUNT); 60-95 % "read in part"; under 60 % "decoded, not read". Never "solved", "new", "first", "unpublished".
Any value we propose for the key needs at least 2 occurrences (two places of the message, or 171/172 giving the word in syllables where the other has the code) and is listed apart, not added to a key.

## 1416,158
Two blind copies and a third copyist, same notation. Under 300 signs: no pass/fail, 2,000 controls per family, descriptive. Reading with the clear words around, two readers; same grades.

## Known gap
Hashes stay on this machine: no outside time stamp. All copyists and readers are Claude models; no person checks them.
