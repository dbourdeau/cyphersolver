# Criterion for Clave E on the second batch of CEHM-Carso DCXXI, written 27 Dec 2026, before any key is applied to these pages

Pages: DCXXI 2.132.2, 3.245.2, 3.246.1, 6.597.1, 6.605.1, 6.609.1, 7.667.1, 7.669.1, 7.697.1, 7.698.1, 7.720.2 (page 1 of each).

## What is NOT blind
The copyist has seen all the pages: the Spanish clear around the cipher, pencil and ink notes of the time on several pages,
and on 7.667.1 a typed clear under the cipher lines. The key "Clave E" is the one used on 4.370.1 and 6.593.2 (first batch),
where its fit was already known. An earlier criterion failed for this key because shuffled copies still printed its whole
words; this one is written knowing that.

## Measure (letters only)
The key is targets/servin1923 key as held on branch dudout/charles1922-2712, unchanged. A code whose value is one letter is a
"letter code". A code whose value is longer (a word, a syllable, a name) is a boundary: it counts neither above nor below the
line. CH, LL, RR count as letter codes. Score = letters from letter codes that lie inside a lexicon word of 4 letters or more
made only of letter codes (best segmentation, no word crossing a boundary), divided by all letters from letter codes.
A code without a value counts as one uncovered letter.
Lexicon: targets/ballesteros1908/verification/lexicon_es_v1.txt, unchanged.

## Controls
(A) 200 keys where the one-letter values are permuted among the letter codes (keeps the letter counts of the table).
(B) 200 keys where ALL values, words included, are permuted among ALL codes (score computed with each key's own letter codes).
Seed 2712.

## Pass
For a page with 40 cipher groups or more: at least 90 % of groups have a value, score >= 0.50, and score at least 0.20 above
the best of 200 in (A) and in (B). For all pages together (pooled): the same. A page under 40 groups cannot pass alone; it
rests on the pooled result and on the sense of each word in its clear sentence, and this is said.

## Independent check
7.667.1 carries a typed clear under its cipher. Key values are compared with that clear group by group (the copy of the
cipher and of the clear is frozen before). Expected: at least 0.95 of compared groups agree.

## Counting
Unit: a cipher word (or name) in the page. Clean = the key gives it letter for letter, every group copied without doubt, and
it fits its sentence. Typist's or writer's slips are holes and are listed. Notes of the time are not used to repair a word;
they are reported. "read" needs 0.95 clean words and a passed test (own or pooled), "read in part" 0.80.
No correction to the key is made before the measure. A value proposed afterwards is stated as added after the test.
