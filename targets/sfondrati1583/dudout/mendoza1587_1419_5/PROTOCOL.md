# PROTOCOL mendoza-1587, AGS EST,LEG,1419,5 (31 Dec 2026). Written and hashed before any image of the letter was opened and before any sign was copied
Piece: Pedro (Gonzalez) de Mendoza, ambassador at Genoa, to Philip II, Genoa, 21 June 1587 (PARES 3665845, 6 images, held privately). Repository: cyphersolver, origin/main a89f48747.

## Prior readings (checked 31 Dec 2026)
Issues and pull requests searched for "1419", "Mendoza 1587", "EST,LEG,1419", "Pedro de Mendoza": no reading of 1419,5 or of its duplicate 1419,7. Catalogue line 754 is open and lists both. Minutes of 30 May 1587 (1419,53 and 78-80, titles only) announce a new cipher to the ministers in Italy. DECODE, the CODOIN and Devos (1950) were not consulted.

## Known beforehand (declared)
From the task brief, not from the images: numbers with marks; image 1 cipher, image 2 cipher then clear at the end (Marseilles, Antibes, plague), images 3-4 clear. The author has read the published tables below, and expects Cg.13 by date.

## Closed list of keys (values as published, SHA-256 in FREEZE-0.txt; nothing learnt from 1419,5)
1. cg12: Philip II's general cipher Cg.12, targets/sfondrati1583/key.tsv + addendum. This is the key of Mendoza in 1582 (PR #5643), of 160/161 (#5642) and of Doria 190/191 (#5644); same table in doria1585, olivares1585, items_5493, genova1418.
2. cp30: Cp.30, targets/genova1580/key.tsv (Mendoza 1580-1581; same table in farnese1580).
3. genoa1577: the Genoa embassy's syllabary, targets/idiaquez1577/key.tsv.
4. cg13: Cg.13 (1587), partial table, targets/mendoza1589/key_cg13_partial.tsv (about 70 syllables). Missing syllables are NOT filled in from the pattern of the table.
5. binasco1592: the same ambassador's key of 1592, targets/binasco1592/key_v2.json (same syllabary as the general cipher of 1592-93).
6. cp39: Cp.39, targets/vivas1603/key.tsv (the same ambassador in 1600).
No key is added to this list after the hash.

## Copies
Two blind copyists (Claude models), strips cut at different heights, a sheet of shapes without values, no key, name, language or purpose; a third blind copyist settles by shape each place where they differ. The sheet of shapes may be fitted to the hand after the images are opened, before any copying. The merged copy is hashed before any decoding and never changed.

## Portion held out
The cipher lines of images 1 and 2 are numbered in order. MEASURED: the second half (from line floor(n/2)+1 to the end). The first half is not decoded before the run. If the second half holds fewer than 100 signs, all lines are measured.

## Single criterion
AGREEMENT = among the signs to which the key gives a value, the share whose letters all lie in Spanish words, when the decoded text is cut into words and a word may begin and end only at a sign boundary (scripts/klib.py, frozen). There is no gloss, so the agreement is with the language, not with a known text. If a clear text of the SAME message appears on images 3-4, it is reported apart and does not replace this measure.
A key PASSES if agreement >= 0.85 AND agreement >= best of 200 keys with shuffled values + 0.30 (seed 1587). Condition of validity: the key gives a value to at least 70 % of the signs that are not letter-group code words; below that the key does not apply, whatever its agreement.
One run per key, one script (scripts/measure.py), which refuses to run twice. No second run, no softer criterion.
Calibration on four other letters (CALIBRATION.txt): the right key gives 0.848 (cg13), 0.86 (cg12), 0.93 (cp30), 0.91 (binasco1592), 0.37 or more above its best shuffled key; a wrong key never comes near 0.70 with 70 % of values. So the 0.85 level is severe for cg13 and cg12: a right key may fail it by little. Such a result will be reported as "not passed", with its figures.

## After the run
- No key passes: said as such. No ciphertext-only attack in this task; only a count of the signs (scripts/count.py), descriptive.
- A key passes: reading with grades certain / probable / [restored] / unresolved, two independent readers; words of the cipher part counted; never "read" under 95 %.
Never "new", "first", "unpublished", "solved", "100 %".
## Known gap
The hashes stay on this machine: no outside time stamp. Copyists, arbiter and readers are Claude models; no person checks them.
