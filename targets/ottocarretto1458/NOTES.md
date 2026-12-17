# ottocarretto1458: five cipher letters of Francesco Sforza to his ambassador in Rome, Otto del Carretto (DECODE R5486, R5487, R5530, R5448, R5449), read with the key in Cremona, ms. Albertoni 97, f. 69v (catalogue 2640 and 2406)

Status: in progress (write-up owed). **Read in part, open avenues** at write-up (863 cipher words, 19 holes: 97.8%; method: read after matching with key from external sources): R5486, R5487, R5530 and R5449 are read; R5448 is read in part (burnt top: row 1 lost, rows 2-11 fragments, 0.948). Contributed: the sign lists, key table, readings and translations are by Jakub Frąckiewicz (issues #2568 and #2569, 17 Dec 2026), made with one AI-assisted reader (Claude); there is no blind second transcription of any letter. Folded in here on 17 Dec 2026 by an intake agent for the maintainers. The year in the folder name is inferred: two letters fall in summer 1458, the others are undated.

**Result first.**
- **Reading.** Five letters of the Duke to Otto in connected chancery Italian with English. Measured on our reading files (`reading_r*.md`, clear words left out): R5486 159 cipher words, 1 hole; R5487 179, 2; R5530 80, 0; R5449 192, 2; R5448 253, 14 (0.948: row 1 lost, rows 2-11 fragments). Together 863 words, 19 holes: 0.978.
- **Key.** The sheet "Cum d. Otone de Carreto" (the contributor: "Cum domino Ottone de Carreto"), Albertoni 97 f. 69v (DECODE R2853, image P82, left page): one to three signs a letter, a table of vowel-consonant groups (*ab* ... *ux*), word signs (*qua, che, per, non*, *nuy*, *vuy*), names (Papa, Collegium, La S.ta soa, Rex aragonum, Dux Mutine ...) and nulls. The issue review saw the sheet and spot-checked a to g against the table.
- **A check from outside the project.** Under R5530 a hand of the time wrote the plain text (`outside_KubaFracek_2026-12-17/clear_r5530.txt`). The decode from the register key agrees with it at 0.914 (difflib ratio over letters); the best of 200 shuffled keys reaches 0.341 (review) or 0.326 (contributor). The contributor used the old decipherment as a check after reading, not to build the key. The catalogue's "no decipherment on the leaves" is wrong for R5530.
- **Reproduced.** Our decoder (data files only; his code not run) gives his edition from every sign list with no departing row (`decryption_r*.txt`).

## The documents
- **R5486** (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 12): postscript on the Pope, King Alfonso and Siena; to be shown with the bishop of Pavia (Giovanni Castiglioni) to the Pope; 17 rows.
- **R5487** (cart. 1598 no. 13): the cardinals of Fermo (Domenico Capranica, d. Aug 1458) and Colonna, and Bologna; 18 rows.
- **R5530** (cart. 1598 no. 56): Guido da Risignono and the Duke of Modena (Borso d'Este) in the matter of Count Jacopo (Piccinino); 9 rows; addressed "Dux Mediolani etc. Papie Angleriaeque comes ac Cremone dominus", countersigned Cichus; the contemporary decipherment under it.
- **R5449** (cart. 1597 no. 149): how to act while Calixtus III is dying; what "meser Borges" (Pedro Luis Borgia) will do; 25 rows.
- **R5448** (cart. 1597 no. 148): King René has pressed the Duke to recommend a French protonotary; Otto is to tell the Pope in secret that the recommendation is not meant; Sceva de Curte named. Burnt and torn at the top: row 1 lost, rows 2-11 fragments; 31 rows.
- **Key:** Cremona, Biblioteca Statale, ms. Albertoni 97, f. 69v (DECODE R2853, image P82, left page). The key for "Johannes de Carretto" of 20 May 1457 on P87 left is another key; `targets/delcarretto1576` is unrelated.
- **Catalogue:** R5486, R5487, R5530 were catalogue 2640 (family M of `targets/sforza1598`); R5448, R5449 were catalogue 2406 (family H of `targets/sforza1597`, whose note "possibly a syllabic table" was right). One key, one entry: both entries close into this target.

## How it was done (outside, then checked here)
1. The contributor matched the sheet in the register to the letters and made sign lists of all five with an AI-assisted reader (exp30 at 1764eef).
2. He decoded, divided words, bracketed every clerk slip (*r* for *s*, *l*/*m*, *q* without its vowel) and translated; then compared R5530 with the decipherment of the time (0.914).
3. 17 Dec 2026, issue reviews: sheet P82 fetched; R5530 compared at full resolution (9 cipher rows; row 1 "Dilecte nr. perche" and signs as his row 1; the old decipherment under the letter, "per che ve habiamo scritto del fatto del Guido da Risignono ..."). R5448 and R5449 were seen only as small 110-dpi images and not spot-checked.

## Date and people (inferences, the contributor's)
- R5449: the last illness of Calixtus III (d. 6 Aug 1458); "misser Borges" in letters of 15 July and 5 August 1458 (J. P. Adams, csun.edu): late July or early August 1458.
- R5448: after the election of Pius II (19 Aug 1458); Sceva de Curte in Rome until his death on 14 Aug 1459 (DBI). The protonotary "his brother" is not identified.
- R5487: before August 1458 (Capranica's death). R5486: c. 1455-57 (Castiglioni bishop of Pavia from 1453, cardinal Dec 1456; the Siena affair). R5530: Count Iacomo is very probably Piccinino, the Duke of Modena Borso d'Este; Guido not identified.

## Reading conventions
As in `reading_r*.md`: his edition rows joined; `{clear}`; `{+x}{-y}` one-letter (or short) emendations inside a word read from the cipher, which include his supplied vowels after *q* (*q{+ue}sta*); `[...]` holes; `[word?]` doubtful. R5487 rows 4-5 *le nle cose re sono state* reads as sense ("which things have been welcome to us") but the exact words are uncertain; six doubtful signs in R5487 are not counted as holes.

## Transcription doubts
The signs the contributor marked doubtful (`?` in his sign lists), with the value the key gives. None of them has an independent transcription; the reading keeps them where they give sense.
- `A` (R5486 row 08) - read: f; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list
- `PI` (R5487 row 04) - read: l; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list
- `7` (R5487 row 04) - read: e; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list
- `o` (R5487 row 05) - read: r; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list
- `7` (R5487 row 05) - read: e; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list
- `c` (R5487 row 09) - read: id; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list
- `B` (R5487 row 09) - read: r; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list

## Remaining gaps
- R5448 row 1 lost, rows 2-11 fragmentary (burnt top of the leaf) - blocker: needs-physical-access (a UV or better image of the leaf might recover fragments)
- R5487 rows 4-5 exact wording (*le nle cose re sono*) and six doubtful signs - blocker: workable (full-resolution image)
- R5448 and R5449 sign lists not compared with full-resolution images by this project - blocker: workable (DECODE login)
- years of R5486, R5487, R5530 not fixed; the protonotary of R5448, Guido of R5530 not identified - blocker: workable
- printed Sforza-Rome correspondence not searched - blocker: needs-physical-access
- every sign list is one AI-assisted reader's; no blind second transcription - blocker: workable

## Escalation
- [x] siblings: catalogue 2640 (cart. 1598) and 2406 (cart. 1597) joined as one key; the other Carretto key (Johannes de Carretto, 20 May 1457, P87 left) ruled out as a different sheet.
- [x] clear-pages: the clear openings, address and countersignature of R5530 read; the text under R5530 is the decipherment of the time (0.914 with the decode).
- [x] known-keys: the register sheet Albertoni 97 f. 69v applied (seen by the review); it reads all five letters.
- [ ] print: the printed Sforza-Rome correspondence not searched; J. P. Adams's 1458 conclave pages checked (Carretto's letters to the Duke, no cipher postscripts).
- [x] key-rebuild: not needed; the sheet's alphabet, group table and names give a value to every sign (0 unvalued labels).
- [ ] retry: R5448 rows 2-11 need a better (UV) image of the burnt leaf; R5487 rows 4-5 a full-resolution image.

## Open avenues
- R5448's burnt top (row 1, rows 2-11): a better or UV image of the leaf.
- R5487 rows 4-5 (*le nle cose re sono*) and its six doubtful signs, R5448 and R5449: a comparison with the full-resolution DECODE images.
- the printed Sforza correspondence with Rome (Cerioni 1970 for the key).

## Credits
Jakub Frąckiewicz (`kubafracek`: key match, sign lists, readings, translations; issues #2568, #2569); the anonymous decipherer of the time under R5530 (contemporary decipherment, used as a check); the Milanese chancery's register (key); DECODE (images). Files from the contributor are copied under the MIT licence of his repository (`outside_KubaFracek_2026-12-17/README.md`). Prior art: `PRIOR_ART.md`.
