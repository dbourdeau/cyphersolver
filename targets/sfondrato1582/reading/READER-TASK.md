# Reading by sense of mechanically decoded Spanish cipher letters (1582)
Files: `218_02 219_01 219_02 219_03 219_04 219_05` (one letter of 13 Aug 1582 split over pages, plus 218_02 = end of another letter of the same day),
`220_02 220_03 220_04 220_05` (one letter, 27 Nov 1582) and `221_01 221_02 221_03` (one letter, 4 Dec 1582). Each line: syllables given by the key;
`[x]` = a sign the key does not give (code word, unknown sign, number); `<...>` = text written in clear (copy it, it is not counted). `CODES.md` lists the
code words the key does give: you may use them (e.g. `145†` = V.Md.).
Write `out/<page>.txt`, same line labels, one line per line: the Spanish text, words separated by spaces, with these marks on EVERY word:
- no mark = certain: the syllables give the word directly (spelling variation of the period allowed, e.g. u/v, ss, z/c).
- `{word}` = probable: you had to change, add or drop one sign or letter, or the word looks strange to you, or it rests on a value you see only once.
- `[word]` = restored: supplied from sense where signs are missing or unreadable.
- `‹x›` = not read (give the sign as written, e.g. `‹62†›`).
- prefix `§` on any word that stands for a CODE token (bracketed name, person, place or code word): `§V.Md.` (code given by CODES.md), `§{marques}` (guessed), `§‹70†›` (not read). A code that stands for several words counts as one word.
Words split across two lines: write the word once, on the line where it starts. Do not smooth: when in doubt, mark it. Keep the period Spanish, no modernisation.
After the files: a short report with, per letter, your understanding of the content (5-10 lines) and the places you are least sure of. Do not open other folders, no web, no sub-agents, delete nothing.
