# Reading by sense of mechanically decoded Spanish letters (Genoa, May 1585, an ambassador to Philip II)
Files in input/: `9-1 ... 9-5` one letter (10 May), `10-1 10-2` another (10 May), `14-2 14-3` part of a third (25 May). Each manuscript line gives two lines: `L01` = syllables given by the key,
`[x]` = a sign without value (code word, number, unknown); `L01s` = the signs as copied. `<...>` = written in clear: copy it, it is not counted.
Key in short: number = consonant (1 b, 2 d, 3 f, 4 h, 5 j, 6 g, 9 c, 10 l, 11 n, 12 p, 13 r, 14 t, 15 x, 16 z, 17 y, 18 v/u, 19 s, 20 qu, 22 m, 23 bl, 24 br, 26 cr, 27 dr, 29 fr, 31 gr, 32 pl, 33 pr, 34 tr, D ch);
right mark = vowel (| a, e e, + i, . o, @ u); above: ' n, ^ s, : l, * doubles; below: , r, ; m; bare 7 e, 8 a, Δ a, 21 o, 18 u, { y. A cursive letter = the letter before it (d c, e d, f e, m l, o n, q p, r qu, v t, y x).
`~` over a number = the number itself. 79 carta, 23= cosa, 60| avisa. All other code words are unknown.
Write `<your folder>/<file>.txt`, same labels L01..., one line per line: the Spanish text, words separated by spaces, EVERY word carrying its grade:
- no mark = certain: the syllables give the word directly (spelling variation of the period allowed);
- `{word}` = probable: you changed, added or dropped a sign or letter, or the word looks strange to you;
- `[word]` = restored from the sense where signs are missing or unreadable;
- `‹x›` = not read (give the sign as written, e.g. `‹62›`).
- prefix `§` on any word that stands for a code token without value: `§{Duque}` when several places support your guess, else `§‹47=›`. A code word is NEVER certain. Numerals with `~`: write the number, no mark, e.g. `300`.
A word split over two lines is written once, on the line where it starts. Do not smooth: when in doubt, mark it. Period spelling, no modernisation. Add no word that has no sign.
Then write `<your folder>/REPORT.md` (this file is wanted): code words with your proposed value, number of places, strength; per letter a 6-10 line summary of the content in English; the places you are least sure of.
Open only this file and input/; no web, no other folder, no sub-agents; delete, move, overwrite nothing (never rm, rmdir, mv); nothing in temporary folders.
