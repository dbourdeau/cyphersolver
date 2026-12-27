# collins1862: three coded lines from John Overton Collins to his wife Catherine, 1862

Status: read. All 30 coded words are exactly what the key gives (`docs/_replay.py`); none is supplied or changed.
Catalogue: none. Submitted by Andrew Sabo (issue #3767, 25 December 2026).

## The letter

John Overton Collins served in the 10th Virginia Cavalry and wrote home to his wife, Catherine Scruggs Collins. The page is
the second of a letter of 1862; it carries no date of its own. It describes a camp near a battlefield, and is signed "Good By
My Dear wife from your affectionate Husban J O Collins". Lines 17 to 19 are partly in code.

- Image: a descendant's scan, `1862_example_code.jpg`, shared on r/Genealogy on 29 April 2024
  (https://drive.google.com/file/d/1maR9J0Ca4I0n7NmDzS0y4ElbuteTD7Wv/view). The rights are the family's, so no image or crop
  is kept here.
- Collins's papers are at the Virginia Museum of History & Culture (Mss1 C6944 a, 119 items, 1857-1865). Whether this page is
  among them is not established.

## What it says

He writes that it was about betting, that she has not let him know how it turned out, and that he would like to be with her
talking about the same thing now. The clear sentence before the code refers to a talk they had when John Edge was there. What
the matter was is not stated. There is nothing military in the coded lines.

## The code

Nine letters are written as figures and every other letter as itself; words are divided as in plain writing.

| a | e | i | o | u | t | s | n | r |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

The five vowels come first, in order, then four frequent consonants. Compare `marcus1844`, a whaling journal with vowels
1 to 5 in the same way and different consonants.

## How it was read

1. The submitter's agents transcribed the lines from the scan. A second agent, working from the scan alone, agreed on 29 of
   the 30 groups and found the same key; the one difference (the first sign of *b2638g*) was settled as b (issue #3767).
2. The key came from the coded lines: the clear consonants leave the figures standing for vowels and common consonants, and
   *k84w* know, *h4w* how, *84w* now, *36* it, *1b456* about, *65982d* turned fix the values.
3. The submitter's script tries every assignment of the nine figures to letters not used in clear and reports one that makes
   every group an English word. It needs the `wordfreq` package and was **not** run again in the review.
4. Review, 25 December 2026: the 30 groups were compared with the scan by an AI agent and agree with the transcription.
   No person has checked it.

## Transcription doubts

- b2638g (line 1) - read: first sign b; checked: image, decode; same shape as the b of *b2* in line 2, and t is always 6.
- 846 (line 1) - read: 8, blotted under the insertion; checked: image, decode.
- m2 (line 1) - read: m2, with a loop before it taken as a flourish; checked: image, decode.

## Remaining gaps

None in the coded lines. Not known: the date of the letter within 1862, where the original is, and what the matter was.

## Escalation

Not needed: every coded word is read. The other letters of the collection were not seen; whether they hold more code is open.

## Statistical validation

`docs/_validate.py` (25 December 2026) on `validation.tsv` (104 signs, the key's own output), model en-modern: **pass**. The key scores
-1.625 per letter; 200 random keys average -6.901 (z = 8.2); keys fitted to shuffled text reach -3.584 at best (z = 15.3). The text
is very short, and most of the consonants are in clear, so this is a weak check beside the 30 whole words.
