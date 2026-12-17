# montefeltro1458: letters of Federico da Montefeltro, count of Urbino, and one of Count Jacopo Piccinino, to the Duke of Milan (DECODE R5555, R5556, R5559, R5563, R5465), read with Federico's key in Cremona, ms. Albertoni 97, f. 75r (catalogue 2633 and 2411)

Status: read (written up 17 Dec 2026, docs/montefeltro1458.html; 2,446 cipher words, 18 holes, 0.993, measured). **Read** (method: read after matching with key from external sources). Contributed: the sign lists, key table, readings and translations are by Jakub Frąckiewicz (issues #2567 and #2579, 17 Dec 2026), made with one AI-assisted reader (Claude); there is no blind second transcription of any letter. Folded in here on 17 Dec 2026 by an intake agent for the maintainers. The year in the folder name is inferred (see "Date and people").

**Result first.**
- **Reading.** Six texts in connected Italian with English: Federico's letter of 14 January in two encipherments (R5559, and R5556 with its signature), the lower slip of R5556, an unsigned postscript (R5555), Count Jacopo Piccinino's letter to his envoy Antonio of 5 December (R5563, in Federico's key), and Federico's long letter of winter 1457-58 (R5465, three pages). Measured on our reading files (`reading_r*.md`, `research/reading_audit/v10_relabel.py` measure, clear words left out): R5559 250 cipher words, 1 hole; R5556 261, 2; R5556 lower slip 27, 0; R5555 80, 0; R5563 460, 1; R5465 1,368, 14. Together 2,446 words, 18 holes: 0.993.
- **Key.** The sheet headed "Mcccclvii x Junii in Mediolano. Cum M.co d.no Federicho comite Urbini" (10 June 1457), Albertoni 97 f. 75r (DECODE R2853, image P87, right page). The issue review saw the sheet (heading, alphabet rows, the nulls row and the name column agree with the contributor's table).
- **Reproduced.** Our decoder (written for the review; it reads only the data files, his code was not run) gives his edition from every sign list with no departing row (`decryption_r*.txt`). The two encipherments of one letter, R5559 and R5556, agree at 0.922 (difflib ratio over letters); with both copies decoded under one shuffled key the best of 200 is 0.810, so that control is weak; the sheet and the sentences carry the reading.
- **Open:** the meaning of one name sign (c under a wave) in R5559/R5556 row 5; see below.

## The documents
- **R5559** (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 85): Federico to the Duke, Urbino, 14 January, unsigned copy; 23 rows; holes in rows 6 and 11 filled from R5556.
- **R5556** (cart. 1598 no. 82): the same letter in another encipherment, signed "Servulus F[ede]ricus comes Urbini" (torn edge), 22 rows; a lower slip in the same key (4 rows) asks that the matter pass through no hands but the addressee's or "Gioanne vostro fradello".
- **R5555** (cart. 1598 no. 81): postscript marked "duplicata", unsigned, 9 rows, "data ut in litteris".
- **R5563** (cart. 1598 no. 89): Count Jacopo Piccinino to his envoy Antonio, Fossombrone (Foro Sinfronii), 5 December, signed "Conte Iacomo"; clear text with cipher runs; in Federico's key, so perhaps a copy made in Federico's chancery for Milan (the contributor's inference).
- **R5465** (cart. 1597 no. 165, three pages): Federico (unsigned; inferred) to the Duke, winter 1457-58, 135 rows. Our local copy has two DECODE images: P1 (p. 1) and P2, a two-page spread stamped 161 and 162 that holds pp. 2 and 3 of the sign list (rows 2.01 and 3.01 compared at the write-up, 17 Dec 2026). So all three pages of the sign list were seen here; DECODE's third image was not fetched.
- **Key:** Cremona, Biblioteca Statale, ms. Albertoni 97 (the Milanese chancery's register of keys), f. 75r; DECODE R2853, image P87, right page. Its other side is in the Urbino cipher book, Vatican, Urb. lat. 998 f. 26v, which lists a cipher between Federico and the Duke of 10 June 1457 (I. Parisi; not seen here).
- **Catalogue:** R5555, R5556, R5559, R5563 were catalogue 2633 (sign family F of `targets/sforza1598`); R5465 was catalogue 2411 (family F4 of `targets/sforza1597`). The split of 6 Nov 2026 that put R5465 and R5464 (catalogue 2409) apart was wrong: the issue review of #2579/#2581 found both in this key. R5464 is read with this key in `targets/sforza1597/` (issue #2581) and stays there; the pages link each other.

## How it was done (outside, then checked here)
1. prabal-rje recovered a letter key from the ciphertext alone and decoded parts of R5559 and R5563 without word division (PR 825; `targets/sforza1598/outside_prabal-rje_2026-11-19/key/`), and corrected our Nov 2026 machine key for R5465 into a partial decode (PR 494; `targets/sforza1597/outside_prabal-rje_2026-11-12/r5465/`). These are fragmentary: "decoded, not read".
2. The contributor built letter values from the ciphertext and those decodes, then found the sheet in the register; the sheet confirmed the values and gave the names (his account, `outside_KubaFracek_2026-12-17/sforza_urbino.md`).
3. He made new sign lists of all five records with an AI-assisted reader, divided words and translated (exp29 at 88c5850; exp32 at ac8b82d).
4. 17 Dec 2026, issue reviews: sheet P87 fetched and compared; R5559 row 5 compared at full resolution; R5465 rows 1.22-1.23 compared on the image (the clerk slip *mandar[e<b]* is on the leaf). Decodes reproduced; R5465 also agrees with prabal-rje's earlier ciphertext-only decode in 201 of 326 runs of five or more shown letters.

## The name sign c under a wave (open)
R5559 row 5 and R5556 row 5: "de tucto ho avisato [c~], perche ne avise Re de Aragona". The contributor reads *Fiorentini* with a query. On the sheet several names share c under a wave and differ by a small letter above: *Dux Calabrie* has c, wave and a small a/e; *Florentini* c, wave and a small u/n; *Senen* c with a/d. At full resolution R5559 row 5 shows only c and the wave, with no letter above (issue review of #2567); at the write-up (17 Dec 2026) R5556 row 5 was compared too: the same c under a wave whose right end thickens into a hook, and no small letter above. The two letters cannot settle it; the sheet's name column must. The singular *avise* fits **Dux Calabrie** (Ferrante, Alfonso's son) better than *Florentini*. In R5465 the contributor reads a distinct sign, c with a bar under a small ring, as *Duca de Calabria*. Not settled: the reading files keep his *[Fiorentini?]* as one hole. Workable on a larger crop of both letters.

## Date and people (inferences, the contributor's unless marked)
- The key is of 10 June 1457. R5465 is after 30 October 1457 (the new Doge Malipiero) and of winter 1457-58.
- The letter of 14 January (R5559/R5556) is of 1458 or 1459; Federico's campaign with Piccinino against Sigismondo Malatesta began in November 1457. Not decided.
- R5563 is very probably of 5 December 1458: Piccinino's deed at Urbino of 2 January 1459 to give up Assisi (DBI, Federico da Montefeltro) comes four weeks later. The king's sign (*Rex Aragonum*) was made under Alfonso (d. June 1458) and would then mean Ferrante.
- Pierantonio is very probably Pierantonio Paltroni, Federico's chancellor; Sigismondo is Sigismondo Pandolfo Malatesta; messer Tiberto probably Tiberto Brandolini; Antonio (Piccinino's envoy) and messer Antonio da Pesaro (the king's man, with his own unused sign on the sheet) are not identified further. "Gioanne vostro fradello" in the R5556 slip may be Giovanni Simonetta, Cicco's brother (inference; the slip names no one).
- Not checked against print: Cerioni 1970, the *Dispacci sforzeschi da Napoli*, the printed Sforza correspondence.

## Reading conventions
`reading_r*.md` are his edition rows joined, in this repository's marks (`{clear}`, `{+x}{-y}` one-letter emendations inside a word read from the cipher, `[...]` holes, `[word?]` doubtful). His clerk-slip corrections (`[e<b]`, `[o<a]`, `[d<b]`: the clerk left out the stroke that tells d and e from b, or the wave that tells o from a) are such in-word emendations; with them counted as holes R5465 would be about 94% (issue review of #2579). Multi-letter supplements in R5559 rows 6 and 11 come from the twin copy R5556.

## Transcription doubts
The signs the contributor marked doubtful (`?` in his sign lists), with the value the key gives. Each was compared at the write-up (17 Dec 2026) with the full-resolution DECODE images (from the PDFs in `targets/sforza1597/pdf/` and `targets/sforza1598/pdf/`, enlarged 3-6 times, no overlay) and with the decode. None has an independent second transcription.
- `f` (R5559 row 01) - read: o; checked: image, decode; a phi (ring on an upright, with a short stroke), the key's o; the decode gives *Illustrissime O, dapoi che*; resolved
- `om` (R5556 row 16) - read: m; checked: image, decode; the last sign of the row is blotted or written over at the torn right edge (a ring with a bar is all that shows); m fits *ma pur m[e]*; unresolved, keeps its mark
- `oo` (R5556 row 19) - read: t; checked: image, decode; one ring and the start of the bar show, the rest is under the fold of the torn edge; t fits *mai t...*; unresolved, keeps its mark
- `Ad` (R5556 row 21) - read: f; checked: image, decode; a lambda with a dot inside, plain at the torn edge: the key's f, in the signature *Servulus F[ede]ricus*; resolved
- `om` (R5556 lower slip row 03) - read: m; checked: image, decode; the sign sits on the hole punched through the slip, only its left edge shows; m from the sense (*per altre m[a]no*); unresolved, keeps its mark
- `om` (R5563 row 1.07) - read: m; checked: image, decode; faint ink: a ring joined to a second loop or bar, between om (ring with a bar, m) and oo (two rings, t); the sense needs m (*la [i]mpresa*); unresolved, keeps its mark
- `c-` (R5465 row 1.19) - read: ?; checked: image, decode; the sign after the clear *vuy* is a reversed c (open to the left) with a bar from its top to the right, not a c with a bar; no such sign on the sheet as transcribed; left out; unresolved
- `8-` (R5465 row 2.22m) - read: o; checked: image, decode; first sign of the margin note, half lost at the torn left edge; unresolved, keeps its mark
- `xo` (R5465 row 2.22m) - read: o; checked: image, decode; a tailed sign under a wave (xo), possibly a phi (f); both are o in the key, so the value holds; resolved as o
- `x` (R5465 row 2.22n) - read: a; checked: image, decode; second sign of the margin row, faint ink, a tailed stroke; a is the key's value for the sign as listed (decode *ia[a] la celtudine [v]ostra*); unresolved, keeps its mark
- `I` (R5465 row 2.34) - read: i; checked: image, decode; plainly an I with serifs (two bars with a short upright between), the key's i, where the sense needs n (*celsitudi[n<i]e*): the clerk's slip is on the leaf, as the contributor's emendation says; resolved
- `II` (R5465 row 3.05) - read: m; checked: image, decode; one upright shows at the worn right edge, the second would fall in the fold; unresolved, keeps its mark
- `==` (R5465 row 3.13) - read: l; checked: image, decode; only a faint trace in the fold at the end of the row; l fits *al[tre]*; unresolved, keeps its mark
- `8h` (R5465 row 3.23) - read: u; checked: image, decode; the last sign before the gap, half lost at the torn corner; unresolved, keeps its mark
- `8h` (R5465 row 3.25) - read: u; checked: image, decode; a lying 8, smaller and lighter than its neighbours; u gives *antendeua* (attendeva); resolved

## Remaining gaps
- the name sign c under a wave in R5559/R5556 row 5: Florentini or Dux Calabrie - blocker: workable (a larger crop of the letters and of the sheet's name column)
- R5555 row 1: two uprights through one bar after *pratica*, left out (the sheet gives x) - blocker: workable
- R5465 p. 2 margin note beside rows 36-41 (six short lines, partly read, not translated) - blocker: workable (image resolution; a full-resolution crop)
- R5465 p. 1 row 19: a reversed c with a bar (seen on the image 17 Dec 2026), not on the sheet as transcribed, left out - blocker: workable (compare with the sheet's name column)
- doubtful signs at torn edges, folds and the slip's hole (R5556 rows 16, 19, slip row 3; R5465 rows 2.22m-n, 3.05, 3.13, 3.23; R5563 row 1.07) - blocker: illegible
- holes in R5559 rows 6 and 11 and R5556 rows 20-21 (filled from the twin copy) - blocker: illegible
- the year of the 14 January letter (1458 or 1459) - blocker: workable
- Urb. lat. 998 f. 26v (Parisi), the Urbino copy of the key, not seen - blocker: workable (DigiVatLib)
- Cerioni 1970 and the printed Sforza correspondence not seen - blocker: needs-physical-access
- every sign list is one AI-assisted reader's; no blind second transcription, and only spot checks on the images - blocker: workable

## Escalation
[x] known-keys: Albertoni 97 f. 75r applied; the sheet seen by the review. [x] siblings: R5559 and R5556 are one letter in two encipherments; R5465 added from catalogue 2411; R5464 (catalogue 2409, same key) is read in `targets/sforza1597/` (issue #2581) and stays there. [x] prior decodes: prabal-rje's (PR 825, PR 494) compared. [x] images: every doubtful sign compared on the full-resolution images (17 Dec 2026); R5465 p. 3 found in the local P2 spread. [ ] second blind reader not made. [ ] Urb. lat. 998 f. 26v not seen. [ ] Cerioni 1970 not seen.

## Credits
Jakub Frąckiewicz (`kubafracek`: key match, sign lists, word division, readings, translations; issues #2567, #2579); Prabal Gupta (`prabal`: first ciphertext-only keys and partial decodes of R5559, R5563 and R5465, PRs 825 and 494); this project's first machine transcription and key for R5465 (Nov 2026, `targets/sforza1597`); the Milanese chancery's register (key); DECODE (images). Files from the contributor are copied under the MIT licence of his repository (`outside_KubaFracek_2026-12-17/README.md`). Prior art: `PRIOR_ART.md`.
