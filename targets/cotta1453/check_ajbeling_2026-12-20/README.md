# Which marks distinguish Cotta’s signs?

**The dot works in the letters. It explains only a small part of the difference between the two editions.** In the four letters of catalogue 2403, two readers independently saw 18 low dots and 49 plain forms. All 67 agree with Jakub Frąckiewicz’s choices of *g* and *a*. One more form is doubtful. His distinction between *ef* and *es* is visible both on the sheet and in the correspondence. On R5495, the proposed *proceduto* and the last *la Signoria Vostra* have graphic support. The proposed *duxe* still turns on a faint mark.

Andrew Beling matched the key and published R5495 and four partial decodes on 14 December 2026 ([#2285](https://github.com/dbourdeau/cyphersolver/pull/2285), [#2306](https://github.com/dbourdeau/cyphersolver/pull/2306)). Frąckiewicz, Historical Cipher Decipherment Laboratory, supplied the revised key, signs, sentences and translations on 16 December ([#2552](https://github.com/dbourdeau/cyphersolver/issues/2552), [#2553](https://github.com/dbourdeau/cyphersolver/issues/2553)). The maintainers reproduced his decoder on 17 December. This is an image check and a comparison of the two sets of files. The original test, both profiles and both editions stand as deposited.

The proposed [update in #2838](https://github.com/dbourdeau/cyphersolver/pull/2838) credits
Frąckiewicz’s sibling evidence for the last word sign and prints *[d]uxe* with the first letter
supplied. The image check supports that caution. Its 58/63 and the outside edition’s 60/61 use
different divisions and different editorial conventions. The checks below concern the individual
forms and the two outside folders. They do not replace that reading or its count.

## Sources and readers

Biblioteca Statale di Cremona, ms. Albertoni 97, f. 48r, dated 8 March 1453, [DECODE](https://de-crypt.org/decrypt-web/RecordsList) R2853, PDF p. 61, right leaf (1754 × 1197 opening). Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 nos. 137, 143, 144 and 167 and cart. 1598 nos. 21–25 and 33. The tables use DECODE record numbers, [Frąckiewicz’s row numbers](../outside_KubaFracek_2026-12-16/edition.txt) and approximate pixel centres from the upper left of the unscaled images. Only the top slip of R5498 uses this key. R5445 shares the edition file but uses [Johannes Bonus’s key on f. 47r](../../bonus1453/), so it is excluded.

Andrew Beling with AI agents, 20 December 2026. The inspecting reader (GPT-6, high effort) saw the earlier sign catalogues, recorded the key and a sample of slips before consulting the proposal, then checked the revised lists on the images. A second reader of the same model classified the 68 cropped forms without the values, individual verdicts or decodes. That reader knew that one form might be difficult. A third reader of the same model examined the sheet and a separate sample without the proposed readings. The 14 December blind readers used different sign names in places. A form such as `lam` must be interpreted in the key that goes with the transcription.

## The four letters of catalogue 2403

[All 68 positions](lambda.tsv) in manuscript order. Low dots are between or just below the feet. Roofed and ring-headed forms are excluded. At position 53 (R5444.08 after π) both readers found a ragged left leg, with no secure detached dot. The 14 December reader I marked this `lamf?|lam`, so the trigram script had only 67 choices to make.

| Record | Dotted | Plain | Open | Comparable to earlier settlement | Changed | Letter distance before → after |
|---|---:|---:|---:|---:|---:|---:|
| R5437 | 2 | 4 | 0 | 6 | 3 | 66 → 63 |
| R5443 | 7 | 22 | 0 | 21 | 0 | 208 → 208 |
| R5444 | 7 | 20 | 1 | 27 | 5 | 82 → 78 |
| R5467 | 2 | 3 | 0 | 5 | 0 | 14 → 14 |

The comparison changes only those forms, in order, on rows with equal inventories. It leaves out R5443.07, .14 and .15 (4/3, 1/3 and 3/2 forms respectively in old/new lists). Reader I explicitly recorded cut lines at L08, L15 and L16, one higher because the first strip is blank. Gaps at the strip edges are visible on the full frame. For example, two plain forms near the end of .14 lie to the right of the superscript in the area the old reader lost.

On 59 comparable signs there are eight changes. Even perfect choices for every one of the 68 old positions could improve at most 68 words **at fixed word boundaries**. The earlier 206/423 was an estimate with long unread runs. The editions divide them differently. Instead, the last column compares each old raw decode with the revised raw decode, before and after just the eight changes. Count insertions, deletions and substitutions on folded letters, retaining one # per unvalued unit and excluding clear passages. The total drops from 370 to 363. More differences come from the transcription, other key distinctions and lacunae. Neither string is ground truth.

## Transcription doubts

**R5444, positions 51–54.** Andrew Beling checked the four shapes in the sample on 20 December.
He read 51 and 52 as plain, leaned toward plain at 53 and saw the dot at 54. He also pointed
out the mark well below 51. In the full image (1758 × 886 pixels), the feet of 51 on row 08 end
at about y = 434. A strip of clean paper separates them from the stroke at (1216,448), which
continues into the upright of an L-shaped sign on row 09. The point at (1323,477) is instead
between the feet of 54. On 53 the ink at the left foot remains joined. We cannot exclude a dot
touching the foot. The register keeps it open, leaving 67 clear examples.

[The other 38 locations](other_marks.tsv) cover every occurrence of the four long-tailed arc forms and of the closed double bar in the revised lists. These were checked against the proposal. Only the sample and the 68-position panel had separate blind checks.

* **Lambda.** On the small key image one reader saw a point low inside the form under *g* (A2.07), the independent reader did not. Neither resolved a dot on A3.01 under *a*. Both distinguished the roof at *f* and ring at *p*. The evidence for the dot is strongest in the letters. Compare R5443.02 after the hash and .03 after the reversed c with lower loop with the same two dotted forms explicitly recorded by [reader D](../../cotta1453b/verification/check/R5499_readerD_transcription.txt) as `{lam.}` in R5499.03. Each copy also has an undotted form nearby.
* **Arc and dash.** The 16 instances labelled SV have a wave below the dash (partly stained at R5507.06). The six COMO have a plain tail, the one QUANDO a wave above and the four QUANTO a low dot. On the sheet B11 has two joined minims at the right end. Its contracted heading permits *la Signoria Vostra*. The expansion is editorial. R5495.06 at (364,468) has the lower wave already described by [reader C](../verification/blind_C/letter_C.txt). Compare [reader H](../../cotta1453b/verification/reader_H/R5437.txt) on R5437.02, “cusps below”. This corrects the earlier *como* and *quando* assignments. For the shorter crossed form CHE, the heading at B02 is plausible. The two tiny forms B02/B03 and the third heading cannot be assigned securely here. The four X-like marks with a ring at the right foot in R5495 still support the earlier contextual *che*.
* **Reversed c.** D1.16 (*ef*) has two horizontal strokes closed at the right, D1.23 (*es*) one. The lower dot in the old description is unnecessary. All eleven proposed *ef* positions show the two bars. Compare the single bar at R5495.01 (928,212 and 1487,211) and .04 (1244,370). The early reader H actually marked the double bar `{rc=H}` at R5437.04 and R5444.02 and .09. The early reader E separately wrote that form on R5496.10 and .12, opposite R5497.10 and .12. This supports *efeto*, *prefato*, *Stefano* and *defeto*. The early reader D wrote only `rc=` at R5499.13. An upright is visible at the right edge there.
* **R5495.** At (925,320) in .03 a 2 has its base crossed once, like the form in R5437.04. At (550,420) in .05 a 7 has an upright through the right end of its top bar. The second is D2.14 *oc*. It gives *proceduto* where assigning both marks to *b* gave *prbeduto*. The assignment of the first to *b* also uses repetitions and context. The lambda at (1257,319) has a roof, compatible with *f*. The last 3 in .03 and the 3 before the last two signs of .05 both have clear bars (*e*), missed in the earlier blind lists. Thus *ne* in .03. At (944,269) in .02, both old readers wrote a barred 3. The new inspection sees only a broken pale trace above it. Plain 3 gives *duxe* and barred 3 gives *e uxe*. We cannot settle it from the sense. In *Ser*, *opera* and *intendere* only the upper dot of the proposed *er* is clear, so *el* remains possible. *Sig[n]oria* still needs its supplement.
* **Other proposed readings.** The small marks under the horizontal in R5467.03 (492,203) and R5444.11 (about 1220,565) look like dots rather than secure loops. *Perveniva* and *intendesse* assume *en* instead of *ep*. R5507.04 shows an L with marks inside the angle, .05 the base of a sign through a stain and .06 a t with a possible speck above. The three words *hale*, *sono*, *dice* remain doubtful, as in the submission. In R5444.07 the hole is real. At R5496.14 the hole in *rem[o]viate* falls after the second m. R5497.14 supplies the o. The fold on R5497.01–02 hides line ends preserved in R5496. These are two witnesses of one letter. R5498.03–04 and R5499.03 have ink blots. The last two slips on the R5498 image have different sign systems.

## Mechanical comparison

Run `python3 -IB targets/cotta1453/check_ajbeling_2026-12-20/check.py` from the repository root. It reads both outside folders in place, checks each line against the key after undoing editorial interventions, then runs the comparison in `docs/_replay.py` on the actual readings. It excludes clear text, joins words broken by terminal hyphens, including *scriv[ess-]*, and displays the editorial substitutions as marked. These are counts of agreement with the contributor’s files. They cannot serve as verified reading shares.

| Record | Exact by contributor’s conventions | Marked | Record | Exact by contributor’s conventions | Marked |
|---|---:|---:|---|---:|---:|
| R5437 | 50 | 0 | R5496 | 306 | 2 |
| R5443 | 210 | 2 | R5497 | 301 | 3 |
| R5444 | 121 | 1 | R5498 | 96 | 1 |
| R5467 | 25 | 0 | R5499 | 207 | 2 |
| R5495 | 60 | 1 | R5507 | 78 | 0 |

The 60/61 in this version of R5495 uses different word divisions from the 57/62 on main at 66e1fec1d66. The code reports all question marks, bracketed gaps and three explicit suppressions of `lam^` separately. Suppression overrides the key’s *f* on R5444.04 and R5499.07–08. A questioned sign still supplies its proposed value for this comparison. A blot or cancellation without a supplied word creates no word in the edition. Choices between `7` and `7ob`, `8` and `8n`, *os/om* and *r/ot* can also use context. The risk remains even in the exact column. The second reader ran the script twice and independently reproduced the ten counts by stripping clear passages and counting joined words with and without editorial brackets.

The two post-hoc copy comparisons reproduce at 0.937 for R5443/R5499 and 0.957 for R5496/R5497, above the best of 200 shuffled keys (0.782 and 0.789, seed 27). Each revised 2403 decode also scores above 1,000 shuffles on Beling’s Italian trigram model. Scores in table order for those four are −2.480, −2.511, −2.478 and −2.606. The script shuffles lower-case one- and two-letter values with seeds 1 through 1,000. Longer words stay fixed. These controls check consistency of the system. They cannot certify particular marks.

## Remaining gaps

* A sharper photograph of Cremona f. 48r is needed for the word headings, minute dots, and the exact match of the crossed 2 to the alphabet. The present copy cannot settle them.
* High-resolution colour images of the Milan slips are needed for the faint bar on R5495, lower dots and loops, the malformed R5444.08 sign, stains and possible cancellations. A duplicate or a contemporary decipherment is needed where paper is lost or the scribe used the same form in different ways. R5444’s closing abbreviation *ut S.* also needs a parallel ending.
* No dated covering letter or independent text here establishes the identities on R5495. Lydia Cerioni’s 1970 edition and the relevant printed Sforza correspondence remain unchecked. A full independent transcription of all ten witnesses would be needed before using these mechanical figures as evidence for a new profile assessment. This check covers the named forms and damage. It leaves all other signs under their existing authorship.
