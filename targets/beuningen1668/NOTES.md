# Coenraad van Beuningen to the burgomasters of Amsterdam, 9 March 1668 (not in the catalogue): four passages in a shifting number alphabet

Status: in progress (read in part). 20 of 29 cipher words are sure (68.9%, cut to 68%). No first reading is claimed: the margin of the page gives most of the text in clear.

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

`key.tsv` writes the rule out for these settings and for 24, the one in Wagenaar.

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

## Escalation

- [x] siblings: no other passage in numbers seen on the overview images of views 478-537, too small to be certain.
- [x] clear-pages: the marginal notes used.
- [x] known-keys: the 1653 and 1666 tables do not fit (other ranges); 1676 and 1678 are of another type and were not run.
- [ ] print: De Witt's Brieven and Japikse not searched.
- [x] key-rebuild: done, by rule.
- [ ] retry: with a sharper image.
- [ ] physical: the original not seen.

## Who

Found, transcribed and read by Brice Dudout with Claude agents, 25 December 2026. No person has checked the numbers against the image. The place of writing was not seen on the images.
