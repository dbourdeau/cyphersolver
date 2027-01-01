# AHE 0001/027940 f. 29 compared with f. 28, the clear telegram of the same day

**Status: the test fixed beforehand was not met, for the second time (below). f. 29 stays "decoded, not counted as read".** Next to it, a plain comparison of word order, set beforehand without a pass mark, points to f. 28 as the clear text of f. 29. All copies, lookups and judgements are by Claude models; no person has checked them.

Second pass on the telegram of #5693, whose folder holds the lookups and the first test. Archivo Histórico de Euskadi (AHE), 0001/027940 (Badator 3431671), images 28 and 29. No key value is added or changed.

## What the two sheets are

- **Fact.** Image 28 is a form of the telegraph office of the Presidency of Euzkadi, headed "( C L A V E )", from the President to the Bayonne delegation "Y CONSUL", stamped 1 February 1937. A pencil note at the top reads "a la Embajada rusa en Bilbao". The message is in clear and has 16 words.
- **Fact.** Image 29 is the delegation's report of 2 February. It copies a cipher telegram *received* on the 1st, then adds a sentence in clear: the Spanish consul "tiene igual demanda" and is trying to get the data.
- We had expected the groups of f. 29 to *answer* f. 28. **They do not seem to.** No group has a value about an answer, a consul or data being gathered; that is only in the clear sentence, which stands below the groups in the delegation's report. The groups carry the request of f. 28, which went from Bilbao to Bayonne.

## Word order (descriptive, no pass mark)

Compared: 15 dictionary entries of f. 29 (without the suffix group 76413 and the hole), plus AVIADORES and RUSOS, against the 16 words of f. 28. Two words agree when their first four letters do. The count is the longest run of agreements in the same order.

| | in order |
|---|---|
| f. 29 | **15 of 17** |
| best of 200 random orders of the same items | 9 of 17 |
| mean of the 200 | 5.4 |

The two that the rule misses are *Ver* (f. 28 has "vean") and *Nos*, which f. 28 writes joined to its verb. Seen by eye they stand in the right places too, and so does the suffix *-mente*. `compare.py` repeats the count on texts typed from the archive's viewer.

**Analysis.** This is strong evidence that f. 28 is the clear text, sent in code with small changes. It is not a blind result: the first pass and a reading of f. 28 were known when the rule was written, and the comparison uses f. 28 itself.

## What f. 28 settles, and what it does not

[places.tsv](places.tsv) lists the places, by group number and not in message order.

- **68530 is the plural here, not the gerund** (*Nombradía* taken as "nombres"). The published key allows both.
- The headwords the first pass had bent by sense are supported: *Requerir* as "requerimiento", *Nombradía* as "nombres", *Proporción* as a verb, *Facción* as "faccioso".
- **68501 and 76415 stay open.** They stand together where f. 28 has no word at all, between the opening clause and the request. Whatever they say is not in the clear text. 76415 gets no value.
- Two forms differ: the code opens with a "we" mark where f. 28 has a gerund, and has a singular imperative where f. 28 has "vean".
- **DGEB, CEBE and PGPE: hypothesis only.** f. 28 names two addressees and one sender. Two strings at the start and one at the end fit that: the Bayonne delegation, the consul, and the President. The letters themselves are not proved.
- No airman is named on either sheet.

## The test

One measure, hashed before the images of f. 28 were opened. Sheet of 201 lines: f. 29 and 200 random orders of its own 22 groups and two strings, shown as bare headwords. f. 28 was used only for the plural of 68530; 68501 kept its key value and 76415 stayed a hole, counted zero. Two judges, who were told not to open anything else, marked the places that make a coherent telegram. For f. 29 the lower judge counts, for the controls the higher. Pass mark: 0.85, and 0.30 above the best control.

| | f. 29 | best of 200 controls | mean of controls |
|---|---|---|---|
| Judge 1 (Claude Opus) | 16 of 22 (0.727) | 11 of 22 (0.500) | 0.118 |
| Judge 2 (Claude Sonnet) | 0 of 22 | 5 of 22 (0.227) | 0.001 |
| **Score under the hashed rule** | **0.000: not met** | 0.500 | |

- Both judges answered all 201 lines, so the rerun allowed for blank answers did not apply. Judge 2 accepted one line only, a control, and described most of its work as a quick pass.
- Judge 1 alone would not pass either: 0.727 is under 0.85, and the gap is 0.227.
- Judge 1 took the last 18 items of f. 29 as one message, the longest run on the sheet. It left out the first six: the opening needs an added "en", which the rules did not allow, and 68501 stands before the hole. It also said that it grew more lenient in the second half; f. 29 was line 154.
- Changes from the first test: random orders instead of random values, no word list, and a rule stated to the judges for all lines that a headword may stand for its word family.

SHA-256 of the protocol: `c421b5a40f697e9bc2788acb899645cd6476349126e25df052a49d43ad2c718b` (on our machine only, not posted beforehand).

## The copy of f. 28

Three blind copies, then an arbiter with the images. The body of the message is the same in all three, and the same as an earlier reading by another Claude model. One letter is faint: the *a* of "vean". The foot of the sheet is outside the captures.

## Prior work

The sweep of 6 December 2026 in this repository (`research/sweep_2026-12-06_500_americas_rah_salazar/spain_archive_coverage.md`) had already described both images and noted that they may be the same message. This comparison supports that note. The key is the work of the [lizaso1937](../../NOTES.md) contributors. No network was used, so blogs and print were not searched again.

## Texts and images

The archive allows its images for private use only. No image, no full text and no full cipher is included; f. 28 is quoted by single words and short phrases.
