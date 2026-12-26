# Protocol, written before any table was applied to this telegram

Date: 26 December 2026. JACAR C09084923400, Kawamura (Hiroshima) to Hiraga, 16 December 1877.

Already known when this was written: the table rule (table n = shift 8 - 2n of the reversed iroha); the clear header
タイイチゴウ (No. 1); the small kana written beside the 23 cipher signs (the gloss), which already make sense as Japanese.
The author of this protocol had copied both and guessed from the sense, and from tables being reciprocal, that the small
kana copied リ beside ツ may be ク. No table had been applied by program.

1. Hypothesis: the 23 signs are in table 1, as the header says, and the gloss is its decryption.
2. Test: scripts/gloss_test.py, one run on the frozen files. Score = positions (of 23) where the table output equals the
   gloss, voicing ignored. First choices only. Primary: GLOSS2, copied blind by another model that was told nothing of
   tables or meaning. Secondary: GLOSS1.
3. Controls: the other 21 tables; the 22 odd shifts; 5,000 random alphabets, each given its best of the 22 shifts.
4. Accepted if table 1 is the best of all on GLOSS2 and p <= 0.01.
5. Every position where table and gloss differ is listed and looked at again on the image; the first copy stays on file.
6. Words are graded sure only if table output and gloss both give them, or if they stand in clear.
