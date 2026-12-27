# Protocol, NA 3.01.18 inv. 368 (Rumpf to Fagel, 1676), fixed 25 Dec 2026 before any copy and before the key is applied

Seen before this text: the five letters at 900 px; enlarged crops of v.10 (upper half), v.17 and v.24 (one tile each). About 30 numbers
of v.10 were looked at and compared by eye with the key of targets/rumpf1675; no word was read. Issue #3244 (inv. 367) was read.

Images: only the 900 px copies (two pages) held locally. No larger image may be asked for.

1. Copies. Readers A and B copy the numbers of v.10, 13, 17, 3 and 33 and, separately, numbers + glosses of v.24 and v.20 from the same
   enlarged tiles, without seeing the key, each other, or any reading. They mark doubtful numbers. Same image: the two copies count as one
   witness for errors of the image.
2. Are the images good enough? Agreement A/B by aligned groups (edit distance over groups / longer length). >= 0.90: usable;
   0.75-0.90: usable for a test of the key, not for a reading; < 0.75: not sufficient.
3. Key. K0 = key.tsv of rumpf1675 as published; K1 = K0 without 77, plus gaps inside a block. Both frozen now. v.33 (numbers 60-131) is
   not in this system: tried instead with the three runs of #3244, one free offset (24 possibilities).
4. Test on the period glosses of v.24 (never used for K0/K1): share of letters of the gloss given by K1 on groups whose gloss word is
   legible. Pass: >= 0.85 and >= best control + 0.30. Controls: 200 keys with the letters shuffled among the codes.
5. Test on passages without gloss (v.10 first, then 13, 17), each once, in copy A and in copy B: mean 4-gram log score (Dutch, letters
   of Johan de Witt, Huygens, secret resolutions; j=i, v=u, ij=y) of the letters K1 gives, against 2,000 keys with letters shuffled among
   codes, and against the 19 rotations of the block order. Pass: above every control in both copies.
6. After the measure only: the glosses of v.20 and v.24 may extend the key (K2); anything read with K2 is labelled as such.
7. Words: sure / probable / open. A reading is said to be partial unless >= 95 % of words. Nothing is called read if step 2 gives < 0.75.
