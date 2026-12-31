# Reading by sense of mechanically decoded Spanish (an ambassador at Genoa to Philip II)
input.txt. Pages 171a, 171b, 171c = a letter of 19 December 1582. Pages 172a, 172b, 172c = its duplicate: the SAME message enciphered again, with other line breaks and now and then other signs or wording. Pages 158a, 158b = cipher passages inside another letter (28 November 1582), with the clear words around them.
Each manuscript line gives two lines: `171a-L01` = syllables given by the key; `{x}` = code word whose value was published before (`{x?}` = only a hypothesis); `[t]` = sign without value; `#n` = number written in figures; `(t°)` = sign cancelled by the clerk (ignore it, unless leaving it out makes no sense); `171a-L01s` = the signs as copied (`?` = doubtful shape). `<...>` = written in clear: not counted.
Key in short: number = consonant (1 b, 2 d, 3 f, 4 h, 5 j, 6 g, 9 c, 10 l, 11 n, 12 p, 13 r, 14 t, 15 x, 16 z/c, 17 y, 18 v/u, 19 s, 20 qu, 22 m, 23 bl, 24 br, 25 cl, 26 cr, 27 dr, 28 fl?, 29 fr, 31 gr, 32 pl, 33 pr, 34 tr, 35 y, D ch); right mark = vowel (| a, e e, + i, . o, @ u); above: ' n, ^ s, : l, * doubles; below: , r, ; m; bare 7 e, 8 a, Δ a, 21 o, 18 u, { y. A cursive letter = the letter before it (d c, e d, f e, m l, n m, o n, q p, r qu, v t, y x). `26` and `2@` (du) look alike.
The two letters complete each other: a place unclear or in code in one may be spelt out in the other. Such a word is certain if the other letter spells it. Compare them sign by sign.

Write <your folder>/reading.txt: ONE common text of the letter of 19 December, one line per line of 171, labels 171a-L01 ... 171c-L01, a real tab, the Spanish text, words separated by spaces, EVERY word carrying its grade:
- no mark = certain: the syllables of 171 or of 172 give the word directly (period spelling allowed);
- `{word}` = probable: you changed, added or dropped a sign or letter, or the word looks strange to you;
- `[word]` = restored from the sense where signs are missing or unreadable;
- `‹x›` = not read (give the sign or syllables as written);
- a code token written only in code in both letters takes the prefix §: `§{word}` when input.txt gives a published value `{x}`; `§[word]` for your own guess, or for a hypothesis `{x?}`; `§‹54^›` if you have no guess. A code word is never certain. If you think a published value does not fit, write `§‹token›` and say so in the report.
- numbers in figures: `<2000>`, not counted.
A word split over two lines is written once, on the line where it starts. If 172 has another wording, follow 171 and give the variant in the report. Do not smooth; when in doubt, mark it. No modernisation. Add no word that has no sign.
Write <your folder>/reading158.txt in the same way for the cipher words of 158a-L01 ... 158b-L03, clear words between < >.
Then write <your folder>/REPORT.md: (1) every code word that one letter gives in code and the other in syllables, with places; (2) code words with your own proposed value, places and strength; (3) wording differences between 171 and 172; (4) every place where you changed a syllable; (5) the places you are least sure of; (6) an English translation of the letter (faithful, gaps shown), and of the passages of 158.
Open only this file and input.txt. No web, no images, no other folder, no sub-agents, no shell; delete, move, overwrite nothing.
