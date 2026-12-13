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
transcription and mechanical output cover 72 selected runs (7 reviewed, 65 provisional). The total
number of cipher words on the leaf is still unmeasured. Faint points,
some code groups, most of the opening and the remainder of the
postscript still require transcription. The K in the dateline and
some of the clause boundaries remain open.

[Coordination and source comparisons](https://github.com/dbourdeau/cyphersolver/issues/1839)

## Remaining gaps

- Most cipher runs of frame 4 and the connecting script between the sampled passages - blocker: not-attempted; whole-letter transcription and a measured word share are the next step.
- Faint dot counts in the 65 provisional runs (alternatives in braces in frame04-replay.txt) - blocker: not-attempted; to be retried at native resolution before any is called illegible.
- The capital K before *am Grol* in the dateline and in the postscript, and the nomenclator signs not yet matched - blocker: open-codes; C 667 frames 43-55 not yet searched sign by sign.
- Most of the postscript (arrival, illness, departure, neutrality at Cleve) - blocker: not-attempted beyond the sampled runs.

## Escalation

- [x] siblings: the 1609 letter on S 995 frame 7 and its contemporary list on frame 9 used as controls for dates, names and places; the lower grid of C 667 frame 55 identified by Brice Dudout (targets/nassau1620)
- [x] clear-pages: frame 5 (address, then another letter in clear) and the loose alphabet sheet on frame 3 checked; neither is a decipherment of this letter
- [ ] known-keys: the full nomenclator tables of C 667 (frames 43-55) against every sign on frame 4
- [x] print: Groen van Prinsterer, 2nd series, vol. II, October 1606 pages checked; no counterpart
- [ ] key-rebuild: nomenclator values from context once the letter is transcribed
- [ ] retry: whole-letter transcription of frame 4, then the word share by the read bar
