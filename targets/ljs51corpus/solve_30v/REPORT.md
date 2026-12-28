# 30v.7: the block "he wrote to him after that", deciphered; its end and its solution found on f. 4r (2 Dec 2026)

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
   Nearly the same classes: the single S21 (g3.2) only leaned apart from the two S20, and g4.3 was "probably" in S10.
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

## The end of the block and the compiler's solution: f. 4r

Read as above, the sentence had no end (ويدعي انها ...) and the rhyme had not come back. The chain record of another
cipher, 3v.12, carried as its "plaintext that does not fit" the text of 4r l.4-7, and that text is this reading.

- f. 4r l.1-2 (image 0084_0012) carry 13 signs in the alphabet of 30v.7, not that of f. 3v: S6 S7 | S20 S6 S2 S18 |
  S11 S2 S11 S2 S9 / S11 S13 | = من جمله الالطاف. The block is 94 signs in 23 groups.
- 4r l.2-3: فاحضرها الشيخ شهاب الدين الي فحللتها سريعا وهي ("Shaykh Shihāb al-Dīn brought it to me and I solved it
  quickly; it is"), then l.4-7: الشيخ من وسط نجد لا من الاكناف وفي الفواحش مفنن كامل الاوصاف يرى دخول جهنم ان حوى
  الارداف ويدعي انها من جملة الالطاف.
- `verify.py`: the reading of the 94 signs equals that text word for word, ويدعي and ان حوي الارداف included. The
  chain record had read لدن for لا من and انجى للارداف for ان حوى الارداف; the cipher and the page have the latter.

"... and claims that they are among the favours (of God)."

So f. 4 followed f. 30 when the text was written. The 81 signs of f. 30v were read here before the solution was
found; the solution is an independent check on the key and on the re-read of the ayn-like signs.

## 3v.12 is the first part of 49r.1

With 4r l.1-2 taken away, 3v.12 is the two rows of 3v l.12-13: 28 signs in 8 groups (the record's 29: its S3 S4 at
the start are one sign, a small tooth joined to a tall stem). Its alphabet is that of 49r.1 (double triangle, ٨, ٤,
6, the ط shape, the loop with a tail), a cipher of 42 signs that begins mid-verse at the top of f. 49r and takes the
last 12 words of the two verses written on 49r l.6-7. The first eight words of those verses,
هتفن ضحى على بان بسلع سواجع كم سلين (28 letters, lengths 4 3 3 3 4 5 2 4), are the eight groups of 3v l.12-13, and
with the 49r.1 values the signs agree: ن the ٨ (ends هتفن, بان, سلين), ي the loop with a tail (ends ضحى, على), ع the loop
on a base (على, بسلع, سواجع), ل the ٤ shape, س the ط shape, ج the 6, ك the double triangle, م the crossed ع, ف the hook
with a tall stem; the ب of بان, بسلع and (49r) برجع and the ي of سلين are one sign. Read
by eye on the master; the joint key is `keys_eye/3v.12+49r.1.json` (`write_join.py`): 70 signs, 20 groups, S3 the only
sign with two letters. A second reader (a separate model session, shown both pages with no letters) matched every 3v
sign to the 49r sign the key gives it and found no 49r counterpart for the same six shapes. The 3v introduction ("then he wrote, on the same theme, from his own verse") and the
49r remark ("it would not come apart except after much toil") are then one item: 70 signs, the two verses.
So f. 49 followed f. 3.

## 98v.10: tried, not read

(Deciphered later, on 27 Dec 2026: `../reading_98v.10.md`.)

- Transcription checked against the master at 1.2x: no change (51 signs, 17 shapes, 12 groups; groups 4 and 12
  equal, group 7 differing from them in its first sign).
- The stain at the head of 98v matches the one at the head of 99r, so the two pages have faced each other since the
  stain; that does not show that f. 99 followed f. 98 when the text was written.
- `jinas_search.py` over 3,932 Arabic strings of the chain records and the page pass (three 5-letter words sharing
  their last four letters; word lengths within 3 of 2 4 2 5 4 4 5 5 6 5 4 5): nothing.
- `wordbeam.py` (CHAIN=chain98): no reading; the best keys make S8 alif and groups 4 and 12 a word of the form
  ال‥ا, with 3 or 4 of the 12 groups left without a word. Too short to decide without a text.

## What is not settled

- 30v.7: nothing in the text. The sign S15 (once, in ويدعي) is probably a loose S10 (Dudout's plates, twice). On 4r l.1 the
  ن has an extra hook; Dudout's plate matched it with the 3 of f. 30v.
- The re-read of the five ayn-like shapes was made after the candidate text was known; the blind grouping in step 5
  and the compiler's solution are the checks on it.
- يري دخول جهنم: read as يرى "he deems"; "he would go to Hell for it" is an interpretation.
- The leaf order: 30v→4r and 3v→49r are joins of text. Dudout studied the quires on the images (`dudout/codicology/`); the
  volume has not been checked. By Penn's collation f. 3 opens its present quire; for the text to run on it would have closed the quire before "the third".
  The catchword of 30v is no support for 30v→4r (Dudout's plate matched it with the v-shape, not with S6).

## Why the earlier searches missed it

The compiler's solution was in the record all along, attached to 3v.12 because f. 4r now faces f. 3v. The
group-length search of 27 Nov compared the block with it, but against 20 groups where the text has 23, and in a
record that read لدن for لا من (one word for two). The 27 Nov key notes named الاكناف as a possible rhyme word and
stopped there.

## Outcome

30v.7: the key was recovered from adjacent plaintext (the clear line on the same page gives 15 signs; the rest
follows) and then confirmed by the compiler's solution on the displaced leaf. The profile and the page carry "key
recovered from adjacent plaintext".
No published reading of LJS 51 prints the text (prior-art search of 27 Nov and 1 Dec, `prior_art_2.md`).

## Prior work in this repository (Brice Dudout)

- `dudout/codicology/` (28 Nov 2026), join J23: the catchword of 30v is a sign of the cipher 30v.7 while 31r opens a
  new item, so the cipher ran on to a page that is now lost or displaced. F. 4r is that page. His J07 has 48v→49r as a
  break, with 49r opening mid-verse in another alphabet, and his quire signature on 49r is "the third".
- `dudout/f30v7b/` (29 Nov 2026): a pre-registered free decipherment of the 81 signs. Measured once: failure on the
  convergence criterion, no reading.
