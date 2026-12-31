# Coenraad van Beuningen to the burgomasters of Amsterdam, 9 March and 6 April 1668 (not in the catalogue): two letters in a shifting number alphabet

Status: in progress (read in part). 9 March: 20 of 29 cipher words are sure (68.9%, cut to 68%). 6 April: 23 of 36 (63.8%) from the numbers alone; the note in the margin gives 12 more words. No first reading is claimed: notes in the margins of both pages give most of the text in clear.

## What it is

Van Beuningen, Dutch envoy to Louis XIV, writes to the burgomasters of Amsterdam during the peace talks of early 1668. Four short passages on one page are in numbers.

- He gives a way to see France's real intention, and then to take measures in time.
- The Brandenburg ministers told him the King had promised to keep his offer open until the middle of May.

## The key

The alphabet is a b c d e f g h i k l m n o p q r s t v w x y z (v for u and v, y for ij).

- Each letter has three numbers in a row, from 28 to 99.
- The first number of a passage names the letter that starts at 28. With 13, n is 28-30, o is 31-33, and so on, running round.
- Numbers of three or four figures stand for words. Here only 1197 occurs.

| passage | setting | cipher words | sure |
|---|---|---|---|
| 1 | 13 | 10 | 10 |
| 2 | 11 | 7 | 5 |
| 3 | 7 | 4 | 3 |
| 4 | 10 | 8 | 2 |

`key.tsv` writes the rule out for these settings, for 24 (Wagenaar) and for 22 and 23 (6 April 1668).

## The letter in Wagenaar

Wagenaar (vol. XIII, p. 333) prints a letter of May 1668 with words over the numbers. The rule gives them at setting 24, from the OCR text:

- 37 98 80 90 83: cyrvs
- 33 63 44 94 32 68 40 45 81: alexander
- 89 44 81 85 80 70 88 93 44 69: vertrowen (printed "vertrouwen")
- 48 71 79 86 89 97 69: fortvyn

The OCR has "04" for the setting 24. The page image was not opened.

## Checks

- The rule was found on passages 1 and 2 and Wagenaar, so these are no test of it.
- Passages 3 and 4 use two other settings. Most of them had been decoded once by eye before the test was written down.
- For the test, a second reader copied the numbers without knowing the key. Mean log-probability of letter pairs: -3.227 with the rule, -3.406 for the best of 200 shuffled alphabets, -3.654 for the best of the 23 other settings (`measure.py`, `measurement.txt`).
- The only part unseen before the test has 13 letters, too few for a test of its own.

## The letter of 6 April 1668 (view 546): read in part; the margin gives the word codes

The same volume has a second letter with numbers, views 542-550, headed "6 april 1668" by a filing hand. Nine lines on the right page of view 546 hold 138 numbers, with clear words between them. A note in the margin, in another hand, gives the hidden words in plain Dutch.

Trevor, the English envoy, is strongly inclined to meet the King's wishes and is sure his orders will allow it, if the States give Van Beuningen the same instruction. The Emperor's resident thinks Spain should settle on the terms offered.

**How much is read:** 23 of 36 cipher words (63.8%) from the numbers alone. With the note in the margin, a decipherment of the time, 35 of 36 are known; the 12 words that come only from it are not counted.

**Count with the margin (31 December 2026).** By the answers to #4889 and #4993 a word that a clear text of the time gives on the same sheet counts as read. A new blind reader copied the margin; nine of the 13 word codes were confirmed. That makes 31 of 36 (86.1%), or 32 with the first 914, which the plan of 26 December left out. The bar is 34, so the letter is not read at 95%. Rule, reading and limits: `count_2026-12-31/README.md`. The figures below are the count of 26 December.

- 23 are spelled by the numbers with the rule of the 9 March letter, nothing added: 63% of the words from the numbers alone.
- 12 are word codes whose word comes from the margin.
- One, the first 914, is left out. The plan asks for a matched word on both sides, and nothing stands before it. The margin has "Heer" there.

| code | word in the margin | code | word in the margin |
|---|---|---|---|
| 213 | keijser | 926 | hij (twice) |
| 270 | haer Ho: Mo: | 1028 | ordres (a small mark, 6 or s, stands after it) |
| 510 | (de) koning | 1073 | resolut(e), with "lyck" spelled after it |
| 584 | Spanjen | 1128 | sijn Ed |
| 818 | daer | 1166 | van de |
| 914 | heer | | |

Where two codes stand together (1128 1073; 1166 213), the margin gives the words but not where one ends. The split is ours. Seen afterwards: from 818 to 1166 the words run in alphabetical order (daer, heer, hij, ordre, resolut, sijn, van), which supports it. 1197 in the 9 March letter would then come after "van", as "vrede" does; it stays a hole.

**First try: failed.** On small screen views (figures 6-7 pixels high) two copies agreed on 92 of 135 numbers, and the planned test failed: -4.351, with 111 of 200 shuffled alphabets as good or better (`prereg0406.md`, `measurement0406.txt`). After that failure a lead was found: keep setting 24 to the end (`explore0406.py`).

**Second try, on larger views: passed.**

- Two new readers copied the numbers without the key or the earlier copies. All 138 are the same. They used the same four views, so this is not proof of each number.
- A new plan was written and hashed before the new copies were decoded (`prereg0406b.md`; the hash is local only). It tests the lead and the first plan's rule side by side, with 1000 shuffled alphabets and the 23 other settings.
- This is a repeat on the same page, not a test on new text. Before the plan, some letters had been seen in the first run, two letters of line 1 had been worked out by eye, and the margin had been seen.

| | letter pairs | score | best of 1000 shuffled | best other setting | margin words found | best shuffled |
|---|---|---|---|---|---|---|
| lead: 24 to the end | 80 | -2.927 | -3.374 | -3.836 | 10 of 19 | 1 |
| rule: every number 1-24 sets | 98 | -2.595 | -2.970 | -3.732 | 14 of 19 | 3 |

- Both pass. Passage 3 decides, as planned: -2.584 at its own setting 23, -4.109 at 24. So the rule stands as first written, and the lead was wrong at the end of the page. The 10, 12 and 14 of the first copies were misread.
- The settings are 22, 24 and 23. Each ranks first of 24 on its own passage. The change from 22 to 24 falls inside a word: te|gemoet.
- The first word of line 8 in the margin was read "heer" by one reader and "den?" by the other. A third reader, shown only the lower half of the note, has "heer". That reading came after the test.

## Transcription doubts

- `83?` (p2.g04) - read: te; checked: image, decode, transcription; second reader has 81 or 87. Hole.
- `33? 34?` (p2.g05) - read: nemen; checked: image, decode, transcription; second reader has 11-37 and 74; the margin has nemen. Hole.
- `37` (p2.g06) - read: mogen; checked: image, decode, transcription; second reader has 97, but the 3 has the shape of the 3 in 32 just before it. Kept.
- `92` (p1.g08) - read: ryck; checked: image, decode, transcription; first reading 97, second reader 92. Kept as 92.
- `83` (p2.g07) - read: vereysschen; checked: image, decode, transcription; second reader has 83 or 87. Kept as 83.
- `63` (p3.g04) - read: sy; checked: image, decode, transcription; second reader has 61 or 63, both s. Kept.
- `67` (p4.g01) - read: by; checked: image, decode, transcription; second reader has 87 or 67. Kept as 67.
- `34?` (p3.g03) - read: die; checked: image, decode, transcription; second reader has 84. Hole.
- `58?` (p4.g02) - read: syne; checked: image, decode, transcription; both readers have 58 (v); e would be 85-87. Perhaps a slip of the pen. Hole.
- p4.g03, p4.g04, p4.g06, p4.g07 - read: propositie, conditien, middel, van; checked: image, decode, transcription; blurred, and the second reader calls these lines unsafe. The margin supports the words. Holes.

## Remaining gaps

- p2.g04, p2.g05, p3.g03, p4.g02, p4.g03, p4.g04, p4.g06, p4.g07 - blocker: illegible: a sharper image of view 493 is needed
- p4.g05 `1197` - blocker: open-codes: the margin may read "vrede" (peace) here; not sure
- letter of 6 April 1668, 12 word codes known only from the margin - blocker: open-codes: no other letter with these codes is known
- letter of 6 April 1668, first `914` - blocker: open-codes: "heer" by the margin and by the second 914; not counted under the plan

## Escalation

- [x] siblings: no other passage in numbers seen on the overview images of views 478-537, too small to be certain; view 546 (6 April 1668) has one, see above.
- [x] clear-pages: the marginal notes used.
- [x] known-keys: the 1653 and 1666 tables do not fit (other ranges); 1676 and 1678 are of another type and were not run.
- [ ] print: for 6 April 1668, OCR of De Witt's Brieven (1723-25) and Wagenaar XIII searched, nothing found; Japikse's edition not fully searched (see PRIOR_ART.md).
- [x] key-rebuild: done, by rule.
- [ ] retry: done for 6 April; 9 March still needs a sharper image.
- [ ] physical: the original not seen.

## Who

Found, transcribed and read by Brice Dudout with Claude agents, 25 December 2026. No person has checked the numbers against the image. The place of writing was not seen on the images.
