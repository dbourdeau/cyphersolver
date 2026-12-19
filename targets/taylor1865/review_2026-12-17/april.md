# 11 April, the nine groups in Surget's upper telegram to Maury

**Best working reconstruction** — “brought OUT A CARLOAD OF PRIVATE FREIGHT FOR [?MR] GOODMAN and quite a number of…” This is [Peter Kovacs's proposal](../fr0046a_2026-12-06/README.md). The tests here strengthen the word sequence and the running count. The last title depends on identifying the same sign twice. Keep the proposed readings separate from the [filed text](../v11-0046a-maury_reading.md). No new blind reader has seen this sheet. The writer's spelling, the exact forms and the identity of Goodman are still open.

## Can competing readings account for the marks?

[Image, NARA vol. 11 frame 0046 p. 88](https://catalog.archives.gov/medialive/54/1270/12127054/content/arcmedia/dc-metro/596501-confederate-record-books/chapter-02-volume-011/rg-109-chapter-2-volume-11-0046.jpg). Start at 14, the length of groups 1–4, and finish at 53, where JBFXA gives BALES. These boundaries and the cipher convention are inherited. The phases alone determine 39 **modulo 15**. The marks and earlier readings limit the search here to 40 candidate positions with one omitted. Each of groups 5–13 must give one word. This is a test of that model, not an exhaustive search over every possible segmentation.

Use the [four November transcriptions](../v11-0046a-maury_transcription.txt) as aligned in [Kovacs's script](../fr0046a_2026-12-06/decrypt.py), adding a second slot C/G/K/R to group 6. Keep the union of readings per slot. This permits combinations no single reader chose. The seven positions where the proposal goes beyond this union are the ones under test. No inner plaintext words are passed to the search. Method throughout is known key applied.

1. At **all 40 possible omissions**, first search for words with the fewest letters outside the union, with no special privileges for any position. Minimum four mismatches. Several omissions tie. With the second mark of group 6 excluded, even a string like OFT A CARLOAD IF PRIVATE FREIGHT FOR MD GOODMAN can minimize differences. At this count PRIVATE is exact and unique. FREIGHT and GOODMAN are each uniquely closest at one difference. CARLOAD ties with CARLAUD, found once in the OCR index under “Carlaud, Patrick”.
2. Allow any A–Z at 5.2, 10.1, 11.2, 7.6, 8.1, 12.2 and 13.6. Keep other surviving slots within the union. Score the ten adjacent pairs from the preceding clear BROUGHT through the following clear AND. Each pair observed in the corpus adds one point, regardless of frequency.
3. Then tie the three proposed sets of similar shapes together, with no assigned values. Require the same unknown letter at 5.2, 10.1 and 11.2, a second at 7.6 and 8.1, and a third at 12.2 and 13.6. Omitted signs do not constrain a set. No requirement that the sets be distinct.

The comparison vocabulary has 48,911 distinct types from [seven OCR files](sources.md). It includes names, OCR errors and abbreviations. Tokens use letters A through Z with internal hyphens removed, so CAR-LOAD becomes CARLOAD. Only A and I are eligible one-letter words. Pairs can span punctuation, line breaks, telegrams and page furniture. No probability or significance follows from these counts. A candidate counts once for each omission and word sequence.

| Hypothesis | Candidate combinations | Best pair score | Ties |
|---|---:|---:|---:|
| Seven letters free | 22,208,340 | 8/10 | 9 |
| Three repeated forms | 384 | 8/10 | 1 |
| Seven free, at least three occurrences per word | 1,255,464 | 8/10 | 9 |
| Three repeated, at least three occurrences | 57 | 8/10 | 1 |

**Every maximum omits the second mark in group 6.** In the free test all nine agree on OUT A CARLOAD OF PRIVATE FREIGHT FOR and GOODMAN. Between them, LA, MA, ME, MM, MO, MR, MV, MY and WE tie. When the marks are tied, all 384 combinations give the three letters W, I and T, even before the pair score. That family assignment is an assumption made after seeing the reading.

The winning pair counts in order are 18, 88, 2, 2, 44, 8, 2, 8, 0, 0. The missing pairs are MR GOODMAN and GOODMAN AND. [OR I/47/3](https://archive.org/details/warofrebellion014703rootrich), pp. 858 and 860, has two uses of “a car-load of”, one of cotton yarns and one of salt, cloth and yarns. Neither describes the train in this telegram. The repeated-form test gives the same unique maximum when **each volume in turn is left out**, including 47/3, when its score falls to 6.

## What could falsify this?

The choice of seven unconstrained positions is informed by the answer. [Stress test](stress.out) allows up to seven deviations anywhere among the 39 counted letters. With exact cost seven, maximizing observed pairs alone favors omitting 7.1 and produces strings like OFT TO ARNOLD IF PRIVATE FREIGHT. OCR includes “brought oft” and “oft to” in contexts suggesting OFF, and unrelated passages supply TO ARNOLD and ARNOLD IF. Giving observed triples priority over pairs returns the omission at 6.2, with OFT A CARLOAD OF PRIVATE FREIGHT AND MG GOODMAN. That would require TVR for group 11 where all four readers see initial Y. The phrase test alone cannot recover the full sentence reliably.

The two letters in MR must be ZT under the key. Both ZT and the sixth letter in UASUQTE require the same T at their disputed positions. If group 13 is GOODMAN and 12.2 equals 13.6, only MR among the nine top choices survives. At (621,1270)–(1080,1510) the first letter has a long Y-like descending loop and heavy crossing strokes. Compare the Ys in 11.1 and 17.1, and Z in 10.4. The earlier Y/J/Z disagreement matters. YT gives LR, JT gives WR. Neither FOR LR nor FOR WR scores the extra point for FOR MR. The [title alternatives](personnel.out) include these two near misses. A cross-check on the [40 image crops](shapes.out) gives mixed results.

- In four image comparisons, the closest other crop to each of 2.2, 5.2, 10.1 and 11.2 always belongs to those four. The strongest pair is 10.1 and 11.2. This supports a common form. There is no securely identified W among the controls.
- At 12.2 and 13.6 I see rising strokes with an upper return, without the obvious cross-stroke of several Fs. They do **not** rank among one another's five closest crops in any run. The end of 12.2 sits above a heavy separator. Visual similarity by itself cannot assign T. At 7.6 and 8.1 the small hook and sloping loop differ from the more continuous model Is. Only two settings give 7.6 as the closest neighbor of 8.1. The single counted M may include an ignored mark.
- The comparison uses grayscale contrast against the local background, smoothing, two thresholds, a common pixel scale or resizing each crop to a square, and maximum cosine similarity over small translations. For controls with another example of the same letter, the nearest other **control** has the same label in only 4 to 9 of 14 cases. The sample is small, boundaries were chosen by an informed reader and some adjacent strokes intrude. These tests cannot certify letters.

Contemporary context provides no secure identification. A [University of Alabama study, appendix II p. 72](https://ir-api.ua.edu/api/core/bitstreams/1b4e45bc-766b-4693-9ae3-e057bd6e08e1/content#page=82) lists Duke W. Goodman as a Mobile wharfinger. I found no direct link to this shipment. The proposed name carries no initials. Keep it separate from the clear question about Mr Fresenius later in the message.

## Independent review and reproduction

Generate the offline form from the original JPEG with [sheet.py](sheet.py). Give an unexposed reader only sheet.html. The file contains cropped pixels and a response form, with no answer letters, site numbers, key or target labels. The native mode preserves original decoded pixel values. The optional grayscale view stretches contrast. Save the JSON before closing the tab. Keep the private table, proposed answers and this report separate until responses are saved. Each row is identified by study and item. Report exact readings, alternatives, confidence, control errors and uncertain calls separately. Treat a multiple-letter reading on group 6 as a separate observation. No results or review grades are inferred from producing the form.

The 40 items comprise the seven disputed signs and all of group 6, two further doubts in groups 2 and 4, ten comparisons and twenty control crops. Controls are manuscript readings with support in the transcriptions. They can be wrong. There are no secure same-hand controls for all three proposed letters. The sheet is a research aid. No recipient was contacted.

    python3 -B vocab.py /path/to/ocr
    python3 -B leave_one_out.py /path/to/ocr
    python3 -B stress.py /path/to/ocr
    python3 -B sheet.py /path/to/0046.jpg /path/to/output 6811217
    python3 -B shapes.py /path/to/0046.jpg

Use Python 3 with Pillow for the sheet and Pillow plus NumPy for shapes. Comparisons and rankings are in [vocab.out](vocab.out), [leave_one_out.out](leave_one_out.out), [stress.out](stress.out) and [shapes.out](shapes.out). The first three scripts can run with the standard library. The free-letter test saves counts for each final word and score. It stores only a few example histories. The first attempt to enumerate all histories was stopped to limit memory use.
