# mazfouquet1652: Mazarin to the abbé Basile Fouquet, BnF Français 23202, f. 23 (leads 2745, 2915)

Status: in progress (bundle prepared 22 Dec 2026; no write-up page yet)

One letter of two pages in clear French with cipher runs. An old hand deciphered nearly all of f. 23r and about a third
of f. 23v between the lines. The runs left bare are read here, and the last of them gives the place and date:
**d'Espernay ce 5 janvier**, so 5 January 1652.

## Prior work
- The interlinear decipherment on the leaf, and a partial copy of the key at ff. 1-2 (later hand).
- Chéruel, *Lettres du cardinal Mazarin* IV (1883), no. CCXL, p. 591-592, prints an extract from the glosses, up to
  "bon ordre a l'instant", "sans indication de lieu ni de date". From the two days' halt he placed it at Rethel,
  31 December 1651. The bare runs correct this.
- DECODE R7894-R7897 (ff. 67, 279, 306, 350) are other letters of the volume, recorded as solved; the DECODE records
  were not opened for this work, and whether a key is attached to them was not checked. `known.py`, leads.json and two
  web searches (22 Dec 2026) found no reading of f. 23v.

## System
Letters, one- to three-figure numbers and accents. The same number has different values by accent, and each accented
series runs in alphabetical order: grave 20-55 ce co da de ... vi vo; acute 61-98 dans, en, entre, estre, fait, faire,
il, jour, luy, leur, les, maison, ment, mon, non, on, pour, par; plain 60-142 ba ... ja, li, lu, ma, na, pa, que, qui,
ra, ri, ta, va, vous, votre, voir. Single letters: h = a, d = e, m = y, x = n, p = t, q = s. Names also have numbers.
`key.tsv` gives each value with its source; those marked K rest on the ff. 1-2 copy alone.

## Test
Table frozen before ff. 26r-27r (letter of Sedan, 26 Dec 1651) were opened, then measured once against the old glosses
(`measure/`). Criterion fixed in advance: at least 0.85 and at least best control + 0.30, on runs whose signs are all
in the table. Result: **0.928** on 15 runs, 149 letters; best of 200 permuted tables 0.309. All 50 runs, missing signs
counted as errors: 0.712 (309 of 363 signs in the table). With f. 23 values only: 0.905 on 7 runs, 62 letters.
Limits: the same reader saw cipher and gloss on one image; the ff. 1-2 copy may itself come from these glosses; the
freeze is a local hash, not lodged outside the machine; f. 23 was read before the freeze and is not evidence of the test.
The values marked H were added after the measurement.

## Reading
`f23_bare_runs.tsv` (each bare run, value by value) and `f23_reading.txt` (whole letter).
Independent support: Mazarin entered Epernay on 2 or 3 January 1652 by the chronologies found on the web, which fits a
two-day halt and a letter of the 5th; Novion and Bailleul are named with the presidents "au mortier".
Also read: f. 27r, "M. le mareschal de l'Hospital", bare on the leaf.

## Transcription doubts
- f. 23v l. 11: third figure of 12[.] is in the gutter; 129 = su is supplied from "Méry su(r) Seine".
- f. 23v l. 6: 40 grave (pe) where "s'emporter" needs 41 grave (po): taken as a slip.
- 35 with a macron read as "me" twice (et me commande; amener); the usual sign is 35 grave.
- "M. de Gouville": 80 = ga in "gardes", so Gauville is possible; the gloss has Gouville.

## Remaining gaps
- Address leaf: `478 10 14 14 18 40 61 71 67 19 70 4 5` (48 struck), about 13 groups without accents, another system. No key found; too short alone.
- The other ciphered leaves of the volume were not surveyed for bare runs.

## Escalation
Key copy, glosses of the same letter, glosses of the sibling letter ff. 26-27: used. Address tried with this table: no sense.

Images: Gallica btv1b9063488m, canvases 3-6, 40-42, 47-49 (not committed). Worked by Claude Opus 5.6 run by Brice Dudout;
no second reader yet.
