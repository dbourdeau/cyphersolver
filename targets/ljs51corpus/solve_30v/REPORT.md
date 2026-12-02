# 30v.7: the block "he wrote to him after that", deciphered (2 Dec 2026)

## The cipher

f. 30v l.7-13 (OPenn image 0084_0065): 81 signs in 20 word groups, lengths 5 2 3 3 2 2 7 3 7 4 4 7 3 4 4 2 3 7 5 4.
The page above it (l.1-6) ends the item of 30r.4: the verses on the slave girl and the old man, whose last words are
اظن الشيخ من اكناف نجد; then "as for my lord al-ʿAlāʾī, he did not write out the verses; the cipherer wrote for us in
his own hand مولانا الشيخ من وسط نجد لا من الاكناف, so it was known that he had solved it; then he wrote to him after
that" (ثم كتب له بعد ذلك). The block follows with no solution after it; f. 31r begins another item.

## Steps

1. **Verse-corpus search** (`corpus_search.py`, the method of `solve_12v/tolerant.py`, on the 27 Nov transcription
   `chain.py`): 31.9 million letters (ar-classical-poetry, 788,143 verses, and the five Mamluk corpora). Best position
   50 violations; halves 17 and 18. The planted control (46v.11 + 13r.1) came out at 12 against 46. Not a text of the
   corpora.
2. **Blind annealing** (`anneal.py`, `lang` model ar-classical-poetry, order 5, with the dividers as spaces; 12
   restarts): no restart read, but all of the better ones agreed on S11 = ا, S2 = ل, لا for group 5 and three rhyme
   words الا‥ا‥ (groups 7, 12, 18). Best score -220.14.
3. **Dictionary beam search** (`wordbeam.py`: every group a word of the corpora, 189,463 word forms, one letter per
   sign, a group may be skipped at a penalty): the best keys gave عن الاكناف, وفي, مفنن, كامل الاوصاف, الارداف, rhyme in
   -اف, with three groups that would not make words (1, 10 or 14, 15).
4. **The clear line.** الاكناف is the last word of the cipherer's line on l.5 of the same page. That line without its
   first word, الشيخ من وسط نجد لا من الاكناف, has the word lengths 5 2 3 3 2 2 7: groups 1-7. On the 27 Nov labels it
   takes the signs with 2 conflicts in 24 (the sign S6 would be م in من, س in وسط and ج in نجد).
5. **Re-read of the ayn-like signs** on the master at 2x. The twelve signs that the 27 Nov inventory had under S6, S10
   and S15 are five shapes (`chain_v2.py`): S6 angular, like the hand's ٤ (5 times); S10 a head over a closed ring (3);
   S15 a head with an open sweeping tail (1); S20 a rounded head with a small loop on a flat base (2); S21 a small loop
   on a long straight base (1). A second reader (a separate agent given only a sheet of the twelve crops in shuffled
   order, with no reading) grouped them: closed ring C D and probably A (= g4.3, g18.5, g14.1); open tail B (g19.3);
   angular F G I J L (g6.1, g15.4, g2.1, g11.3, g10.1); loop-headed E K (g15.1, g4.2) with H (g3.2) leaning separate.
   The same classes.
6. **The key from the clear line** (`verify.py`): on the re-read the line takes groups 1-7 with no conflict (24 of 24).
   Its 15 signs fix 48 of the 57 signs of groups 8-20:
   وفي الفوا·ش مفنن كامل الاو·اف ي·ي دخول ج·نم ان ·وي الا·داف وي··ي ان·ا.
   The words fix the other six signs: S14 ح (الفواحش, حوي), S16 ص (الاوصاف), S17 ر (يري, الارداف), S18 ه (جهنم, انها),
   and S15, S19 in ويدعي.

## The reading

الشيخ من وسط نجد لا من الاكناف وفي الفواحش مفنن كامل الاوصاف يري دخول جهنم ان حوي الارداف ويدعي انها

"The shaykh is from the middle of Najd, not from its edges; in lewdness he is versatile and of perfect qualities; he
thinks entering Hell [worth it] if he gets hold of the hindquarters, and claims that they ..."

Rhymed prose on -اف (الاكناف, الاوصاف, الارداف), carrying on the joke of the verses (the old man follows the girl's
ردف with his eye; she takes him to be "from the اكناف of Najd") and of the answer in clear.

Key, 21 signs for 19 letters: S1 ا (once, the opening sign), S2 ل, S3 ش, S4 ي, S5 خ, S6 م, S7 ن, S8 و, S9 ط, S10 د,
S11 ا, S12 ك, S13 ف, S14 ح, S15 د, S16 ص, S17 ر, S18 ه, S19 ع, S20 ج, S21 س. One letter per sign. Several signs are
Arabic letter shapes with another value (the ط shape is و, the kaf is ح, the س comb is ك, the numerals 3, 9 and 8 are ن,
ش and ع), as in 12v.11. n-gram score of the reading -200.19 (the annealer's best on the old labels: -220.14).

## What is not settled

- The sentence has no end: ويدعي انها wants a predicate, and the rhyme in -اف has not come back. The block fills the
  page to its last line and the hook at the foot of 30v is taken in the chain record for a catchword of f. 31r
  (واحضر). Either the copy stops short or the rest was on a leaf that is gone. Not decided.
- ويدعي (group 19): S15 and S19 occur once each. The word is read from the sense, and from S15 as a loose form of S10
  (د). If S15 is a letter of its own, ويبغي or ويقضي are the other words the unused letters allow.
- Six signs occur once (S1, S9, S15, S16, S19, S21). S9, S21 are fixed by the clear line; S1 by الشيخ; S16 by الاوصاف.
- The transcription of the five ayn-like shapes was settled after the candidate text was known. The blind grouping in
  step 5 is the check on that.
- يري دخول جهنم: read as يرى "he deems"; the sense "he would go to Hell for it" is an interpretation.

## Why the earlier searches missed it

The group-length search of 27 Nov compared the whole block (20 groups) with windows of the volume's passages; the
clear line covers only the first seven groups. The 27 Nov key notes named الاكناف as a possible rhyme word and stopped
there.

## Outcome

Key recovered from adjacent plaintext (the clear line on the same page gives 15 signs; the rest follows). The reading
of groups 8-20 is not written anywhere in the manuscript. No published reading of LJS 51 prints it (prior-art search
of 27 Nov and 1 Dec, `prior_art_2.md`). Brice Dudout holds a pre-registered result for 30v.7 (hash in NOTES.md); it
has not been compared.
