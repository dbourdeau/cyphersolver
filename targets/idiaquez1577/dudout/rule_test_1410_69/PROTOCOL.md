# idiaquez1577: sign rules on a second glossed letter, AGS Estado 1410,69-70. Protocol, 27 Dec 2026

Written before the cipher images of 1410,69, any copy of them or their clear text 1410,70 were opened for this work. Known beforehand: twelve
cipher lines of 1410,69 and their clear text were transcribed in October 2026 for a test of the consonant and vowel table (targets/perez1578);
those files were displayed in part while the letter was being chosen (the first twelve lines of the cipher and their clear, one line of which
has a small 2 sign, `23s2`). To keep that out of the result, both copies are new, and occurrences of R1 are reported but R1 needs no further test.

Rules: those of `dudout/images_3_6/README.md` (23 Dec 2026), unchanged, as coded in `scripts/decode.py --rules`.
- To be tested here: R2 (2 + vowel mark = f + vowel), R3 (dot before 7 = ch), R5 (two dots above 15 = ll), and R4c, the form of R4a not met in
  1410,65: a tilde on 30, 33, 35 or 36, where the r is already in the value and the tilde adds nothing.
- Already passed on 1410,65-66, reported again: R1, R4a on other numerals, R4b.

1. Two new transcriptions of all the cipher of 1410,69 (images 1-5) by two agents who see only the images and shape conventions: no key, no
   rules, no clear text, not each other. A third agent copies 1410,70 (images 9-13) without seeing the cipher. All hashed before any decode.
2. Program: `test2.py`, the alignment of the first test (`test.py`), run block by block where the letter passes between clear and cipher. The sign
   to be tested is a wildcard: its rule plays no part in the alignment. Same normalisation. Blocks are cut before any decode of the marked signs.
3. An occurrence counts if both copies give the same sign with the same marks (doubt marks included, as in the first test). It succeeds if the
   letters left to it are exactly those the rule gives.
4. Validity: distance of the frozen decode to the clear at most 0.35 per letter for both copies.
5. A rule passes with n >= 3, success >= 80 %, and more than each of 200 draws of n unmarked signs (seed 1577). n < 3: not testable. Otherwise: fails.
6. If a rule has n < 3, one extension only: the glossed pair 1410,72-73, same method, counts added. No other extension.
7. One run. Published whatever it gives.

Count fixed now. A word of 1410,115 is counted as read if the frozen key gives it, or the frozen key with the rules that have passed on another
letter (1410,65 or 1410,69), applied mechanically by the script to every sign that has the mark, on images 1-6. A rule that is not testable or
fails leaves its words as holes. Words classed probable or hole on 23 Dec stay so. On images 1-2 the signs are those of the published
transcription; the two places where the shape plate of 25 Nov 2026 read a check over 33 (franceses, frances) stay holes; *ordinario* and
*Fiesco* are counted only in a second figure. If a rule turns a word that was read into a non-word, that word becomes a hole.
Bar: 0.95 of 703 words, that is 668. Below it the share is still published.
