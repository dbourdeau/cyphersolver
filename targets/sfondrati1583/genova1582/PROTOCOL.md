# PROTOCOL genes-1416-153 (30 Dec 2026, written before any sign was copied, decoded or measured)
Model: targets/genova1418/PROTOCOL.md (cyphersolver, commit 530411d4ee8); decoder scripts/lib.py taken from there unchanged.

## Piece
AGS EST,LEG,1416,153 (PARES 6713199): Pedro Gonzalez de Mendoza to Philip II, Genoa, 28 Nov 1582. 4 images; only 01 and 02 are held locally and were opened. Images are private and never published.
Cipher: image 01, one block (12 lines, label P1); image 02, two blocks (8 lines and 6 lines, labels P2 and P3). 26 lines.

## Known beforehand (declared)
- The author of this protocol opened both images at reading size, after reading the published Cg.12 key, and recognised its look (20e, 58-type underlined numbers, letter groups). No line was decoded.
- Our file genes-1565/HANDOFF.md (28 Oct) had looked at the shapes and set the 1577 Genoa table aside for this letter. An image-only note of 30 Dec named Cg.12 as likely, untested.

## Portion
All 26 cipher lines are measured, nothing left out. There is no exploration portion, so no value, rule or shape may be learnt from this letter before the run.

## Tables (depot/, SHA-256 in FREEZE-1.txt), values unchanged
- K0 = Cg.12, targets/sfondrati1583/key.tsv + key_addendum_2026-12-01.tsv. **K0 alone decides.**
- K1 = K0 + next-letter rule, as in genova1418 lib.py. Descriptive.
- Rival: Cp.30, targets/genova1580/key.tsv with its own decoder. Descriptive.
- Written forms, fixed now: a base y or j WITHOUT a right mark is the figure 7 (genova1418/SIGNS.md already says that 7 can look like y); with a right mark it stays a letter. Applied to all keys and all controls.

## Copies
Pass 1 and pass 2: two blind copyists (AI models), independent, given enlarged strips of the cipher blocks cut at different heights, and SIGNS.md; no key, name, language or purpose.
A third blind copyist settles each spot where they differ or both doubt, on the image, by shape. Agreement = agreed tokens / longer copy, summed by line. Doubtful signs keep their mark `?`.
The merged copy is hashed (FREEZE-2.txt) before anything is decoded, and never changed.

## One run (scripts/measure.py, seed 20261230)
Score = mean log-probability per letter, order-4 letter model on Don Quijote. Controls: C = consonant values permuted, V = vowel values and marks permuted, 200 keys each.
**PASS if ALL hold for K0**: at least 80 % of signs valued; score above all 200 C and all 200 V; z(C) >= 4; gap over best V >= 0.30. If fewer than 300 signs: 2,000 per family and the short-text rule of genova1418.
Anything else = FAIL, said as such; no second run, no softer criterion.

## Reading (after the run)
Two independent readers of the sense. They get the K1 decoding plus the code-word values already published by others (issues 5493 and 5498, sfondrato1582, genova1418), listed in reading/CODES.md with source, frozen before reading.
Grades: certain / {probable} / [restored] / not read. Two counts: strict (certain for both readers, a code word never certain) and by sense (certain + probable; code words only if their value was published before from another letter).
Period-clear rule: a word given by a clear of the time counts as read only if written above the cipher or in a clear copy of the SAME message. None is on images 01-02.
Threshold: 95 % of words by sense. Below: "read in part" from 60 %, else "decoded, not read". Never "solved", "new", "first", "unpublished".

## Known gap
Hashes stay on this machine: no outside time stamp.
