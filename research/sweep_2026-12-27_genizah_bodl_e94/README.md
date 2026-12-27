# Bodleian MS. Heb. e. 94, fol. 23 verso: three lines "in cipher" (27 Dec 2026)

Claude session, model `claude-opus-5-6`, for Daniel Bourdeau. Catalogue no. e. 94/15; Princeton Geniza Project (PGP) 19535.

**Result: not a cipher. The three lines are numbers in Coptic numerals (the zimam or "epact" numerals of Egyptian accounts),
written upside down to the rest of the page.** About 40 of the 52 signs and half of the 23 or so numbers are read firmly; what they count is not known.
Closed as `not_cipher`; it should not go into the catalogue.

## What it is

A paper leaf of accounts in Judaeo-Arabic: men listed by name and trade, with an amount under most names, many struck out. The
lower half of the verso is blank except for three lines of signs at the foot. The Bodleian catalogue says "Verso, half blank, and 3
lines in cipher". The writer (or someone else) had turned the leaf round before writing them.

## The numbers

Leaf turned 180 degrees, lines top to bottom, read left to right. "?" marks a doubtful sign. Details in `transcription.txt`.

| Line | Signs | Numbers |
|---|---|---|
| A | 700? 50 6, 10? 20, 100 90? 2, 40 8, 200? 40, 70? 4, 30 8, 30 2, 30 8 | 756?, 10? 20, 192?, 48, 240?, 74?, 38, 32, 38 |
| B | 300 90? 6, 90? 6, 300 30 8, 40 3?, 60? 2, 30 2, 100 50 6 | 396?, 96?, 338, 43?, 62?, 32, 156 |
| C | 100 40 4, 20 4, 30 2, 30 2, 2 (1? below), 100? 20, [90?] 6 | 144, 24, 32, 32, 2, 120?, 96? |

There are 52 signs. The division into numbers comes from the order of the values, not from visible spaces.

## Why this is certain as a kind, though not in every figure

1. **Shapes.** Turned round, the common signs match the numeral chart one by one: w = 2, epsilon with a long bar = 6, h = 8,
   9-shape = 4, L joined to w = 20, J with a loop = 30, w over a foot = 40, U = 50, Z = 300, 2-shape = 100. The same forms stand
   on ENA 3923.11 verso (PGP 10245), a full page of such numerals.
2. **The same numerals stand under the names on this leaf**, the right way up: the barred 6 and the 3 with its long bar on both
   sides, 20 followed by 4 on the recto.
3. **Order.** In numbers written high to low, hundreds are followed by tens and tens by units. Of the 52 signs, 41 have a value
   settled by shape. They give 16 such pairs, and one ten or hundred followed by something not lower.

| Control (`scripts/number_test.py`) | As many ordered pairs, and as few exceptions |
|---|---|
| same signs in random order, 1,000,000 trials (mean 8.8 pairs) | 6 trials |
| text kept as it is, ranks dealt at random to the sign classes, 200,000 trials | 0.011% |
| the same with 100 and 20 also left open (13 pairs, no exception) | 0.40% |

The last two are the fair tests against a cipher, because they keep the repeats of the text. The shapes were read before the test
was run, but the choice of 100 (not 10) for the 2-shape was helped by its place; that is why the third row leaves it open.

## Are they numerals standing for Hebrew letters, as in T-S 13J18.19 (1139)?

**No.** Read by value they give no sentence (line B: ש ? ו ? ו ש ל ח מ ג ? ב ל ב י/ק נ ו), and letters would have no reason to fall
into hundreds, tens, units. One piece looks like Hebrew, בלבינו "in our heart", if the 2-shape is taken as 10. It is a chance result:
it cuts across the numbers (..2, 32, 156).

## T-S NS J359, side 2 (PGP 8773)

The line of about 17 signs is the same numeral system, already the right way up, in another hand. The repeated group is 30 6, that
is 36, twice, probably followed by 39. Three or four signs near the middle look like 20. The rest was not worked out.
The likeness to line B is the barred 6 after a hooked sign; the hooked signs differ (30 there, 90? here).

## Readings that were wrong, and what they show

The first hours went on the lines as photographed, upside down. Three false leads came up:

- **Samaritan letters.** Upside down, 30 looks like bet or resh, 2 like yod, 6 like he, 300 like lamed, 4 like tet. Signs 4 30 2 30
  then read טביב "physician". Fixing those values and solving the rest scored below all 40 real Genizah texts treated the same way.
- **"Allah".** The run 30 2 30 2 2 plus a sign has the letter pattern of אל אללה. With those letters fixed, the solver's score
  was normal for a real text (24 of 40 real texts as low or lower) and better than all 40 random dealings. **It passed both controls
  and is wrong**: the repeats come from 32, 32, 2.
- **Free solving.** On 30 real texts of 49 letters the solver found at least 80% of the letters in 7, and 50% in 11. Its best
  score on our signs (-0.92 a letter; -0.86 with doubtful signs merged) lies in the range of its wrong answers.

Lessons: turn an unread Genizah verso before anything else (the image screen of 26 Nov had already found five such leaves), and test
"is it numbers?" before solving. A plausible crib that passes a score control is still not a reading.

The solver's language model was built from the PGP transcriptions (`princetongenizalab/pgp-text`, 10 million letters).

## Prior print

Web searches of 27 Dec 2026 for the shelfmark with cipher, cryptography, secret script and with the names of Genizah scholars gave
only the Bodleian and PGP records. No one was found to have identified the lines. The J277 key (CUL Or.1080) uses other signs.

## Not checked

- What the numbers count, and whether they add up to amounts on the leaf.
- The doubtful signs: 90? (three times), 700?, 200?, 60?, the stained end of line C. Someone who reads zimam numerals should settle them.
- Tables of numerals at Manchester (JRL Ar. 392, L 259): their image server did not answer. Wikimedia's file server refused after
  two images (429) and was not used again. The 1806 plates of Ibn Wahshiyya were downloaded but not screened, since the question had
  been answered.
- The Bodleian and PGP could be told of the correction (nothing sent).

## Files

`transcription.txt`; `candidates.json` (one row, closed); `scripts/`: `signs.py` (boxes and values), `number_test.py`,
and the failed cipher tests `solve.py`, `cribtest.py`, `texts_wrong_way_up.py`, `build_corpus.py`.
