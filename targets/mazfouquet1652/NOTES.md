# mazfouquet1652: Mazarin to the abbé Basile Fouquet, BnF Français 23202, f. 23 (leads 2745, 2915)

Status: read in part, open avenues (48 of 52 words of the runs left bare, 92.3%)

One letter of two pages in clear French with cipher runs. An old hand deciphered nearly all of f. 23r and about a third
of f. 23v between the lines. The runs left bare are read here, and the last of them gives the place and date:
**d'Espernay ce 5 janvier**, so 5 January 1652.

## Prior work
- The interlinear decipherment on the leaf, and a partial copy of the key at ff. 1-2 (later hand).
- Chéruel, *Lettres du cardinal Mazarin* IV (1883), no. CCXL, p. 591-592, prints an extract from the glosses, up to
  "bon ordre a l'instant", "sans indication de lieu ni de date". From the two days' halt he placed it at Rethel,
  31 December 1651. The bare runs correct this.
- Chéruel, vol. V (table of analysed letters, 5 January 1652, about p. 740), lists a letter "A l'abbé Fouquet", dated Epernay, from Aff. étr., France, t. 887, f. 4. His summary matches this letter: someone at court for important business, a halt at Epernay to wait for the cannon, men wanted for the guards. He did not connect it with no. CCXL.
  So the date and the place were already in print, and a text of the letter is held at the Affaires étrangères. That text was not seen here
  (found in the review of pull request 3141, 22 Dec 2026); it should be compared with the bare runs.
- **S. Tomokiyo, "Cardinal Mazarin and Ciphers"** (Cryptiana, 20 March 2021, modified 12 March 2025,
  http://cryptiana.web.fc2.com/code/mazarin.htm) had already rebuilt this cipher from the interlinear glosses of fr. 23202
  ("Mazarin-Fouquet Cipher (1651-1652)") and published the table. It names f. 23, "(n.d.)", as being in the same cipher
  and says its endorsement may be in another. It gives no reading of f. 23. The leads recorded no Tomokiyo hit because
  only the list unsolved.htm had been searched. The page was found on 22 Dec 2026, after our table and reading were made.
- DECODE R7893 (fr. 23203 f. 3; "The volume has many letters in the same cipher") and R7894-R7897 (ff. 67, 279, 306, 350),
  all created by Tomokiyo, status Decrypted, each linked to a key. R7894-R7897 are in other ciphers. Record pages read 22 Dec
  2026; the attached documents need a login and were not opened. None is f. 23.
- HCPortal, 22 Dec 2026: 1875 cryptograms and 319 keys searched for Mazarin, Fouquet, 23202: nothing.

## System
Letters, one- to three-figure numbers and accents. The same number has different values by accent, and each accented
series runs in alphabetical order: grave 20-55 ce co da de ... vi vo; acute 61-98 dans, en, entre, estre, fait, faire,
il, jour, luy, leur, les, maison, ment, mon, non, on, pour, par; plain 60-142 ba ... ja, li, lu, ma, na, pa, que, qui,
ra, ri, ta, va, vous, votre, voir. Single letters: h = a, d = e, m = y, x = n, p = t, q = s. Names also have numbers.
`key.tsv` gives each value with its source; those marked K rest on the ff. 1-2 copy alone.

## Agreement with Tomokiyo's table
Made independently, compared afterwards: of the 148 signs in both, 142 agree and 6 differ. Three of the six come from the
ff. 1-2 copy (20, 61, 106), and three were ours: 9 (the sign in "Bluet" is the letter g), the letter b (a guess, it is g) and 18 (l). Corrected in
`key.tsv`. His table also gives 9 = a ("a affaire"), 86 = he, 94 = ou and 129 = su, which our reading of f. 23v needs.

## Second reading, blind
A second AI reader (Claude Opus 5.6, separate agent, 22 Dec 2026) had only crops of f. 23 and the frozen table, not this
reading. `second_reading_blind.tsv`, `second_reading_table.tsv`. The 52 words of the bare runs of f. 23: **52 of 52 the
same**; the second reader marked 44 sure and 8 probable (emporter, marché, Mery, sur, ou, affaire, com-, 5). Sure for both
readers: 43. It is the same model as the first reader, so this is not a human check.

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
- f. 23v l. 11, third figure of 12[.] in the gutter - read: 129 = su, supplied from "Méry su(r) Seine"; checked: image, decode, transcription (second reader)
- f. 23v l. 6, 40 grave - read: 40 grave (pe) where "s'emporter" needs 41 grave (po), taken as a slip; checked: image, decode, transcription
- 35 with a macron, twice - read: me (et me commande; amener), the usual sign is 35 grave; checked: image, decode, transcription
- the day, 5 - read: the figure 5, though 5 is also the sign for i, since Mazarin reached Epernay on 2 or 3 January; checked: image, decode, transcription
- "M. de Gouville" - read: gloss Gouville; 80 = ga in "gardes", so Gauville is possible; checked: image, decode

## Remaining gaps
- Address leaf: `478 10 14 14 18 40 61 71 67 19 70 4 5` (48 struck), about 13 groups without accents, another system - blocker: no-key-material; too short alone
- The other ciphered leaves of the volume, not surveyed for bare runs - blocker: workable
- The copy at Aff. étr., France 887, f. 4 - blocker: needs-physical-access; not seen

## Escalation
- [x] siblings: ff. 26-27 used for the test and further values; the rest of the volume not surveyed
- [x] clear-pages: old decipherment on f. 23; the copy at Aff. étr., France 887, f. 4 not seen
- [x] known-keys: copy of the key at ff. 1-2 and S. Tomokiyo's table
- [x] print: Chéruel IV no. CCXL and V, table of 5 January 1652
- [x] key-rebuild: `key.tsv`
- [x] retry: second reading, 52 of 52 words the same. Address tried with this table: no sense

## Statistical validation (22 Dec 2026, at the write-up)
`docs/_validate.py` on the bare runs of f. 23 (`validation.tsv`, 128 signs of 60 types): **underdetermined**, the text is too short for a table of this size. The evidence is the test on ff. 26-27.

Images: Gallica btv1b9063488m, canvases 3-6, 40-42, 47-49 (not committed). Worked by Claude Opus 5.6 run by Brice Dudout;
second reading by another agent of the same model; no human check yet.
