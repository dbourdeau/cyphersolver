# PROTOCOL mendoza-1587, duplicate AGS EST,LEG,1419,7 (31 Dec 2026). Written and hashed before any sign of 1419,7 was copied, decoded or measured
Piece: second exemplar of the letter of Pedro de Mendoza to Philip II, Genoa, 21 June 1587 (PARES 6706518, images 1-4, held privately; images 5 and after not taken). The first exemplar, 1419,5, was tested in `mendoza1587_1419_5` (pull request #5665): six keys, none passed; Cg.12 gave 0.800 for 0.85.

## Prior work (local copy of the repository, origin/main a89f48747, and local branches; no network)
Searched for "1419,7", "1419,5", "6706518", "Mendoza 1587", "#5665". Catalogue 754 lists both items as open. No reading of 1419,7 found; 1419,5 only in our own #5665. Letters of the same ambassador and others in Cg.12 are in `sfondrati1583` and `genova1418`. Issues and pull requests on GitHub were not searched again today. DECODE, the CODOIN and Devos (1950) were not consulted.

## Known beforehand (declared)
The author has read the published key tables and the results of #5665, and has looked at the images of both exemplars to write the sheet of shapes (`SHEET-EVIDENCE.md`). He has decoded nothing of the portion held out. In #5665 this same portion was copied but neither decoded nor measured.

## Copies
Corrected sheet `copies/SIGNS.md`, no values. Two blind copyists (Claude models), strips cut at different heights; a third blind one settles by shape the places where they differ. None is told the key, the name, the purpose, the old copy, or that the sheet was changed. They cannot help seeing some clear Spanish words, and the folder name. The merged copy is hashed before any decoding and never changed.
Blocks: a = image 1 (18 lines), b and c = image 2 (14 and 5), d and e = image 3 (10 and 3), f = image 4 (12).

## Portion held out
Same text as lines a01 to b01 of 1419,5: lines a01 to a15 of 1419,7, and a16 up to the sign that stands two places before the number 58 (`scripts/portion.py`; if no 58 is copied in a16, its last four signs are left out).

## Single criterion
AGREEMENT as in #5665, same code (`scripts/klib.py`, same hash): among the signs to which the key gives a value, the share whose letters all lie in Spanish words, words being cut at sign boundaries only. There is no known clear text of this message, so this is a measure against the language, not against a text.
PASS if agreement >= 0.85 AND agreement >= best of 200 keys with shuffled values + 0.30 (seed 1587) AND the key gives a value to at least 70 % of the signs that are not letter groups.
Keys: Cg.12 (`sfondrati1583/key.tsv` + addendum, as published), which decides; then Cp.30, the only other key that gave a value to 70 % of the signs in #5665. The other four did not apply there and are not run again.
One run of `scripts/measure.py`, which refuses to run twice. No second run, no softer criterion, no change of the copy, the sheet or the key after it.
The level is severe: on another letter, the right key Cg.12 passed in 8 of 12 windows of ten lines (CALIBRATION.txt of #5665). A fail by little will be given as "not passed".

## The two exemplars against each other (no key)
`scripts/versions.py`, run once after the copy is frozen and before the measure: the old copy of 1419,5 (1,024 signs, old sheet) aligned with the new copy. Cost 0 for the same token, 0.4 for the same base, 1 for another, 0.6 for a missing sign. Given: share of facing pairs with the same token, the same base and right mark, the same base; and what faces each base 23 of the old copy. Control: the same alignment with the new signs in random order, 20 draws. No level is set: homophones and slips are expected, since each exemplar was enciphered or copied apart. If the sheet is right, most old 23 should face a 13; if most face a 23, that will be said.

## After the run
Descriptive figures (`scripts/after.py`), which decide nothing: the rest of 1419,7, and the old frozen copy of a01-b01.
If Cg.12 passes: "the published key Cg.12 meets our rule on this portion". No reading is claimed here.

## Known gap
The hashes stay on this machine, without an outside time stamp. Sheet writer, copyists and arbiter are Claude models; no person checks them.
