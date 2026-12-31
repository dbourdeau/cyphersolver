# Control 2: choices fixed in writing before the one run (30 December 2026)
1. Letters: the five, whole, as in transcription_NNN.txt (corrections made). One run, all five in one call; the result is kept whatever it is.
2. Key: key.tsv, kinds base, letter, mark, coda and alone. Left out, and a break in the text: code words, plain numbers, clear text, the closing signs of no. 80. Left out too: the three syllables 4+, 5|, 30| that are not in the published key or differ from it, and the stem 60 = auis.
3. Shuffled among themselves: (a) the values of the 42 consonant bases, numbers, D and cursive letters together; (b) the five marks at the right; (c) the signs that stand alone for a vowel: 5, 7, 8, 18, 21, Δ, and with them 17 and { = y.
4. A number or letter standing alone for its own consonant (2, 14, 16, 19 ...) follows its base. 6 = en, 9 = p and e = d, alone, are left as they are. The marks above and below (n, s, r, l, m, doubled consonant) are left as they are. All this can only help the shuffled tables.
5. 200 tables for each letter, seed 20261230 at the start of each letter.
6. Score: mean over all 4-letter sequences of log10((count + 0.01) / (N + 0.01 * 26^4)); u = v, i = j = y; no sequence runs across a break. Counts from three Spanish texts of the period in targets/, none of them these letters nor read with this cipher: farnese1580/reading.md (holes left out), idiaquez1577/donjuan/plaintext_1410_110.txt, idiaquez1577/dudout/rule_test_1410_69/clear_1410_70.txt. They are the texts used for targets/doria1577.
7. A letter passes if its score is above the best of its 200.
