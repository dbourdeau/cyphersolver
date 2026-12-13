# Wilhelm Ludwig of Nassau to Johann and Georg, Grol, 30 October 1606

Status: in progress (review of PR #1843, 11 Dec 2026): selected passages read in part; most cipher runs not yet transcribed, so no word coverage and no write-up yet.

Partial reading with known key, catalogue 566. The extant body has
clear German intermixed with a dotted grid alphabet and signs for
names, places, common words and dates. The letter discusses the
writer's father's death, travel in winter, opening the will and
administering the territory. The working reading also identifies a
warning about enemy incursions and a postscript about possible
neutrality at Cleve. Its writing face and postscript are on
S 995 frame 4. Its French address is on frame 5 left.

The lower grid of C 667 frame 55 reads the alphabetic groups. In the
opening the same shapes give *meine reise* in the lower grid and
*meare neake* in the upper grid. The 1609 manuscript control and the
family, city, month and number tables support the identifications
listed in [the selected code signs](selected-code-signs.tsv).
[The working reading](frame04-reading.md) gives the evidence and
[the selected translation](translation.md) follows manuscript order.
For image locations
and prior work see [letter extent](letter-extent.md).

Run `python replay_frame04.py` from this directory. The sample
transcription and mechanical output cover 78 selected runs (7 reviewed, 71 provisional). The total
number of cipher words on the leaf is still unmeasured. Faint points,
some code groups, most of the opening and the remainder of the
postscript still require transcription. The K in the dateline and
some of the clause boundaries remain open.

[Coordination and source comparisons](https://github.com/dbourdeau/cyphersolver/issues/1839)

## Remaining gaps

- Unindexed signs on frame 4 and the connecting script between the sampled passages - blocker: not-attempted; whole-letter transcription and a measured word share are the next step.
- Faint dot counts in the 71 provisional runs (alternatives in braces in frame04-replay.txt) - blocker: not-attempted; to be retried at native resolution before any is called illegible.
- The capital K before *am Grol* in the dateline and in the postscript, and the nomenclator signs not yet matched - blocker: open-codes; C 667 frames 42-55 checked for K, full sign inventory pending.
- Most of the postscript (arrival, illness, departure, neutrality at Cleve) - blocker: not-attempted beyond the sampled runs.

## Escalation

- [x] siblings: the 1609 letter on S 995 frame 7 and its contemporary list on frame 9 used as controls for dates, names and places; the lower grid of C 667 frame 55 identified by Brice Dudout (targets/nassau1620)
- [x] clear-pages: frame 5 (address, then another letter in clear) and the loose alphabet sheet on frame 3 checked; neither is a decipherment of this letter
- [ ] known-keys: the full nomenclator tables of C 667 (frames 43-55) against every sign on frame 4
- [x] print: Groen van Prinsterer, 2nd series, vol. II, October 1606 pages checked; no counterpart
- [ ] key-rebuild: nomenclator values from context once the letter is transcribed
- [ ] retry: whole-letter transcription of frame 4, then the word share by the read bar

## 12 December 2026 · Opening and dateline

Two additional runs in [the reading](frame04-reading.md#12-december-2026--advice-and-a-number-in-the-opening)
support provisional *rhatsam* and a number 4 before an unresolved
nine-cell word. Run `python3 opening_check.py` for the spelling test.
Wilhelm Ludwig’s 1603 letter CCCIV supports [*Lager* for K](names-and-dateline-k.md) in the date. The key value remains conjectural.
The earlier review covered the original 72 runs. The additional runs and proposed identifications dated 12 December have not received that review.

## Transcription doubts

- Opening after *aber*, cells 3–6. The shape sequence admits *atsa*. Points remain uncertain in frame 4 and the loose sheet covers the area on frame 3.
- Opening after probable 4, cell 8. Read as a box in both frames. The conjecture *gebrvdere* requires a bracket. All unresolved point counts retain question marks in the TSV.
- B14 sample 59. Visible empty cup and two vertically arranged points in the last corner. The fourth corner previously read as i may have a point. Retained both i and s. The loose sheet hides the comparison on frame 3.
- P06–08, new samples 75–77. Both photographs leave uncertain boundaries before *gelegen* and at the next line opening. The second arch of 77 has a weak right side. See the [line notes](frame04-reading.md#12-december-2026--line-order-and-the-left-edge-of-the-postscript).

## 12 December 2026 · States General

The [key and 1609 control](vocabulary-signs.md#the-states-general-at-the-start-of-the-postscript)
suggest *General Staten* for the first postscript sign. This is probable. Only one box outline survives here and group 30 (United Provinces) looks similar. The preceding
word remains a guess. Run `python3 line_order.py` to locate all 78
samples in writing order. The [index](line-order.tsv) also flags
unassigned marks, including another possible K in P08.

## 12 December 2026 · The winter passage

B14 begins with the *der* pattern. The next five signs admit *Frost*
if the trace in the fourth corner is a point. This is a conjecture.
See [the manuscript comparisons](winter.md) for the measurements,
the 1609 pronoun control, and the postscript ending *Sachen … ich*.
Two [reopened point counts](winter.md#a-decision-about-the-journey) admit *entschlossen* on B15.
The [phrase search](winter.md#testing-the-two-verbs-together) finds *begeben entschlossen* once, with no intervening letter. The [cup stays open](winter.md#how-much-does-the-cup-resemble-a-filler).
The 78 samples now contain 312 fixed positions, 229 with unknown
dot counts and six with open shapes.

## 12 December 2026 · The long group after Moritz

[Sample 65](postscript-65.md) may refer to the siege works.
*Circumvallation* is a unique nearest match as a prefix in the period
texts. It conflicts with two outlines and two further point counts
and remains a hole. Run `python3 postscript_check.py` for the corpus
search, permutations and damaged control. No transcription change.

## 12 December 2026 · Possible fillers

[Sample 78 and the 1609 comparison](winter.md#b13-before-the-february-date)
give a possible second use of abbreviated titles. The open middle mark
could also be a null. No 1606 symbol has been discarded.

## 12 December 2026 · The word after four

[Sample 74](frame04-reading.md#sample-74-after-the-four-bars) now has
a contextual translation. The comparison with the 1609 images favors
*Gebrüdere* in six of eight combined searches. Two final outlines
remain hard to separate. The strict transcription is unchanged.

## 12 December 2026 · The opening and the date

[The opening](frame04-reading.md#the-opening-in-ordinary-script) separates
the writer’s wish to see his father again from the plans for his own
journey. [A 1607 letter](dateline-replay.md#a-single-date-in-1607) to
his brothers supplies a single Old Style date and two arrival phrases.
The calendar and the subject of the arrival at Grol remain open.

## 12 December 2026 · Who would meet?

[The dots before four](frame04-reading.md#the-pronoun-before-four)
favor “we four brothers”. If so, the writer includes himself among
the four. Two weak peripheral marks and the disputed letter in
*gebrvdere* keep the phrase conjectural.

## 12 December 2026 · What kept Ernst Casimir in The Hague?

[The word before Sachen](frame04-reading.md#testing-the-two-halves-of-the-hague-word)
may refer to wedding affairs. *Hochzeitlichen* is the only candidate
within one sign of the joined transcription in the two collections.
The eighth sign still looks like a bracket where t requires a corner.

## 12 December 2026 · The assemblies

[The B07–09 passage](frame04-reading.md#assemblies-and-the-governorship)
may refer to the territory Wilhelm Ludwig governed. His own 1604
letter describes two concurrent winter assemblies. The 1606
manuscript leaves the location and exact connection uncertain.

## 12 December 2026 · A spelling from the writer’s own letters

[Printed parallels](nassau-words.md) fill the vocabulary gap in B08.
Wilhelm Ludwig used *gelegentheit* in letters of 1584 and 1602 as
printed. Both match the twelve cells. The t at position 8 remains
an inference from spelling because the points are indistinct.

## 12 December 2026 · The subject of the illness clause

[Sample 76](frame04-reading.md#is-there-a-pronoun-before-the-illness)
might include *er*. The first trace coincides with a sloping line,
and the image comparison fails both h controls. The person who fell
ill remains unidentified.

## 12 December 2026 · Boundary at the start of P08

[Two possible lengths for sample 77](frame04-reading.md#p08--does-the-cup-end-sample-77)
give different dictionary matches. The point checks in `postscript_boundary.py`
leave both unresolved. No changes to the replay or totals.
