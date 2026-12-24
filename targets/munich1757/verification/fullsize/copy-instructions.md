# Copying instructions, full-size views (24 December 2026)
French private letters of January 1757, partly in cipher: groups are numbers from 1 to about 1290 separated by points. The recipient wrote the plaintext in smaller French script just ABOVE the line of numbers (a "gloss"). Clear French words stand on the same line as the numbers.
Images: strips cut from a scan 4703 px wide (two pages), not enlarged: <strips folder>/NNNh_k.jpg = view NNN, half h (L or R), strip k (1 top to 5 bottom). Strips overlap: write each line once. The edge of the facing page may show: ignore it.
Rules
- Open every strip of your list, and keep it open while you write. If a line is hard, cut a smaller, enlarged crop yourself (python with PIL, into your own new folder) and look again.
- Copy what is on the sheet; never complete, correct or modernise. No guess from sense: a digit you cannot settle is written ? (one ? per digit), a doubtful digit is followed by ~ on the group (e.g. 543~). An unread word is [...]. A doubtful gloss word is followed by [?].
- 3, 5 and 8 look alike in this hand, as do 1 and 7, 4 and 9, 0 and 6: look at each twice.
- Do not try to work out the cipher. If the gloss gives a word, do not change digits because the same word had another number elsewhere.
Output: plain UTF-8 text, one block per line of the manuscript, top to bottom:
[NNNh-LL]            (LL = 01, 02 ... line of the half page that holds numbers or clear text)
G: gloss written above that line, words as spelled, in order; use | where the gloss clearly stands over a different run of numbers separated by clear words; "-" if no gloss
C: the line itself: numbers separated by single spaces, clear words between { }
Date, signature, address, margin notes ({margin: ...}) included. Struck text: <struck: ...>.
If numbers have NO gloss above them, write G: NONE.
Do not open any other copy, any other file of this project, any repository, or the web. Delete nothing; no rm, no mv. Reply only with the file path and its SHA-256 and the counts of numbers and doubtful numbers.
