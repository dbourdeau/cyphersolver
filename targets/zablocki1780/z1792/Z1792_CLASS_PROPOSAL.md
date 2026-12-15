AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# zablocki1780: class per piece for the 37 despatches of 1792 on the sure-word count (Z1792, 5 Dec 2026)

**Proposal: every one of the 39 pieces is *read in part*. None is read.** Sure-word shares run from 0.687 (No 294) to
0.922 (No 282), all under the 95% bar, counted per piece and never pooled.

**Why it matters.** This answers the request for a count by the 19 Nov 2026 rule (README Conventions: "A word is read
when the key gives it, or the plain text beside it does, with nothing supplied"), with the open transcription
differences counted as holes, in place of the "holes / words" figures.

**How it was counted** (pre-registered; hash on #1023, issuecomment-7429435499, before the run):

- Readings of record: the v8 readings of 4 Dec 2026 (fresh blind copies, key v8, strict convention: every supplied
  letter a hole), reconciled word by word with the filed readings (`readings/No*.fr.md`, key v6.3).
- A word is sure only when v8 reads it with nothing supplied, the filed reading has the same word unmarked, and none of
  its groups is one of the 169 groups where the fresh copy disagrees with the first transcription. Where the two
  readings differ, the v8 word stands only if the key ledger records a sign-level reason (the code's value changed
  from v6.3 to v8); otherwise it is a hole.
- Share = sure words / cipher words. Class: read at 0.950 or more with reviewer grade A (the short-text floor under 40
  words); read in part with grade A or B; else decoded, not read.
- Of the 169 open groups, 161 fell on words already holes and 8 made a read word a hole. Between 0 and 28 words per
  piece became holes for an unexplained difference with the filed reading.

**Reading check.** `docs/_check_reading.py --file` on each counted reading: no piece at the readable mark (0.70); 6 in
the marginal band (248, 258, 261, 265, 272, 280); 33 under 0.45. The class rule takes coherence from the reviewer's
grade (A or B for all 39), not from the check, which the README says cannot be the verdict. The reviewer before
merging should weigh the PR template's line that a document with holes in most sentences is *decoded, not read*.

## Per piece

| piece | cipher words | sure | share | C8 | reading check clean share | proposed class |
|---|---|---|---|---|---|---|
| 248 | 732 | 620 | 0.847 | A | 0.5 | read in part |
| 258 | 397 | 321 | 0.809 | A | 0.45 | read in part |
| 259 | 654 | 540 | 0.826 | A | 0.387 | read in part |
| 260 | 946 | 788 | 0.833 | A | 0.449 | read in part |
| 261 | 324 | 257 | 0.793 | A | 0.515 | read in part |
| 262 | 520 | 405 | 0.779 | A | 0.333 | read in part |
| 263 | 783 | 635 | 0.811 | A | 0.4 | read in part |
| 264 | 717 | 574 | 0.801 | A | 0.38 | read in part |
| 265 | 331 | 264 | 0.798 | A | 0.543 | read in part |
| 266 | 484 | 399 | 0.824 | A | 0.326 | read in part |
| 267 | 235 | 197 | 0.838 | A | 0.4 | read in part |
| 268 | 420 | 341 | 0.812 | A | 0.375 | read in part |
| 269 | 310 | 260 | 0.839 | A | 0.323 | read in part |
| 270 | 437 | 347 | 0.794 | A | 0.364 | read in part |
| 271 | 444 | 353 | 0.795 | B | 0.409 | read in part |
| 272 | 485 | 408 | 0.841 | A | 0.66 | read in part |
| 273 | 611 | 489 | 0.800 | B | 0.426 | read in part |
| 274 | 589 | 476 | 0.808 | A | 0.424 | read in part |
| 275 | 428 | 351 | 0.820 | A | 0.432 | read in part |
| 279 | 623 | 512 | 0.822 | A | 0.443 | read in part |
| 280 | 600 | 490 | 0.817 | A | 0.492 | read in part |
| 282 | 51 | 47 | 0.922 | A | 0.444 | read in part |
| 284 | 237 | 186 | 0.785 | A | 0.385 | read in part |
| 285 | 302 | 217 | 0.719 | B | 0.344 | read in part |
| 286 | 454 | 325 | 0.716 | B | 0.298 | read in part |
| 288 | 384 | 310 | 0.807 | A | 0.41 | read in part |
| 289 | 434 | 333 | 0.767 | A | 0.378 | read in part |
| 290 | 248 | 183 | 0.738 | B | 0.259 | read in part |
| 291 | 778 | 594 | 0.763 | B | 0.307 | read in part |
| 292 | 234 | 175 | 0.748 | B | 0.28 | read in part |
| 293 | 605 | 469 | 0.775 | B | 0.426 | read in part |
| 294 | 268 | 184 | 0.687 | B | 0.233 | read in part |
| 296 | 631 | 498 | 0.789 | B | 0.317 | read in part |
| 297 | 275 | 207 | 0.753 | A | 0.4 | read in part |
| 298a | 783 | 616 | 0.787 | A | 0.364 | read in part |
| 298b | 375 | 296 | 0.789 | B | 0.308 | read in part |
| 300 | 234 | 164 | 0.701 | A | 0.308 | read in part |
| 249annex (attached) | 141 | 111 | 0.787 | A | 0.444 | read in part |
| 298slip (attached) | 37 | 27 | 0.730 | A | 0.429 | read in part |

Full table with hole causes: `Z1792_SURE_WORD_COUNT.tsv`. Working files, scripts, the pre-registration and both
stamp sets (FreeTSA, Sectigo, OpenTimestamps) are on the PC folder of the run and can be added on request.

## Limits

- AI only: copies, decode, readings, review and count were made by AI agents (Claude Opus 5.5). No person has checked
  them against the images.
- The v8 readers knew key v8; the filed readers worked from key v6.3.
- The 169 open groups are first-pass comparison figures; none has been settled on the image.
- No `profile.json` change is made here: the proposal goes to the maintainer first.

The checks were done with AI tools and no person checked each record by hand.
