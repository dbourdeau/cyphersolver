# ottocarretto1458: five cipher letters of Francesco Sforza to his ambassador in Rome, Otto del Carretto (DECODE R5486, R5487, R5530, R5448, R5449), read with the key in Cremona, ms. Albertoni 97, f. 69v (catalogue 2640 and 2406)

Status: read in part, open avenues (written up 17 Dec 2026; 844 of 863 cipher words, 97.8%; method: read after matching with key from external sources): R5486, R5487, R5530 and R5449 are read; R5448 is read in part (burnt top: row 1 lost, rows 2-11 fragments, 0.948). Contributed: the sign lists, key table, readings and translations are by Jakub Frąckiewicz (issues #2568 and #2569, 17 Dec 2026), made with one AI-assisted reader (Claude); there is no blind second transcription of any letter. Folded in here on 17 Dec 2026 by an intake agent for the maintainers. The year in the folder name is inferred: two letters fall in summer 1458, the others are undated.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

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
4. 17 Dec 2026, write-up: every doubtful sign compared on the full-resolution DECODE images (PDFs in the main checkout, git-ignored); one row each of R5448 (row 32) and R5449 (row 23) compared sign by sign, all agree; the burnt top of R5448 seen (the paper is gone); print searched (Pastor 1904, below).

## Date and people (inferences, the contributor's)
- R5449: the last illness of Calixtus III (d. 6 Aug 1458); "misser Borges" in letters of 15 July and 5 August 1458 (J. P. Adams, csun.edu): late July or early August 1458.
- R5448: after the election of Pius II (19 Aug 1458); Sceva de Curte in Rome until his death on 14 Aug 1459 (DBI). The protonotary "his brother" is not identified.
- R5487: before August 1458 (Capranica's death). R5486: c. 1455-57 (Castiglioni bishop of Pavia from 1453, cardinal Dec 1456; the Siena affair). R5530: Count Iacomo is very probably Piccinino, the Duke of Modena Borso d'Este; Guido not identified.

## Reading conventions
As in `reading_r*.md`: his edition rows joined; `{clear}`; `{+x}{-y}` one-letter (or short) emendations inside a word read from the cipher, which include his supplied vowels after *q* (*q{+ue}sta*); `[...]` holes; `[word?]` doubtful. R5487 rows 4-5 *le nle cose re sono state* reads as sense ("which things have been welcome to us") but the exact words are uncertain; six doubtful signs in R5487 are not counted as holes.

## Transcription doubts
The signs the contributor marked doubtful (`?` in his sign lists), with the value the key gives. Checked on 17 Dec 2026 against the full-resolution DECODE images (the PDF images in the main checkout, `targets/sforza1598/pdf/`, git-ignored), each sign enlarged with no overlay. None has an independent transcription.
- `A` (R5486 row 08) - read: f; checked: image, decode; a small lambda-shaped sign whose foot is under the ink blot of row 8; *f* gives *facto* ("questo fa[c]to de Senesi"); the shape is the key's f as far as it shows; mark kept
- `PI` (R5487 row 04) - read: l; checked: image, decode; a clear pi, the key's l; the doubt is in the words (*le nle cose*), not the shape
- `7` (R5487 row 04) - read: e; checked: image, decode; a clear plain 7, the key's e
- `o` (R5487 row 05) - read: r; checked: image, decode; the first sign of row 5 is r-shaped (an upright with a short arm to the right), not a plain small ring; it may be the key's x (*n*, giving *ne sono*) or the ring (*r*, *resono*); unresolved, mark kept
- `7` (R5487 row 05) - read: e; checked: image, decode; a clear plain 7, the key's e
- `c` (R5487 row 09) - read: id; checked: image, decode; on the image the c carries a wave above it, i.e. the key's c~ (*im*), which gives *secretisimi* as written; the contributor's emendation `[im<id]` is a misreading of the sign, not a clerk's slip; his sign list and the reading files are kept unchanged
- `B` (R5487 row 09) - read: r; checked: image, decode; a clear b with a cross-bar at the top, the key's r (*presso*); settled

## Remaining gaps
- R5448 row 1 lost, rows 2-11 fragmentary: the upper middle of the leaf is burnt away (the paper itself is missing on the full-resolution image, not only darkened); no other copy known - blocker: illegible
- R5487 rows 4-5 exact wording (*le nle cose re sono*) and the r-shaped first sign of row 5 - blocker: workable (a second reader on the full-resolution image; the shapes are clear but the words are not)
- R5448 and R5449 sign lists compared with the full-resolution images only in one row each (R5448 row 32, 18 signs; R5449 row 23, 15 signs: all agree) - blocker: workable
- years of R5486, R5487, R5530 not fixed; the protonotary of R5448, Guido of R5530 not identified - blocker: workable
- the printed Sforza-Rome correspondence other than Pastor (Cerioni 1970 for the key, any edition of the ducal minutes to Rome) not seen - blocker: needs-physical-access
- every sign list is one AI-assisted reader's; no blind second transcription - blocker: workable

## Escalation
- [x] siblings: catalogue 2640 (cart. 1598) and 2406 (cart. 1597) joined as one key; the other Carretto key (Johannes de Carretto, 20 May 1457, P87 left) ruled out as a different sheet.
- [x] clear-pages: the clear openings, address and countersignature of R5530 read; the text under R5530 is the decipherment of the time (0.914 with the decode).
- [x] known-keys: the register sheet Albertoni 97 f. 69v applied (seen by the review); it reads all five letters.
- [x] print: searched 17 Dec 2026. Pastor, *Ungedruckte Akten zur Geschichte der Päpste* I (1904; full text, Internet Archive `ungedruckteakten01past`) prints Carretto's letters to the Duke of 24, 26 July, 6, 20 and 28 Aug 1458 (nos. 56, 57, 62, 65, 66) and later ones, but none of the Duke's letters to Carretto and none of these five: no. 65 (20 Aug 1458) speaks of "quelli duy nepoti del papa defuncto" and Don Borges, the matters of R5449. J. P. Adams's 1458 conclave pages (csun.edu) reproduce the same Carretto letters, without cipher postscripts. Web searches for an edition of the ducal letters to Carretto found none; Cerioni 1970 not seen.
- [x] key-rebuild: not needed; the sheet's alphabet, group table and names give a value to every sign (0 unvalued labels).
- [x] retry: every doubtful sign looked at again on the full-resolution images (17 Dec 2026, above): two settled (R5487 row 9), the rest kept; R5448 rows 2-11 cannot be retried, the paper is gone.

## Open avenues
- R5448 and R5449: a full sign-by-sign comparison with the full-resolution images (one row each agrees so far).
- R5487 rows 4-5 (*le nle cose re sono*): the shapes are clear on the image; a second reader of the words, and whether the first sign of row 5 is the x (*n*) or the ring (*r*).
- the printed Sforza correspondence with Rome (Cerioni 1970 for the key).

## Credits
Jakub Frąckiewicz (`kubafracek`: key match, sign lists, readings, translations; issues #2568, #2569); the anonymous decipherer of the time under R5530 (contemporary decipherment, used as a check); the Milanese chancery's register (key); DECODE (images). Files from the contributor are copied under the MIT licence of his repository (`outside_KubaFracek_2026-12-17/README.md`). Prior art: `PRIOR_ART.md`.
