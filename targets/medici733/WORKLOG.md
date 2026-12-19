# Document 733 · Florence, 14 May 1522

All 38 cipher-bearing lines on folio 741 have a first-pass sign-by-sign description. The first-pass ledger retains 1,110 foreground positions. Two subsequent joins on recto line 12 give 1,108 working units. A seven-sign group recurs across the leaf. Two longer passages share six consecutive marked signs, diverge for two or three signs, then share another five. These comparisons can test a proposed key. The plaintext remains unknown.

## Manuscript

Archivio di Stato di Firenze, *Mediceo avanti il Principato*, filza CXXXVII, document 733. Andrew Beling and the project maintainers previously read the date on 741 bis recto as 14 May 1522. Morandini's inventory gives 1521 and an unidentified addressee. Galeotto is named on document 734. His identification as the recipient of 733 is conjectural. The date and this recipient distinction were already documented before this transcription. [Prior review and image evidence](https://github.com/dbourdeau/cyphersolver/pull/1577) · [Catalogue entry](https://cyphersolver.com/solve/2395.html) · [Work notice](https://github.com/dbourdeau/cyphersolver/issues/1664)

| Leaf | Archive image | Published IIIF filename | Contents |
| --- | --- | --- | --- |
| 741r | [134185](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) | A0001669 | Salutation and 23 cipher-bearing lines |
| 741v | [134186](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186) | A0001670 | 15 cipher-bearing lines, with alphabetic passages |
| 741 bis r | [134187](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134187) | A0001671 | Clear continuation, dated close and signature |
| 741 bis v | [134188](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134188) | A0001672 | Reverse of the closing leaf, with show-through |

## Comparing the seven signs

Read the first two rows of `repeats.tsv` left to right. The signs have, in order, a long horizontal with a shallow loop, a horizontal crossed by two uprights, a top bar with two short downstrokes, an upright with a right arm and rising curl, a left-open square bracket with rising curl, a squared loop with a descending stroke and foot, and a horizontal ending in a right upright with an angular seven above. Those descriptions name drawn shapes. Their letter or code values are unknown.

The preceding signs differ. Recto x898 has a low double cup with two ticks above. Verso x641 has a horizontal ending at a right upright with an angular seven above. A pale ring at verso x671 initially looked like an intervening sign. Reflecting and aligning the opposite scan places a darker recto ring directly on it. The extra rounded bottom at verso x785 and the C-shaped outline and dots at x833 also have darker counterparts on the recto. Those strokes are excluded from the reading of the verso sequence. The recto line ends after the seventh sign, with a low isolated dot of uncertain ownership.

The last three signs recur on verso line 4. On recto line 11 and verso lines 6 and 7, the bracket and squared loop recur with the same following base shape. The mark above that final base is a bar on recto 11 and verso 6, and two dots on verso 7. Treat these endings separately when testing a key.

## Overlapping passages

Recto line 10 and verso line 5 have two matching groups in the same order. The middle contains two signs on the recto and three on the verso. The first group runs through a right-projecting arm with two dots above, a loop with a left foot, two uprights on a baseline, a corner with two dots below, a crossed lower corner and an overbarred seven. The second runs through a crossed cap, a right-open square, a seven with two dots below, a horizontal with a small central loop and two ticks above, and a tall zigzag. The neighbors outside the two passages differ. This makes the pair particularly useful for testing how a proposed key handles the intervening signs. The high dots near v5.6 appear to belong to the previous line.

| Comparison | First occurrence | Second occurrence | What the scans support |
| --- | --- | --- | --- |
| Two passages | r10.17–22, 23–24, 25–29 | v5.4–9, 10–12, 13–17 | Six marked signs match, two versus three intervene, then five match. |
| Elsewhere on the recto | r7.27–31 | r11.24–28 | Five marked signs match. The neighbors on each side differ. |
| Eight consecutive bases | r1.13–20 | v5.6–13 | The fifth signs have the same base, with a rising curl on the recto and two stacked dots on the verso. One lower dot at r1.14 is faint. |
| Four-sign group | r1.14–17 | v6.16–19 | Four marked signs match, subject to the faint dot. The following cups have different marks. |
| Right edge | r19.28–31 | v3.15–18 | Three marked signs match. The fourth is probable at the faded recto edge. The following right-terminal horizontals have different marks. |

The search ranked neighboring sign windows by image similarity. An independent model reading checked candidate groups, detached marks and neighboring signs on the original images and their registered reverses. The table reports the visual comparisons. The search scores do not establish readings or word boundaries. [Position spans](passages.tsv)

## Three occurrences of a longer passage

[The full three-way alignment](three-way.tsv) begins at r9.19, r19.2 and v8.7. All three copies begin with the same three marked signs. The middle differs. A group of four marked signs then recurs on all three lines. Two recto occurrences also share the preceding P-shaped sign. The following overbarred sign may extend the three-way match to five, but the lower stroke is obscured at r19.11. A pair of ticks on the next sign at r19.12 belongs to the recto. Farther along, all three passages have a horizontal crossed by a slant and ending in an upturned hook. Several intervening or following signs differ. As a check, v1.10 and v4.16 also begin with the same arch and share isolated downstream signs, but two intermediate base shapes visibly differ.

The first pass had divided the corner and its short footed stroke at v8.8–9. These occupy one sign width in all three copies. The separately numbered apparent cup and ticks at v8.11 appear darker on the recto after reflection and alignment. The derived sign stream joins the corner and omits the show-through. The original positions remain available for comparison.

## Sign concordance and transliteration

The 83 exemplars in `concordance.tsv` identify 771 of the 1,110 foreground sign units (69.5%). The recto contributes 493 of 692 units and the verso 278 of 418. Each occurrence was examined in the manuscript. Image similarity and the first-pass descriptions nominated additional occurrences. Marks above and below count separately, as do curls, bars and ticks. The exemplars are provisional visual equivalences with no letter values.

An independent scan of the first-pass ledger identified 44 simple rings with confidently assigned marks or confidently bare, 21 plain numeral-three forms and 19 unmarked angular zigzags. Mark variants are tabulated separately. The [shape check](shape-check.tsv) includes the doubtful instances and near misses. On comparison, r9.24 has an attached lower crossing stroke and v2.11 has an angular middle bend. The concordance separates the former from the open-left curl and the latter from the lobed uprights.

`transliteration.tsv` preserves the 38 lines. A reference such as `v2.20` means the sign matches the shape at verso line 2, position 20. Each of the 339 question marks occupies exactly one foreground unit. A family may be undercounted until the remaining signs have been classified. To regenerate the file, run `python sign_stream.py > transliteration.tsv`.

The [first letter-model tests](LETTER-TESTS.md) used this partial stream to try a one-letter-per-form key. The trial produced no verified Italian reading.

## Reproducing the comparison

From this directory, download the four originals and check their SHA-256 hashes. The first Python command renders the seven-sign repeat and its shorter variants from the native scan coordinates. The remaining commands render the six-sign and five-sign groups and the bracket family. In their contact sheets, the upper image is the original and the lower image is the mirrored opposite face, registered to the same area. The scripts use Pillow.

```sh
sh fetch-scans.sh
python inspect_repeat.py . /tmp/medici733-repeat.png
python inspect_signs.py . /tmp/medici733-six.png --passage six_then_five_first
python inspect_signs.py . /tmp/medici733-five.png --passage six_then_five_second
python inspect_signs.py . /tmp/medici733-brackets.png --family v2.20
```

The ruler uses the full 1272 × 1778 image with the origin at upper left. To examine show-through, mirror the opposite scan horizontally and align several nearby ink strokes before comparing darkness. Page curvature makes local alignment more reliable than simply reflecting the x coordinate. Neither optical filtering nor a comparison of the detached marks alone establishes a sign value.

## Transcription and independent checks · 10 December 2026

- `cipher-lines.tsv` locates all 38 cipher-bearing rows. Rows are numbered separately on each face. Clear-only rows are skipped. On verso cipher row 12, the alphabetic passage extends to approximately x760 and the cipher begins near x789.
- `signs.tsv` preserves 692 numbered positions on the recto and 421 on the verso. Two numbered verso positions (v2.15 and v8.11) are now attributed to the recto. The separate v8.9 position is part of the v8.8 compound sign. All three references remain in the ledger. A further 22 pale left-margin bases on verso lines 1–8 correspond to darker shapes on the recto. Their P identifiers and descriptions are retained. Detached dots may require separate attribution. The y coordinate can be a line guide rather than the center of an individual shape. H, M and L indicate confidence in the mark's description or boundary. Neither confidence nor similar descriptions define a shared symbol ID.
- For the lower seven verso lines, an independent model pass marked centers on the source image before seeing the corresponding transcription. The two passes give 184 and 185 candidates. An ordered one-to-one comparison matches 172 centers within eight pixels and 180 within twelve. The strokes around v11 x618 and v14 x640 split into two candidates in the independent pass. The lower-right part of v15 has competing joins and splits. Both sets of centers are available in `signs.tsv` and `verso-center-check.tsv`.
- For recto lines 15–23 the detailed reading identifies 266 positions. A second independent segmentation gives 280. Ordered one-to-one matching pairs 256 centers within eight pixels and 264 within twelve. The separate passes expose uncertainty, especially in the densely overlapped r18 x415–460 and r20 x550–740. At r20 x161, for instance, the apparent second position lies on the terminal of the long foreground bar. Near x721 several apparent outlines belong to clear writing on the opposite face. The final line stays in cipher through the crossed seven at x1115 before the oblique edge of the visible sheet. [Other segmentation](recto-center-check.tsv)
- A separate check compared the seven-sign reading and its two differing left neighbors on independently aligned images of both faces. The first three signs of the longer run recur without detached marks. The rising curls on the fourth and fifth and the angular seven on the final sign are visible on both faces. The other surface accounts for several apparent extra marks.
- OpenAI Codex (GPT-6) prepared the transcription and used an independent model pass for the indicated checks. The trial solver can use the partial sign stream. Further reading requires extending the concordance and checking the remaining disputed boundaries. The working count can change when overlapping forms are reassessed. Document 734 has its own project folder and its own cipher.

The [follow-up comparison](BASE-PASSAGES.md) records a five-base run, eight corner-and-loop pairs and four corrected classifications. That edition is available from `python sign_stream.py --extended`. The original 83-family edition remains reproducible without options.

The [cross-face curl and loop check](FOLIO-CHECK.md) adds five assignments. The edition at `0336943c` classified 805 positions.

The [square and bracket review](FOLIO-CHECK.md#squares-crossed-stems-and-underlined-brackets) adds eleven positions and withdraws v8.25. Revision `17ce4e1a` preserves that 815-of-1,110 edition.

The [doublet check](DOUBLETS.md) identified two double-counted clusters on r12, corrected the overbarred arm and resolved v14.4. That edition (`python sign_stream.py --latest`) has 815 classified units in 1,108. The filed duplicate IDs remain usable as image coordinates.

An ordered-homophone test on the 815 classified positions excludes 1,589 of the 4,186 possible pairs from sharing a fixed rotation, with every physical line tested separately. Rechecked two short manuscript passages against the opposite face and repeated the test with uncertain positions removed. A separate model reproduced the counts, and a check on neighboring 734 distinguishes ordinary homophones from strict rotation. [Witnesses, sensitivity checks and replay](DOUBLETS.md#did-the-writer-rotate-through-alternate-signs-for-each-letter)

Restored the last twelve-sign comparison from the previous submission after the first ten commits were integrated. A separate search now excludes all three passages that raised the possibility of a silent loop. Its two immediate neighbors recur together on the other face in 0 of 10 eligible cases, compared with 18 of 456 for other signs. An independent count reproduced the result. Also traced four of Galeotto's dispatches to their contemporary decipherments in the filza 25 inventory and located two candidate key sheets dated 1522, DECODE R5899 and R5900, in volume II of Gabbrielli's cipher alphabets. [Passage and replay](BASE-PASSAGES.md#a-twelve-sign-passage-across-the-first-line-break) · [Archival references](NOTES.md#finding-contemporary-cipher-and-cleartext-pairs)

The [last-line comparison](LAST-LINE.md) identifies a complete sequence at r8.26–28, r16.19–21 and v15.1–3. Removing reverse ink and withdrawing a disputed rectangle pairing gives 820 classified positions in 1,107. The revised coordinate export is produced by `python last_line.py`.

On 11 December 2026, compared the interior of 741v with 741r. A dotted corner followed by a zigzag recurs three times, with a probable fourth example at r13.19. Eleven additional positions can now be assigned to repeated forms. The export covers 831 of 1,107 positions, with 95 shape families. [Image coordinates and replay](LAST-LINE.md#a-dotted-corner-followed-by-a-zigzag)

11 December 2026 — Rechecked r9.12–16 and v7.1–5 against the registered reverse. Removed two duplicate positions and compared two four-sign passages whose third upper mark differs. A second model checked both local counts and the marks. [Reproduction commands](LAST-LINE.md#two-sign-boundaries-and-a-four-sign-comparison)
- 11 Dec 2026 — Followed the seven-sign and five-sign repeats to their flanks on both photographs; checked independent image readings and a shuffled comparison of 36 sign crops. Assigned 20 more positions, including the probable fourth sign at the faded margin. Recorded the remaining doubt at r12.32. Re-ran the recto-to-verso fixed-letter trial and its controls on both coordinate exports. No plaintext recovered.

- 12 December 2026. Tested cross-face repeats against 3,000 randomized face-level circuits preserving directed sign pairs. The observed counts exceed all trials at each tested length. Checked edge preservation independently on 50 trials per face.

- 12 December 2026. Joined the slant and hook on r8.24–25 after comparing both scans. Kept v8.18 open and replayed the coordinate export and repeat control.

- 12 December 2026. Matched the dots above v3.25 to the darker pair under r2.2 and assigned its plain ring. Replayed the repeat control.

- 12 December 2026. Classified the ring at v10.8 after tracing its apparent lower dot and right upright to r10.20. Left the obscured rings at v1.8 and r12.19 open.

- 12 December 2026. Compared two curly marks on verso lines 1 and 7 with recto examples. Classified v1.23 and provisionally classified v7.14.

- 12 December 2026. Compared the cross at v4.25 and the probable crossed seven at v9.5 against both scans. Replayed the export and the randomized repeat comparison.

- 12 December 2026. Assigned the overbarred forms at r13.26 and v11.10 after checking both scans. The curled squares at v10.23 and v15.19 remain open.

11 December 2026 (claim #1826). Compared the clear loan request and dated closing on 741v–741 bis r with the printed pages of Büchi II, nos. 832–833. An independent OpenAI Codex pass checked the sums, parties, collateral and cancellation against both sources. The [source comparison](CLEAR-PASSAGES.md#schiners-instructions-from-rome-15-may-1522) records the evidence and the unresolved link to Giulio.
- 12 December 2026. Tested whether the longest exact repeat extends to an eighth sign in the latest coordinate export. The image comparison leaves r7.1 unresolved, with no secure match to the overbarred arch at v2.23.
- 12 December 2026. Verified the barred cup and dotted arch sequence at r19.21–22 and v15.24–25. The following signs differ. Added crop coordinates and a replay of the pair count.
- 12 December 2026. Replayed the base-shape search on the revised coordinate export. The sole ordered eight-sign repeat is part of the known r1.13/v5.6 passage. The twelve-sign inventory comparison still yields one pair among 4,684.
- 12 December 2026. Reran the fixed-rotation test on the 95-family coordinate export. The six unpartnered families and lower bounds of 19 same-line or 21 joined-line cycles survive.
- 12 December 2026. Found three families allowed in pairs but incompatible as one fixed cycle. The cross has different immediate successors when the two complete passages are projected onto those three forms.
- 12 December 2026. Exhaustively checked three-sign cyclic orders after pairwise filtering. Of 67,597 same-line candidates, 9,304 require both orders. A direct replay of both orders reproduced the count.
- 12 December 2026. Compared the diagonal X, short 3 and open cup in the first line of 734 against the classified forms in 733. Each proposed match differs in stroke direction or marking. Recorded the counts and replay without importing letter values.
- 12 December 2026. Compared physical line endings in all cross-face ordered repeats of at least four classified signs. Only the seven-sign r6/v2 pair reaches a line ending on either side.
- 12 December 2026. A fixed key with exactly one silent family could align the intervals of the three-way repeat only by dropping the right bowl with a foot. Its flanks yielded no exact opposite-face matches in ten eligible occurrences outside the compared passages.
- 12 December 2026. Allowed different marks on the same base in the held-out bowl test. Four of ten bowl occurrences then have adjacent opposite-face matches, compared with 97 of 407 controls.
- 12 December 2026. Extended the held-out bowl comparison to two neighbors per side. Three immediate matches had enough context to retest and none extended. The fourth has unclassified outer signs.
- 12 December 2026. Inspected v14.21 and v14.25 against both recto paths for extending the fourth bowl comparison. The outer signs supply no clear extension, and their family assignments remain open.
- 12 December 2026. Recounted within-line adjacency in the current coordinate export. No full form repeats among 634 pairs. Five repeat the base with changed marks, including two dotted-arm to curled-arm pairs on r22.
- 12 December 2026. Checked contexts of the two adjacent marked arms on r22. No further pair occurs in either order. The two occurrences end before different signs, and four successor families elsewhere occur after both arms.
- 12 December 2026. Compared the two gaps between the r22 arm pairs with their reverse-side ink and with classified bars on the recto. The apparent lower stroke at r22.21 overlaps the handwriting on the reverse. Both family assignments remain open.
- 12 December 2026. Recounted identical outer signs against equal outer bases. Two verso triples share the same squared-loop middle and underlined first bar, with different marks on the last bar.
- 12 December 2026. Tested the squared loop away from the two verso triples. No deletion gives adjacent flanks on the opposite face. Five of six eligible occurrences sit between a left-opening bracket and right-terminal bar, three with the same marks.
- 12 December 2026. Checked both flanks of the v4 bracket–loop–bar recurrence against the longer r6/v2 repeat. The three marked forms recur within different visible surroundings.
- 12 December 2026. Compared the overlapped r19.11–12 and r19.14 with the other two copies and the reverse ink. The horizontal strokes at r19.11 support a possible fifth matching sign, but the lower stroke remains obscured.
- 12 December 2026. Tried an overbarred seven at r19.11 in a copy of the export. It would extend the three-way match to five signs and the two recto copies to six, with no new exact match of seven.
- 12 December 2026. Used exact marked neighbors to find comparable signs at unclassified positions. The r11.6/v2.22 pair has the same bar construction but differing upper marks. Checked two further joined-line hits against the scans and left all three full forms open.
- 12 December 2026. Compared r11.6 with the registered reverse and overbarred right-terminal controls. Assigned it to r16.21. Verified the four source hashes and replayed the exact repeats and adjacent-pair counts on the 832-position export.
- 12 December 2026. Checked further terminal bars with registered reverse images. Assigned r12.32, r17.18 and v11.10 to three known families and replayed the cross-face sequences on the 835-position transcription.
- 12 December 2026. Matched a recto terminal bar with a detached rising curl to two verso members of that family. Checked the apparent inverted T and dotted parallels against reverse ink and kept uncertain forms open.
- 12 December 2026. Compared seven unassigned rings with the registered reverse. Added the probable plain ring at r12.19 to the coordinate export and left the open, marked and overlapped comparisons unresolved.
- 12 December 2026. Compared unresolved brackets with the registered reverse and surrounding lines. Added the plain bracket at r2.25 and the overbarred bracket at v14.29. Replayed exact sequence counts on the 839-position export.
- 12 December 2026. Assigned r16.5 to the plain upright family and v11.5 to the underlined downstroke family after comparing both with the registered reverse. Replayed the sequence counts on the 841-position export.
- 12 December 2026. Measured the center distances at the seven-sign repeat against the full containing lines and viewed the aligned fragments. Both leading gaps are wide, but the available trailing gap is ordinary and the interior has no discrete delimiter.
- 12 December 2026. Ranked the leading and trailing distances of all seven cross-face repeat pairs within their lines. Only the longest has wide leading gaps on both faces. The r9/v8 five-sign repeat has tight leading gaps and wide trailing ones.
- 12 December 2026. Compared both orientations across the current coordinate export. No reversed full-form match of four or more survives even with one unresolved sign per comparison.
- 12 December 2026. Checked the clear-to-cipher joins at r1 and v12 and the return to ordinary script after v15. The page layout favors ordinary left-to-right reading. Verified the independently keyed 734 opening as a local control.
- 12 December 2026. Tested fixed-letter continuations at both plausible first cipher groups after the loan request. The first 15 positions impose no repeat constraint. Longer tested continuations fail the first two repeated-family checks.
- 12 December 2026. Checked the Florence inventory for Galeotto's April dispatches. Located four securely paired contemporary decipherments and one probable pair in filza 22, and added the public inventory locator for Cifrari.
- 12 December 2026. Located the outgoing registers spanning 14 May, Galeotto's same-day letter to Valori, and two more explicit cipher/decipherment pairs dated 17 and 19 May. The source is the state archive inventory.
- 12 December 2026. Compared the damaged financial phrase with the registered reverse and checked the period accounting sense of *ritratto* in a Medici-company balance. The amount's source remains unverified.
- 12 December 2026. Compared both doubtful locatives with *così anchora* in the same line and the adjacent *si*. The extra ascender supports *costì* in both places, without identifying the location.
- 12 December 2026. Compared three unresolved signs near the loan continuation against the registered reverse. Classified the plain corner at v12.5. The overlaid v12.3 and the crossed bar v12.9 remain unresolved.
- 12 December 2026. Compared the plain crossed bar at v12.9 against recto and verso candidates. Added r8.24 as a probable second occurrence and verified that the pair adds no longer exact cross-face match.
- 12 December 2026. Measured how many starts in Machiavelli survive the loan-opening fixed-letter constraints. The first two constraints admit 94 starts. No match survives to 41 letters at v12.1 or to 38 at v12.2.
- 12 December 2026. Extended the sole 38-letter corpus match by three signs and propagated its 25 trial letters into the remaining lines. All three continuation letters conflict, and the exposed pair and triple scores are common under shuffled trial keys.
- 12 December 2026. Repeated the loan-opening corpus test with one position or up to two whole families removed as potential nulls. Two-family removals admit matches at 41 positions but none at 45.
- 12 December 2026. Replayed the loan-opening null controls on 28 letters from Machiavelli to Vettori, with source revisions and normalized text hash recorded. No match survives to 45 positions at either boundary.
- 12 December 2026. Located Castiglione's May letter about a payment date and his September obligation for 1,000 ducats. Tested both against the loan opening along with four conjectural continuations based on Schiner's Roman lenders. All six conflict at both boundaries.
- 12 December 2026. Counted exact same-line repetitions touching v12–15 from the latest ledger. One full-form triple and one additional base-only triple link the loan passage to earlier text. No fully classified repeat of four or more signs touches it.
- 12 December 2026. Joined cipher line breaks without joining across the clear prose before v12. No new loan repeats of three to seven classified signs. Omitting every occurrence of the candidate silent loop yielded the same matches.
- 12 December 2026. Tested one unknown aligned position in each loan repeat of length four through eight. The sole candidate extends the known triple to v14.1. The registered crop supports a pointed arch there, distinct from the squared recto form, so the extension was rejected.
- 12 December 2026. Assigned v14.1 to r13.11's triangle-on-baseline family after comparison with r16.28 and the registered reverse. This leaves the proposed fourth repeat sign incompatible. Latest ledger 818 of 1,108 positions in 93 families.
- 12 December 2026. Compared remaining recto peaks with registered reverses. Added r10.10 and r11.17 to the r13.11 unmarked triangle family and retained r5.11 and v6.21 as unresolved. Verified 820 classified positions of 1,108.
- 12 December 2026. Checked whether the unmarked triangle may drop out between repeated flanks. Two of three immediate pairs recur elsewhere on the same face. Neither extends to two flanking signs per side, and no null value is assigned.
- 12 December 2026. Rechecked the loan-opening corpora under fixed null assignments for the triangle, high-stroke loop and both together. Neither corpus fits at 44–55 tested positions. The short financial phrases end before the first triangle.
- 12 December 2026. Classified the recto downward cup with a rising upright at r5.11 as a singleton after checking the reverse triangle and the horizontal-loop families. Its possible counterpart r2.19 stays open.
- 12 December 2026. Checked the overlap directly at r2.19 and v2.8. The longer upright belongs to the verso. Provisionally linked the recto's shorter upright and downward bowl to r5.11. The verso sign remains open.
- 12 December 2026. Compared the surviving v2.8 upright with marked and unmarked right-loop controls, provisionally assigning it to v3.13. Assigned r12.5 to the same family. Retained r17.13 as unresolved.
- 12 December 2026. Tested repeats touching the newly assigned v2.8 and r12.5 loops. Confirmed one full-form pair and one additional base-only pair. Registered crops reject both possible one-unknown extensions.
- 12 December 2026. Assigned v3.25 to the bare ring family after tracing the two apparent upper dots to an opposing recto corner. The r12.5 / v3.23 repeat stops at two signs.
- 12 December 2026. Traced the apparent upper ticks at r9.6 to the registered v9.22 double cup and distinguished them from the foreground ticks at r9.7. The remaining r9.6 contour stays unresolved.
- 12 December 2026. Replayed the loan repeat search on the coordinate export as well as the family ledger. The coordinate decisions restore the known v15.1 triple; neither full forms nor bases yield a repeat of four through eight signs in the loan continuation.
- 12 December 2026. Removed the stale r9.6 coordinate assignment, which counted r9.7's ticks twice. Re-exported 851 classified positions of 1,107 and verified both exact loan triples.
- 12 December 2026. Checked the fourth through sixth signs of the v15.1 repeat. Fourth signs differ. The r16 and v15 copies share the sixth full form, with the fifth alignment still unresolved.
- 12 December 2026. Verified that the seven above v15.5 is foreground and distinct from the facing r16.22 seven. The underlying horizontal strokes overlap r16.23 and the full form stays open.

- 2026-12-12 — Checked all ten unassigned seven-like ledger positions alongside six established upper-seven families and registered reverse crops.

- 2026-12-12 — Compared the verso descending loops with registered recto ink and the known tall-staff families. The dots at v9.25 coincide with recto dots.

- 2026-12-12 — Counted the unresolved signs by line position and assigned r17.1 to plain cross r1.3 after comparison with the registered reverse.

- 2026-12-12 — Confirmed the existing r17.18 assignment to v7.21 using the registered reverse and three exemplars.

- 2026-12-12 — Matched the plain ring at v10.8 to r2.17. The apparent lower-right dot aligns with a recto dot.

- 2026-12-12 — Matched the upright and raised curl at v7.14 to r5.17.

- 2026-12-12 — Compared unresolved corner and bracket overbars, feet and dots against the registered reverse and established controls.

- 2026-12-12 — Tested mixed family and base flank predictions. Crops rejected the proposed loop at r2.26 and instead supported the curled upright family r6.6.

- 2026-12-12 — Distinguished the center right arm from the basal right foot and matched v1.23 to the curled right-arm family r7.30.

- 2026-12-12 — Assigned r13.26 to the overbarred cross and r20.26 to the overbarred ring using the registered reverse.

- 2026-12-12 — Compared exact nonoverlapping family repeats before and after the last seven assignments. The longest remains the seven-sign cross-face match.

- 2026-12-12 — Searched length 8–11 repeats allowing two unresolved positions. Checked the only extension at r7.1 against the manuscript and left it open.

- 2026-12-12 — Ran 2,000 fixed-gap shuffles each for block sizes one, two and three. None reproduced a seven-sign repeat.

- 2026-12-12 — Ran the fixed-gap shuffle comparison on the active signs of document 734. Its longest observed repeat includes a known null.

- 2026-12-12 — Removed each classified family in turn as a possible null. None produced a new disjoint repeat of seven to nine signs. Removing known nulls from 734 changed the leading repeat.

- 2026-12-12 — Located an eight-base cross-face repeat and checked its one differing family against the manuscript. The curl and two dots remain distinct.

- 2026-12-12 — Compared exact flank contexts around different variants of the same base. Only the curl and two-dot pair shares two or three signs on both sides.

- 2026-12-12 — Tested all 117 same-base pair mergers. Only the curled and dotted right arm yield new length-six to length-eight repeats, all from the same passage pair.

- 2026-12-12 — Checked all 672 classified within-line adjacent pairs and verified the two occurrences of adjacent dotted and curled right arms on recto line 22.

- 2026-12-12 — Checked the line 22 doublet flanks. The right-hand bases differ, and opposing ink leaves the proposed identities at r22.19 and r22.21 open.

- 2026-12-12 — Searched for longer repeats differing at one classified position. Confirmed the distinct overbarred cup and curl in the sole nine-sign pair.

- 2026-12-12 — Extended the one-position recto offset through r9.33/r19.17 and found a tie between skipping r19.11 and r19.12 on classified evidence alone.

- 2026-12-12 — Reconciled the verso offset witness with the current export. Its overbarred seven favors the alignment that sets aside r19.12, while the following verso signs remain unassigned.

- 2026-12-12 — Checked v3.27 against aligned reverse ink and unmarked zigzags. Distinguished its two lower crossbars from the unmarked zigzag and excluded the loop with a long tail predicted by its neighbors. Recorded the form in the shape ledger pending a second example.

- 2026-12-12 — Compared the barred zigzag with rounded looped staffs using wider reverse-aligned crops. Assigned r8.16 provisionally to the crossed right-loop family of v1.2 and v4.1.

- 2026-12-12 — Rechecked v14.25 against wider reverse-aligned crops and assigned it provisionally to the unbarred right loop. Its following crossed seven makes this the sixth occurrence of the pair.

- 2026-12-12 — Counted the crossed-seven successors separately by face. Rechecked v11.16, the only unresolved predecessor logged as a looped staff, and retained it as uncertain after reverse alignment.

- 2026-12-12 — Verified the shared predecessor of the loop and crossed seven at v4.27 and v14.24. The resulting triple differs on both flanks, including across the v4–v5 line break.

- 2026-12-12 — Found and inspected a second verso passage with the same two left flanks and one right flank around a different middle pair. Enumerated all five such comparisons in the current export.

- 2026-12-12 — Compared the next sign in all five matching-flank windows. The two bars at v14.28 differ from v14.3, and the other four comparisons yield no supported right extension.

- 2026-12-12 — Tested both possible pairwise value equivalences from the shared verso context. The reversed alignment gives one independent four-sign match under the ticked-cup and crossed-seven equivalence alone.

- 2026-12-12 — Compared the cup and crossed-seven merger against all 4,656 family pairs. It is one of 41 mergers producing a four-sign match and supplies no longer repeat or new doublet.

- 2026-12-12 — Rechecked two single-gap predictions against wider reverse-aligned crops. Assigned r4.26 to the crossed three, completing a recto–verso triple, and retained v15.8 as unresolved.

- 2026-12-12 — Matched the foreground bowl at r4.24 to r10.18 after excluding two reverse ticks. Extended the cross-face repeat to four signs and checked its differing neighbors.

- 2026-12-12 — Searched all four-sign windows for an additional copy of the cross-face repeat. Only the two existing copies pass the exact-base or relaxed-family comparisons. Reviewed two separate predictions on recto line 9 and left them open.

- 2026-12-12 — Compared the possible third bowl-centered triple with the two matching witnesses and the newly read r4.24. The upper bowl at r7.23 is visible, but reverse ink obscures its foot and limits the assignment.

- 2026-12-12 — Checked v14.10 against the crossed-terminal witnesses and the two-upright alternative. Both recto witnesses belong to the same offset repeat, and reverse ink leaves the verso terminal unresolved.

- 2026-12-12 — Enumerated the current one-gap repeats of four through six signs. Checked the two incompatible predictions for r8.29 against closed-ring controls and retained the uncertain interline attachment.

- 2026-12-12 — Corrected the horizontal description of the interline upright above r8.29. Its stem aligns more closely with the upper bracket, while its foot is vertically closer to the ring line. Both attachments remain open.

- 2026-12-12 — Tested the dotted ring and possible standalone upright in both line orders. No trial adds a disjoint repeat of two through six signs.

- 2026-12-12 — Compared v15.8 with the crowded v10.17 and the already classified barred three at v13.22. The competing crops supply no second confirmed example with both overbar and descender.

- 2026-12-12 — Found the first three signs of the cross-face repeat in order at v15.7–10, interrupted by the barred descending three. No one-skip copy extends through the fourth sign.

- 2026-12-12 — Found an additional shared left sign around the interruption at v15.8. Omitting it gives a four-sign match with v13.4–7, the sole four-sign result among unresolved-sign omissions.

- 2026-12-12 — Compared the unresolved-sign skip at v15.8 with 2,000 fixed-gap shuffles at each of three block sizes. Comparable four-sign matches occur in 10, 28 and 130 trials.

- 2026-12-12 — Ran the one-skip comparison on the keyed letter 734. Four-sign matches can be produced by skipping one known null or eight ordinary letter positions.

- 2026-12-12 — Replayed the one-skip control on decoded values in letter 734. The key reveals a seven-letter repeat interrupted by a known null and a separate seven-letter match obtained by skipping an ordinary letter.

- 2026-12-12 — Used the 734 key to check all disjoint one-sign differences at widths four through eight. Six of 85 four-sign comparisons decode identically, as does the single seven-sign comparison.

- 2026-12-12 — Checked the different predecessors of the longest cross-face repeat and searched for independent substitutions of their two families. Only the original positions match in windows three signs or longer.

- 2026-12-12 — Counted projected repeats of bases and marks. At widths six through nine every sufficiently marked match differs in at most one whole sign.

- 2026-12-12 — Compared the two curled brackets directly and searched their other substitution contexts. The extra three-sign match reuses the verso bracket, and a separate recto match extends only two signs.

- 2026-12-12 — Ignored opening direction in all five matched bracket-mark pairs. Only curled brackets produce new matches of three signs or longer.

- 2026-12-12 — Compared three crowded brackets with clean orientation and dot controls. Reverse ink still obscures the lower marks or bracket junctions at v9.13, v10.25 and r11.10.

- 2026-12-12 — Assigned r5.20 to the unbarred arch after comparing its two legs and the reverse dot with marked and crossed controls.

- 2026-12-12 — Compared three additional potential arches with unbarred, obliquely crossed and dotted examples. Reverse ink overlaps the diagnostic strokes at v4.14, v6.11 and r13.15.

- 2026-12-12 — Matched the two lobes and paired lower ticks at r13.14 to r1.10 after inspecting the reverse writing. Assigned it provisionally to the existing family.

- 2026-12-12 — Compared the four predecessors of the lower-ticked double cup. Two match an overbarred arch, while the new recto example is preceded by a crowded box or arch and stays open.

- 2026-12-12 — Merged the three double-cup families in a repeat trial. Upper ticks and an overbar produce 14 two-sign comparisons, while lower ticks produce none and no trial extends to width three.

- Compared the masked five-sign match at r12.16–20 and r3.11–15 on both faces. The dots above r12.17 disagree with the predicted lower ticks. Both gaps remain unresolved.

- Compared the upper dots and base at r12.17 with the two corner-ledger candidates and three classified corners. No matching combination of corner and upper dots was established.

- Compared the foreground bowls at r17.11 and v10.7 directly with short-stem and tall-staff controls. Added both to r10.18 after checking the longer overlapping strokes against the reverse.

- Followed the bowl at r17.11 to the cup-like shape at r17.12. Reverse writing leaves that sign open, but the comparison establishes a plain single-cup pair at r20.2 and v9.3.

- Tested folding the five single-cup families together. The only longer match is the known r1.14/v6.16 passage extended by a cup with a different upper mark. Neither plain cup adds a match even at length two.

- Checked the bar and upper ticks at the end of the r1.14/v6.16 alignment on both faces. The marks genuinely differ, and reverse ink prevents assigning the next two verso signs from the repeat.

- Scanned the loan passage for ten name and amount cribs under the fixed-letter model. At most two repeat constraints are met by any crib, and the same strength occurs for shuffled letters.

- Checked Appiano and Fossano under a shared fixed-letter key. All 41 full-name placements conflict. Three pairs of starts remain under shortened forms, each supported by only two repeat equalities.

- Checked the three conflicting sign families at the strongest full-name starts on both faces. The right bowl and raised seven still rule out a shared fixed-letter key after removing the two least clear witnesses.

- Checked three unresolved two-upright candidates in the loan passage against matched recto and verso controls. Overlapping uprights and uncertain stroke directions prevent assigning any of the three.

- Corrected the scan comparison tool to use the revised centers at v15.18 and v15.19. Verified both generated crops against the source scan. The ring's upper marks and the curled outline's left edge remain unresolved on the centered views.

- Checked the immediate context of the recentered ring at v15.18. None of the five classified ring families repeats after the r4.2 arm, so the preceding sign does not supply a family assignment.

- Tested the terminal ring's preceding arm as a potential filler. Removing all five occurrences of its family creates no repeated classified window of two through eight signs.

- Counted equal-family pairs at 30 distances in the loan continuation. The highest observed count was four at distance 23, a peak reached in more than a third of fixed-gap block shuffles.

- Fixed the distance at 23 and tested the recto and early verso independently of the loan passage. Their match rates are 6/403 and 2/185, both below the typical shuffled rates at the same distance.

- Tested the constraints at the three shortened Appiano/Fossano placements against 100,000 ordinary Italian passage pairs each. Hundreds of controls fit each pair of starts.

- Froze the three trial name keys and applied them to the earlier ciphertext. Corpus four-letter agreement did not exceed the shuffle controls, and the keys exposed few complete windows.

- Compared three ticked cups and three hanging loops with classified controls on both faces. Opposing ink leaves the base details or mark ownership unresolved.

- Checked how often five identical signs extend by two. Only one of four fully classified pairs extends by both signs, so the two-gap manuscript predictions still require visual confirmation.

### 12 December 2026 · Reconciliation with #1809

- Compared the coordinate exports at 0700bfe3c and f1c8b7c27. They assign 873/1,107 and 863/1,104 respectively. The earlier family ledger lacks the final image reviews.
- Checked the ends of the r8.24–25 bar. Retained the join, withdrawing v12.9 as a family. Kept each matching assignment from the two tables once.
- Compared r14.10, r14.11 and r14.18 with the reverse and control shapes. Kept the cup and right terminal. Withdrew the dotted arch because the lower points also show on the reverse.
- Rechecked the double cup at r13.14 against r1.10 and r16.3. Chose r1.10. Kept the provisional single cup at r11.16 and the loop at r13.9.
- Replayed last_line.py, one_mark.py, the loan windows and the physical line comparison. Verified r4.24–27 and v13.5–8 in the paired scans.
- Tested cycles, base order and gap predictions. The new prediction at r13.18 remains open where reverse ink crosses the slants.
- Repeated the single-gap test, block shuffles and transition-preserving control. Updated the results in LETTER-TESTS.md, NOTES.md and LAST-LINE.md.
- Rechecked successor bases, pair roles and marks. Reran the fixed-letter solver on 886 assigned signs. The combined export leaves 218 unidentified and the cipher unread.

### 12 December 2026 · Lower stroke on recto line 13

- OpenAI Codex GPT-6 for minimumnz. Merged the latest site rebuild and verified the four image hashes. Compared unmatched signs with classified crops using normalized grayscale correlation after background subtraction. The nearest matches often tracked reverse ink.
- Tested the r13.18 prediction by transferring the lower stroke from v9.5 across 25 registrations and three control paths. Checked that the optional trial export changes only r13.18. Kept the reviewed counts unchanged.

### 12 December 2026 · Crossed seven controls

- OpenAI Codex GPT-6 for minimumnz. Tested the v9.5 path on the other 885 classified signs. Compared full crops against opposite-face labels without v9.5 at four reverse weights. Checked r6.7 against v6.18, v6.19 and the matching signs. Only r6.7 and r13.18 change in the optional two-sign trial.

### 12 December 2026 · Both faces and three crop heights

- OpenAI Codex GPT-6 for minimumnz. Checked the four archive hashes and compared each sign with other classified examples from each face across all families. Reviewed the eight unanimous suggestions, two label disagreements and r4.13 on the registered images.
- Reran crossing_controls.py with the default height. Verified the two trial exports against last_line.py by position. The two new proposals at r4.13 and r23.2 are separate from the two earlier crossings. The reviewed export remains unchanged.

### 12 December 2026 · Combined trial and third occurrences

- OpenAI Codex GPT-6 for minimumnz. Verified byte-identical combined exports with input order reversed. Removed each trial change in turn. Tested all 18 proposed third or later occurrences while excluding the matching signs from the image comparisons. Compared r4.13–16, r7.23 and v13.12 against both faces. No change to the reviewed transcription.

### 13 December 2026 · Marks and neighbouring bases

- OpenAI Codex GPT-6 for minimumnz. Compared both faces in both reading directions, downweighted repeated base pairs, and separately shuffled mark names within bases. Recomputed both different-base scores by directly summing residual products. Replayed the four-position trial. No new plaintext assignments.

### 13 December 2026 · Unknown letters inside four-letter windows

- OpenAI Codex GPT-6 for minimumnz. Added optional marginal scoring to letter_trial/fit.cpp and reran the original coordinate trial. Reproduced the earlier 111/116 and 152/330 controls. Compared ten batches per mode on 733, its shuffle, 734, masked 734 and the synthetic cipher. No stable 733 test letters. See LETTER-TESTS.md.

### 13 December 2026 · Contemporary keys and dispatches

- OpenAI Codex GPT-6 for minimumnz. Checked the public DECODE previews and Yale reel 58 index views. No secure alphabet recovered. Matched four earlier May dispatches from Galeotto and three Zürich comparisons to filed decipherments. Verified the 13-row table against a fresh download of Responsive III*.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6, issue #2089. Checked source hashes and four bracket/loop examples on both faces. Tested internal spacing holding ordered pairs fixed, with and without line adjustment. Kept all readings unchanged.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6, issue #2089. Compared all pairs of unclassified positions, checked the reverse at both rising curls and tested the lower bars against ten cross controls. Added a separate two-position trial in footed_cross.py. Main export unchanged.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6, issue #2089. Compared native dot contrast across both faces, checked competing claims from adjacent lines and tested r17.6 at v7.19 and r12.32 in an independent trial. No letter assignments.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6, issue #2089. Tested lower dots and orientation at v10.25 and v9.13. Proposed r7.33 at v10.25 only. Replayed the five image trials together, checked all nine differences and recorded two lost repeats. The shared contrast function reproduces the previous upper-dot report byte for byte.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6, issue #2089. Checked the r18.30 horizontal against the reflected verso and tested the upper dots across both faces. Added an optional sixth trial. Compared both combined exports line by line. Left v4.14 open.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6, issue #2089. Tested the six image trials on fixed opposite-face windows in both directions. Exchanged the verso labels and checked deliberate errors in masked 734. No stable plaintext recovered.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6, issue #2089. Recounted cross, three and cup groups in the comparison with 734. Tested the r17.12 plain cup on opposite-face images, including 886 classification controls. Kept the main export unchanged.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6, issue #2089. Searched both faces for persistent mutual matches. Compared the upper bend of r2.6 with the reflected v2.20 bracket and tested r2.6 as a triangle on a baseline.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6, issue #2089. Excluded the related recto passages from a nearest-image check at v8.18. Tested an extension of the five-sign repeat and kept it optional. Corrected the profile summary against last_line.py.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6, issue #2089. Separated familiar neighbours from new pairs in the alternation test. Recovered the previous masked totals and compared the current signs and bases with 734 before and after removing its 21 nulls. No letter assignments.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6, issue #2089. Kept the pairs fixed and exchanged class assignments within base or mark groups. Checked new pairs separately and recovered the earlier totals in an unrestricted control on 733 and 734. Kept all sign variants separate.
