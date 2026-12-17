# tranchedini1451: two cipher postscripts of Nicodemo Tranchedini from Florence to Francesco Sforza (DECODE R5433, R5435), read with his key sheet DECODE R5318 "Nicodemus" (catalogue 2412)

Status: in progress (write-up owed). **Read** (method: read with known key). Contributed: the sign lists, the table of the signs used, readings and translations are by Jakub Frąckiewicz (issue #2570, 17 Dec 2026), made with one AI-assisted reader (Claude); there is no blind second transcription of either postscript. Folded in here on 17 Dec 2026 by an intake agent for the maintainers. The year in the folder name is the pencil date on the key sheet (January 1451); the postscripts are undated and fit 1451-55 (inferred).

**Sibling target.** `targets/tranchedini1446/` (Brice Dudout's work, unchanged here) holds the same key sheet R5318 as the key of Tranchedini's letters of 1446 and, in a later state, 1448. These two postscripts are kept in their own folder because R5318 carries the date January 1451 and they fit the early 1450s; if the maintainers treat R5318 as one key across 1446-1451, they move to `tranchedini1446/` under the one-key rule. Lead 1317 there stays reserved for Brice Dudout; these are other records (Milan, cart. 1597, not BnF).

**Result first.**
- **Reading.** Two short postscripts in connected Italian with English (`reading_r5433.md`, `reading_r5435.md`; measured, clear words left out): R5433 39 cipher words, 0 holes; R5435 49, 0. R5435 has five signs marked doubtful (in *fa se si e*, *fa prasta*, *d'accor[do<me]*), which read as sense and are not counted as holes.
- **Key.** DECODE R5318, the sheet headed "Nicodemus" in the same box (cart. 1597), pencil note of January 1451; identified as Tranchedini's key by Brice Dudout (PR #630, issues 630 and 642; `targets/tranchedini1446/r5318/`). The contributor applies it and reads the signs used (`key_r5318.tsv`).
- **Cross-check of the key values by two readers working apart.** The values in his table agree with Brice Dudout's pass A of the sheet (`targets/tranchedini1446/r5318/R5318_passA.tsv`) on every shared sign compared in the issue review: a (reversed c / 2), b (4), e (+), i (8), l (9), m, r (inverted T), s (upright with a bar right), u (slash between dots), g (ring on a bar), ca, ce, co, di.
- **Reproduced.** Our decoder (data files only; his code not run) gives his edition from both sign lists with no departing row (`decryption_r*.txt`).
- **Why it matters for the sibling.** `tranchedini1446` records that no held-out measurement of R5318 exists. These two postscripts are the first texts that R5318 turns into sentences. That supports the identification; it is a sentence reading, not a frozen held-out test.

## The documents
- **R5433** (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 no. 133): "Post data" signed "Idem Nicodemus"; messer Andrea Donato tells Cosimo that "messer Roberto nostro" has taken service with Venice with a thousand horse; 6 rows, clear and cipher mixed.
- **R5435** (cart. 1597 no. 135): "Post data", signed "Idem Nicodemus"; the Florentine ambassador writes from "M." of a plan with the King of Aragon; messer Zohan Philippo (Gian Filippo Fieschi) is apt to drive a ruler (probably the Doge of Genoa) from his state; messer Ludovico da Campofregoso is almost agreed with him; 8 rows.
- **Catalogue:** catalogue 2412 (family E2 of `targets/sforza1597`).

## Date and people (inferences, the contributor's)
- R5435: Gian Filippo Fieschi, count of Lavagna, and Ludovico da Campofregoso, former doge; the ruler would be Doge Pietro Fregoso (from Sept 1450); Ludovico joined the Fieschi and Adorno in 1454-55 and made terms on 4 Aug 1455 (DBI): 1451-55.
- R5433: messer Roberto may be Roberto Sanseverino (unverified); Andrea Donato and the peace meant are not identified.

## Reading conventions
`reading_r*.md` as in the other Sforza intakes: `{clear}`, `{+x}{-y}` an emendation inside a word read from the cipher (*d'accor{+do}{-me}*: the sign for *me* where *do* is expected; the two are triangles pointing opposite ways), `[...]` holes. The sign for *Fiorentini* stands where the sense needs *fiorentino*; *mentoate* for *mentovate*.

## Transcription doubts
The signs the contributor marked doubtful (`?` in his sign lists), with the value the key gives. None of them has an independent transcription; the reading keeps them where they give sense.
- `se` (R5435 row 02) - read: se; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list
- `t` (R5435 row 02) - read: i; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list
- `fa` (R5435 row 04) - read: fa; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list
- `ra` (R5435 row 04) - read: ra; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list
- `me2` (R5435 row 06) - read: me; checked: decode only; not compared with the image by this project; marked doubtful in the contributor's sign list

## Remaining gaps
- five doubtful signs in R5435 (rows 2, 4, 5, 6) - blocker: workable (full-resolution image; the letters were seen here only as small images)
- the clear "M." in R5435 row 1 (Milan?) - blocker: workable
- R5318 itself not seen by the maintainers (DECODE login) - blocker: workable
- R5433's Andrea Donato, messer Roberto and the peace; exact year of both - blocker: workable
- the printed Tranchedini letters not searched - blocker: needs-physical-access
- both sign lists are one AI-assisted reader's; no blind second transcription - blocker: workable

## Escalation
[x] known-keys: R5318 applied (Brice Dudout's identification). [x] the key values checked against Brice Dudout's independent pass A of the sheet. [ ] the letters' images not compared sign by sign here. [ ] second blind reader not made. [ ] printed letters not searched.

## Credits
Jakub Frąckiewicz (`kubafracek`: sign lists, readings, translations; issue #2570); Brice Dudout (`dudout`: identification of R5318 as Tranchedini's key and two transcriptions of the sheet, PR #630, issues 630 and 642, `targets/tranchedini1446/`); DECODE (key sheet R5318 and the images). Files from the contributor are copied under the MIT licence of his repository (`outside_KubaFracek_2026-12-17/README.md`). Prior art: `PRIOR_ART.md`.
