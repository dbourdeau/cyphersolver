# tranchedini1451: two cipher postscripts of Nicodemo Tranchedini from Florence to Francesco Sforza (DECODE R5433, R5435), read with his key sheet DECODE R5318 "Nicodemus" (catalogue 2412)

Status: read (written up 17 Dec 2026; 88 of 88 cipher words, measured). **Read** (method: read with known key). Contributed: the sign lists, the table of the signs used, readings and translations are by Jakub Frąckiewicz (issue #2570, 17 Dec 2026), made with one AI-assisted reader (Claude); there is no blind second transcription of either postscript. At the write-up (17 Dec 2026) the DECODE images of both letters and of R5318 were looked at: R5433 row 1 and the doubtful signs of R5435 agree with his sign lists. Folded in here on 17 Dec 2026 by an intake agent for the maintainers. The year in the folder name is the pencil date on the key sheet (January 1451); the postscripts are undated and fit 1451-55 (inferred).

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
The signs the contributor marked doubtful (`?` in his sign lists), with the value the key gives. Checked 17 Dec 2026 at the write-up on the DECODE image of R5435 (945 x 579 px, the full size DECODE serves; rows cropped and enlarged three times, no overlay) and on the key sheet R5318 (1576 x 2169 px). No independent transcription of the letter exists.
- `se` (R5435 row 02) - read: se; checked: image, decode; the sign is a box open to the left with an upright, the shape of *se* on R5318 (column sa/se/si/so/su); resolved
- `t` (R5435 row 02) - read: i; checked: image, decode; a cross whose stem runs well below the bar, unlike the balanced + (e) next to it, and like the third *i* sign (a dagger) on R5318; resolved, *si*
- `fa` (R5435 row 04) - read: fa; checked: image, decode; a bar followed by three rings, the same shape as *fa* in row 2 and on R5318; resolved
- `ra` (R5435 row 04) - read: ra; checked: image, decode; an h-like sign with a hook below, last on the row after *p*; it fits the contributor's table, and R5318's r-column entry is smaller and harder to compare on this image; kept doubtful
- `me2` (R5435 row 06) - read: me; checked: image, decode; a plain triangle pointing left, without the bar of the *me* sign later in the same row; R5318 gives *me* two signs, the barred and the plain left triangle, and gives *do* triangles pointing down; so the clerk wrote *me*, and *d'accor{+do}{-me}* stays an emendation; resolved as a clerk's slip

## Remaining gaps
- one doubtful sign left in R5435 (*ra* in row 4, in *prasta*); the other four checked on the image (see Transcription doubts) - blocker: illegible (the image DECODE serves is 945 px wide; a sharper photograph would settle it)
- the clear "M." in R5435 row 1 (Milan?) - blocker: workable
- R5433's Andrea Donato, messer Roberto and the peace; exact year of both - blocker: workable
- the printed Tranchedini letters not seen (web search 17 Dec 2026 found no edition of his 1450s dispatches online; the ISIME *Carteggi diplomatici* volumes and Cerioni 1970 are print only) - blocker: needs-physical-access
- both sign lists are one AI-assisted reader's; no blind second transcription; row 1 of R5433 and the doubtful signs of R5435 checked on the images here - blocker: workable

## Escalation
- [x] siblings: R5318 is the key of `targets/tranchedini1446` (1446 and 1448 letters, Brice Dudout); the other "Idem Nicodemus" leaves of cart. 1597 in catalogue 2412 are these two.
- [x] clear-pages: the clear words of both postscripts read and fit the sentences; no decipherment on the leaves.
- [x] known-keys: R5318 applied (Brice Dudout's identification); the contributor's values agree with Dudout's independent pass A of the sheet.
- [x] print: web search 17 Dec 2026 (Tranchedini dispatches, *Carteggi diplomatici fra Milano sforzesca e Firenze*, Fieschi/Campofregoso 1451): no edition of these letters found online; the print volumes are not reachable here.
- [n/a] key-rebuild: not needed; every sign of both postscripts has a value on the contributor's R5318 table.
- [x] retry: the five doubtful signs looked at on the image (17 Dec 2026): four resolved, *ra* kept doubtful.
- [x] images: R5433 row 1 compared with the DECODE image sign by sign (agrees: *me SS + re 2 n. o- J + C*, a struck sign with *o- x* (d, o) written above it, then *na to 2 ./. 8 sa*, the name signs Cosmo, che, l, Signore: *messere Andrea Donato avisa Cosmo che 'l Signore*); R5435 rows 2, 4 and 6 compared at the doubtful signs; key sheet R5318 viewed. [ ] second blind reader not made.

## Credits
Jakub Frąckiewicz (`kubafracek`: sign lists, readings, translations; issue #2570); Brice Dudout (`dudout`: identification of R5318 as Tranchedini's key and two transcriptions of the sheet, PR #630, issues 630 and 642, `targets/tranchedini1446/`); DECODE (key sheet R5318 and the images). Files from the contributor are copied under the MIT licence of his repository (`outside_KubaFracek_2026-12-17/README.md`). Prior art: `PRIOR_ART.md`.
