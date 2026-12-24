# Penn LJS 455, ff. 60v-61r: a passage in invented signs in an alchemical book (catalogue 12202)

Status: attempted, open

Worked 24 Dec 2026 (one session). **Not read.** The signs behave like text, but not like Arabic written one sign for one letter.
No reader of Arabic has checked the clear text quoted here; it is a model reading.

## The document
- University of Pennsylvania, Kislak Center, LJS 455, *Fawa'id al-habib* by Ibn al-Baha', "[Egypt?], [1400?]" (Penn's record). Public domain, OPenn.
- Master scans `0294_0123.tif` and `0294_0124.tif` (3859 x 5039). The signs run from f. 60v line 6 to f. 61r line 4, in several recipes.
- Earlier work, read first: Brice Dudout, `research/sweep_2026-12-24_penn_ljs455/` (two copies, tests, clear text) and
  `research/hunt_2026-12-23/penn3/` (two copies, key tests, solver).
- `transcription.txt`: 333 signs in 43 classes, one row per line. Not a fresh independent copy: it starts from the second copy of
  `penn3` (made from the masters) and settles its doubtful signs by eye on the masters. Names are shapes, not letters
  (A upright, H hook like ha', K like kaf, U arch, HK small hook, BX box, FI triangle).

## What the page says about the signs
- The scribe checked his copy: two groups are put in with red-dotted carets (over f. 61r line 1 and beside lines 2-3), each with a mark that
  looks like *sahh* ("correct"). They are not in the transcription.
- The remark after the passage: "I have not seen [doubtful word] in the world anyone more foolish of mind than the one who *tarjama* this". *Tarjama*
  can mean "enciphered" (Dudout).

## Results, 24 Dec 2026
Letter model: al-Jildaki, *Durrat al-ghawwas*; al-Jawbari; al-Biruni, *al-Jamahir*; al-Razi, *al-Mansuri* (OpenITI). The clear words on both sides of a run
are given to the model. Every test is ranked against shuffles of the same signs. Controls are passages of al-Jawbari enciphered with similar sign counts and
copying errors; that book is also in the model, so the controls are a little easier than the real case.

| Test | Result |
|---|---|
| Is the order random? (`struct_test.py`, 3,000 shuffles) | **No.** Repeated pairs 142 against 122 on average, p < 0.001; without the upright 48 against 38, p = 0.01. K W X A M W K H (f. 60v line 21) comes back as W X A W K H on line 22 |
| Upright = alif or lam, others one letter each (`runsa.py al`) | no better than shuffles (6th of 13); 11 of 12 controls score above the best of those shuffles |
| Upright = alif or any other letter (`sweep.py`, 27 pairs) | beats 6 shuffles for 25 of 27 letters: no letter stands out |
| One sign, one letter (`sweep.py`) | 1st of 51, upright = alif and hook = lam, but no words. Backwards it does about as well |
| **The same, upright and hook left in place, the rest shuffled** (`decide.py`) | **14th of 31: nothing left.** Controls first in 8 of 8 with 0-6 % copying errors, 3 of 4 with 12 % |
| Upright means nothing (`decide2.py`) | 17th of 21; controls first in 6 of 6 |
| Upright joined to the next sign / the sign before | 21st and 9th of 21. **Not decided:** 71 classes here, 40 to 50 in the controls |
| Free model, any sign several letters (`run.py`) | useless: makes passable Arabic from shuffled signs too. Its output is not a reading |

So the good score of the simple model comes only from the pair upright + hook looking like the article *al-*. A one-sign-one-letter cipher of Arabic, in any
alphabet and with several signs per letter, is very unlikely unless many signs are
miscopied: the test caught every control at 6 % errors and three of four at 12 %.

## Still possible, not tested
- Pairs of signs for one letter, signs for words or substances, or a rearranged text.
- A language other than Arabic (Coptic, Greek and Hebrew letters share some shapes: T, V, inverted V, 9, cross, psi). An idea only.

## Other signs in the volume
- F. 58r line 21 (image 0118): an oval on a long stroke, then 1 1 3 7 3 4, where the recipe names its substance. In the digit code with zeros left out, 1 3 7 3 4 is
  *al-'ilm / al-'alam* (24 of 26 words with those digits in al-Jildaki). **Possible only:** the first 1 and the oval stay unexplained, and that
  the word is a cover name was not found in a source.
- The slanted groups in the margin of f. 60v and the series on ff. 166v-167r: not read.

## Second copy
Three web searches on both titles and the author: only Penn's own records. *Transformation of Knowledge* (2006), p. 110, not seen.

## Remaining gaps
- the whole passage - blocker: no-key-material; no key in the volume (all 477 images seen by the `penn3` reader), no second copy found

## Escalation
- [x] siblings: the other sign groups of the volume looked at (ff. 58r, 166v-167r); too short, no gloss
- [x] clear-pages: none; the margin marks beside the passage are not a decipherment as far as can be seen
- [x] known-keys: letters at face value, reversed abjad, Arabe 2562, LJS 51, 441, 456 and Ibn Wahshiyya tried by the two earlier sessions; none fits
- [x] print: no edition or study found
- [x] key-rebuild: the annealing runs above
- [n/a] retry: no key to retry with

## Transcription doubts
- H with a closed or dotted foot against H - read: H; checked: image; the two may be different signs
- angles and small hooks (C, G, E, HK) - read: as in transcription.txt; checked: image; sizes vary and the split between them is a judgement
- arch and inverted V (U, ^) - read: two signs; checked: image; few examples

To rerun: put the four OpenITI texts in `corpus/` (`jaldaki.txt`, `jawbari.txt`, `biruni.txt`, `mansuri.txt`), then `make_units.py` and the scripts. Logs are in `logs/`.
