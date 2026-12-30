# LB 892 (Leiden): a clay tablet in an unidentified script

Status: in progress

Lead 13147 in `research/leads.json` (with LB 891).

## Result (30 Dec 2026)

**Not read, and not testable from the present copies.** LB 892 carries about 200 letter-like signs, 8 lines on each side, in a script nobody has identified.
Two copies made here agree on only 46% of the signs compared (67 of 146; 19% if the lines are mispaired). The statistical tests below fail once about 20% of the signs are misread.
So their negative result says nothing firm: it does not show that the text is meaningless, nor that it is not Greek, Latin or another language tried. An earlier version of this page put it more strongly.

## The object

- Leiden, Netherlands Institute for the Near East, LB 892 (CDLI P389356), once Peiser 33. Bought in Istanbul in 1897 with LB 891 (P389355). Origin unknown, perhaps Cappadocia.
- A third tablet with similar signs was in a Munich antiquities shop (Friedrich 1964). Its present place was not found.
- eBL notes "forgery" for LB 891 and 892 with no reason. The institute's page says that some scholars suspect a forgery, that there is no reason to rule out that it is genuine, and that decipherment is pointless with so few texts.

## What the buyer said (Peiser, *OLZ* 3 no. 6, 15 June 1900, col. 201-202, "Neue Funde"; read in the OCR text on archive.org)

- F. E. Peiser bought both tablets in Constantinople in 1897, among the last pieces of a larger collection. Earlier buyers had probably passed them over as fakes.
- After long study Peiser judged them "with great probability" genuine. No reason is given.
- Peiser and Prof. Brinkmann of Königsberg tried to work on them and got "only preliminary results", which are not described.
- Publication of both was promised for the next issue. No sign of it was found in the text of the issues from July 1900 to April 1901, or by name in the yearly contents lists of 1900-1902. OCR errors could hide it.

## Sources used

- Photograph, 23,295 x 27,442 pixels, and Böhl's hand copy (*AfO* 8, 1932-33): the institute's page on thingsthattalk.net (images on iiif.micr.io).
- Friedrich's hand copy of side A of the Munich tablet (*Kadmos* 3, 1964, p. 160): same page.
- Not opened: Böhl, *AfO* 8, 169-174, and Friedrich, *Kadmos* 3, 156 ff. (neither title is on archive.org). They may hold other copies, a sign list or a reading.

## Transcription (`signs.txt`)

Made by eye from the two hand copies, with side A of LB 892 compared against the photograph where the surface is whole. Side B was not compared.
Mirror forms (E and reversed E, P and reversed P) are merged. LB 892 gives 193 clear signs of 32 kinds, Munich side A 191 of 30 kinds; 27 kinds are in both.
A second copy (`signs_second.txt`) was made from the photograph alone by a separate AI reader that had not seen the first; no line was at high confidence. `agree.py` compares the two.
The first copy leans on Böhl's drawing, made with the tablet in hand, and is probably the better one, but this was not shown. Some signs (the hooks C and c, the round and angular w) may be split or merged wrongly.

## Tests

| Test (`stats.py`, `controls.py`, `run_solver.py`) | Tablets | Comparison |
|---|---|---|
| Repeated sign pairs, LB 892 | 23 | 23.5 expected by chance (p = 0.60) |
| Repeated sign pairs, Munich A | 30 | 24.6 expected (p = 0.10) |
| Repeated pairs, both, in standard deviations above chance | 1.0 | Clean Greek 7.0 and Latin 5.8 (medians). With 20% of signs misread, 5% of Greek and 10% of Latin samples fall as low; with 35% misread, about a third |
| Pairs shared by the two tablets | 27 | 37.9 expected; Latin samples mostly share more than chance |
| Best substitution, eight models, three directions | No better than shuffled signs: inside or below their range in every case but one (Greek, both tablets: -3.457 against a best shuffle of -3.475, of 8) | The solver recovers 88-100% of clean text of the same length, except one Hungarian sample (66%) (`solver_results.tsv`) |

- **The one repeat that stands out:** lines A4 and A5 both have N W S X, one sign, then a hook (И ω Ξ X . Ч). Four signs repeated by chance has p = 0.03, before counting the other tests made. It could be a formula, or a writer copying the line above. The second copy does not have this repeat, so it may not be there.
- **Signs face both ways within a line** (A8 has P and reversed P). In a real right-to-left or alternating text they would normally turn together.
- **What the solver cannot exclude:** its controls fail once about 20% of the signs are misread, and the two copies differ far more than that. No language is ruled out.

## Remaining gaps

- LB 892, whole text: unread. Blocker: no key material, unidentified script and language, only three known tablets.

## Escalation

- Siblings: LB 891 seen on the CDLI photograph, too worn to transcribe there; Munich side A used; Munich side B not seen.
- Clear text: none on the object. Known keys: the script matches none known, says the institute; no sign-by-sign comparison with Carian, Lydian, Phrygian or Sidetic was made here.
- Print: Peiser 1900 read (no copy, no reading). Böhl and Friedrich not opened; this is the next step and needs a library.
- Key rebuild: substitution solver, no result (see Tests).
- Retry: second copy made 30 Dec 2026, poor agreement. A reliable copy needs the tablet itself, or photographs lit from several sides (RTI).
