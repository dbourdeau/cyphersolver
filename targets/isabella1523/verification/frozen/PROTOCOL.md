# Protocol, written before the measure (26 December 2026)

ASMn, Archivio Gonzaga, b. 2127, c. 574 (cipher) and c. 573 (the same postscript in clear, of the time).

1. Learning part: lines 1-8 of c. 574 against c. 573 up to "per li". Held out: lines 9-15 of c. 574 against
   c. 573 from "giorni" to the end.
2. Key: `key_lines1-8.tsv`, exactly as `measure.py learn` wrote it, from an empty table. It is not corrected by
   hand for the test, although several signs seen once are visibly wrong in it.
3. Blotted signs, in {..}, are left out of learning and of the score.
4. Score: letters produced by cipher signs that fall on the same letter of c. 573 in an edit-distance alignment,
   over all letters produced by cipher signs. A sign not in the key counts as one wrong letter.
   Clear words of c. 574 take part in the alignment but not in the count.
5. Controls: the same score for 200 keys with the values shuffled among the signs (seed 20261226).
6. Bar: at least 0.85, and at least the best control + 0.30.
7. One primary measure. Then, descriptive only, the same frozen key on the second copies (`second_cipher.txt`,
   `second_clear.txt`), made by two other agents, each of whom saw one of the two sheets only.

## What this test is not

The author of the first copy had both sheets in view and had already matched them by eye, held-out lines
included, before writing this protocol. The held-out lines are therefore kept from the program that learns the
key, not from the person or model that copied the signs. The second cipher copy, made from shapes without the
clear text, is the check on that point. Hashes are local; they were not posted before the measure.

The two copies of each sheet had been compared before this protocol was written. The first copy was hashed
before the comparison and has not been changed after it.
