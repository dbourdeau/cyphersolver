# Penn LJS 455, ff. 60v-61r: a passage in invented signs in an alchemical book (catalogue 12202)

Status: attempted, open

Worked 24 Dec 2026 and 27-28 Dec 2026 (two sessions). **Not read.** The signs behave like text, but not like Arabic written one sign for one letter.
No reader of Arabic has checked the clear text quoted here; it is a model reading.

## The document
- University of Pennsylvania, Kislak Center, LJS 455, *Fawa'id al-habib* by Ibn al-Baha', "[Egypt?], [1400?]" (Penn's record). Public domain, OPenn.
- Master scans `0294_0123.tif` and `0294_0124.tif` (3859 x 5039). The signs run from f. 60v line 6 to f. 61r line 4, in several recipes.
- Penn names Akbar among the former owners; its record mentions no signs.
- **Credit:** Brice Dudout's note (PR #3455, merged 23 Dec 2026, US time) was the first in the repository; the project's hunt found the signs separately the same day.
- Earlier work, read first: Brice Dudout, `research/sweep_2026-12-24_penn_ljs455/` (two copies, tests, clear text) and
  `research/hunt_2026-12-23/penn3/` (two copies, key tests, solver).
- `transcription.txt`: 333 signs in 43 classes, one row per line. Not a fresh independent copy: it starts from the second copy of
  `penn3` (made from the masters) and settles its doubtful signs by eye on the masters. Names are shapes, not letters
  (A upright, H hook like ha', K like kaf, U arch, HK small hook, BX box, FI triangle).

## What the page says about the signs
- The scribe checked his copy: two groups are put in with red-dotted carets (over f. 61r line 1 and beside lines 2-3), each with a mark that
  looks like *sahh* ("correct"). They are not in the transcription, and stand in a thicker ink. *Qabil* ("collate") in the margin lower down.
- F. 60v line 16: *bayad* ("blank") and five marks in red, so the exemplar probably had a gap there.
- The remark after the passage: "I have not seen [doubtful word] in the world anyone more foolish of mind than the one who *tarjama hadha l-wad'*" (this composition or arrangement). *Tarjama*
  can mean "enciphered" (Dudout).

## Results, 24 Dec 2026
Letter model: al-Jildaki, *Durrat al-ghawwas*; al-Jawbari; al-Biruni, *al-Jamahir*; al-Razi, *al-Mansuri* (OpenITI). The clear words on both sides of a run
are given to the model. Every test is ranked against shuffles of the same signs. Controls are passages of al-Jawbari enciphered with copying errors and 33-39 sign classes (43 in the real text),
each ranked against only 8 shuffles; that book is also in the model, so the controls are a little easier than the real case.

| Test | Result |
|---|---|
| Is the order random? (`struct_test.py`, 3,000 shuffles) | **No.** Repeated pairs 142 against 122 on average, p < 0.001; without the upright 48 against 38, p = 0.01. W X A M W K H (f. 60v line 21) comes back as W X A W K H on line 22 |
| Upright = alif or lam, others one letter each (`runsa.py al`) | no better than shuffles (6th of 13); 11 of 12 controls score above the best of those shuffles |
| Upright = alif or any other letter (`sweep.py`, 27 pairs) | beats 6 shuffles for 25 of 27 letters: no letter stands out |
| One sign, one letter (`sweep.py`) | 1st of 51, upright = alif and hook = lam, but no words. Backwards it does about as well |
| **The same, upright and hook left in place, the rest shuffled** (`decide.py`) | **14th of 31: nothing left.** Controls first in 8 of 8 with 0-6 % copying errors, 3 of 4 with 12 % |
| The same, repeated by the page reviewer (`controls_harder.py`) | al-Jawbari test section taken out of the model: 24th of 31. Controls with 42-43 sign classes, as in the real text: first of 21 in 9 of 12 (4 of 4 clean, 2 of 4 at 6 %, 3 of 4 at 12 %), worst 4th |
| Upright means nothing (`decide2.py`) | 17th of 21; controls first in 6 of 6 |
| Upright joined to the next sign / the sign before | 21st and 9th of 21. **Not decided:** 71 classes here, 40 to 50 in the controls |
| Free model, any sign several letters (`run.py`) | useless: makes passable Arabic from shuffled signs too. Its output is not a reading |

So the good score of the simple model comes only from the pair upright + hook looking like the article *al-*. A one-sign-one-letter cipher of Arabic, in any
alphabet and with several signs per letter, is unlikely unless many signs are
miscopied: with as many sign classes as the real text the test put 9 of 12 controls first and none below 4th of 21.

## Second session, 27-28 Dec 2026: the upright as a prefix (`prefix/`)
Still **not read**. What was added is about structure, not text.
- **The upright is not a letter of Arabic, nor several letters under one sign.** It stands next to itself in 8 of 96 places (8 %) and at distance two in 34 of 88 (39 %).
  Of 2,603 sets of one to five of the 16 commonest letters making up 24-35 % of a text, none does both: sets that avoid themselves as much (up to 14 %) reach at most 28 % at distance two, and sets that
  reach 35 % at distance two stand next to themselves at least 24 % of the time (`subs.py`, al-Jildaki, al-Jawbari, al-Razi).
- **It behaves like a prefix to the next sign.** If a unit is either one sign or upright + sign, with a share of 0.42 upright units, the gaps 2, 3, 4, 5 between uprights should number
  about 30, 17, 10, 6; they number 32, 18, 12, 3. The plain cross (12 examples) never follows an upright. An upright put in at random before letters (a null) would give the same gaps, but that was tested on 24 Dec and did not fit.
- Spacing on the page (`gaps2.py`): from an upright to the next sign the median gap is 27 px, from a sign to the next upright 42 px (p < 0.0001). Letter shapes can cause this. For the hook sign alone the direction is the same, but
  p = 0.05 and 0.22 (`gaps3.py`): suggestive only.
- In such units the passage is 244 units of 73 kinds, index of coincidence 0.026 (Arabic about 0.074).
- **Doubles:** the same unit stands twice running 16 times, 6 expected from shuffles; Arabic letters give 4.4 on average, 16 or more in 0.05 % of passages (`dbl3.py`). This speaks against any letter cipher in these units, **but 8 of the
  16 are pairs of the hook sign**, whose form runs from an angular to a rounded head and may be two signs. Without them 8 are left, which Arabic reaches in 10 % of passages. Not decided.
- **Solver on the units** (`solve.py`, five-letter model): the real text is 21st of 21 against shuffles, reversed 18th. **This proves nothing:** on 16 artificial ciphers of the same length and number of signs the solver found only 2-23 % of the letters, and they
  ranked anywhere from first to sixth of seven. If the units are right, the passage is too short for its number of signs, and no key found by such a search can be trusted.
- Two more web searches on the two titles: only the Penn copy.

## Still possible, not tested
- Pairs of signs for one letter, signs for words or substances, or a rearranged text.
- A language other than Arabic (Coptic, Greek and Hebrew letters share some shapes: T, V, inverted V, 9, cross, psi). An idea only.

## Other signs in the volume
- F. 58r line 21 (image 0118): an oval on a long stroke, then 1 1 3 7 3 4, where the recipe names its substance. In the digit code with zeros left out, 1 3 7 3 4 is
  *al-'ilm / al-'alam* (24 of 26 words with those digits in al-Jildaki). **Possible only:** the first 1 and the oval stay unexplained, and that
  the word is a cover name was not found in a source.
- Seen by the `penn3` reader and not worked on here: f. 1r (upside down, trimmed), f. 54r line 17 (digits), f. 181r (three signs).
- The slanted groups in the margin of f. 60v and the series on ff. 166v-167r: not read.

## Second copy
Five web searches (24 and 27 Dec 2026) on both titles and the author: only Penn's own records. *Transformation of Knowledge* (2006), p. 110, not seen.

## Remaining gaps
- the whole passage - blocker: no-key-material; no key in the volume (all 477 images seen by the `penn3` reader), no second copy found

## Escalation
- [x] siblings: the other sign groups of the volume looked at (ff. 58r, 166v-167r); too short, no gloss
- [x] clear-pages: none; the margin marks beside the passage are not a decipherment as far as can be seen
- [x] known-keys: letters at face value, reversed abjad, the partial Arabe 2562 key and LJS 456 run as keys by the two earlier sessions; LJS 51 and 441 compared by sign shape only; of 82 Ibn Wahshiyya alphabets (Hammer 1806) two covered enough signs to be tested; none fits
- [x] print: no edition or study found
- [x] key-rebuild: the annealing runs above; upright + sign as one unit run 27-28 Dec 2026, controls fail at this length
- [n/a] retry: no key to retry with

## Transcription doubts
- H with a closed or dotted foot against H - read: H; checked: image; the two may be different signs
- angles and small hooks (C, G, E, HK) - read: as in transcription.txt; checked: image; sizes vary and the split between them is a judgement
- arch and inverted V (U, ^) - read: two signs; checked: image; few examples

To rerun: put the four OpenITI texts in `corpus/` (`jaldaki.txt`, `jawbari.txt`, `biruni.txt`, `mansuri.txt`), then `make_units.py` and the scripts. Logs are in `logs/`.
