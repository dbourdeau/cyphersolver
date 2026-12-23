# Blind transcription B (helper), 20 Dec 2026

You transcribe number groups from image crops of 18th-century French letters (HStA Dresden, Loc. 00695/05). You never
see a key, a decode or another reading, and you do not try to decipher anything. Read ONLY the image files in
`crops/` named below and write ONLY in `B/`. Do not open any other file of the project.

Pages, in order (each page is cut into overlapping horizontal bands `<page>_b1.jpg`, `_b2` ...; neighbouring bands
overlap by about 12%, so a line can appear in two bands: write it once):
0081L 0081R 0083R 0084L 0084R 0085L 0085R 0086L 0086R 0087L 0088R 0089L 0089R 0091R 0092L 0092R 0094L 0094R

Output: one file per page, `B/<page>.txt`, one line of the manuscript per line of the file, top to bottom:
- numbers separated by single spaces, in the order written (the dots between them are not written);
- a number struck through with a single line (written with a stroke through it): prefix `x`, e.g. `x204`;
- a number you cannot decide: `{a|b}` with the readings you consider (e.g. `{61|67}`, `{x204|x214}`); unreadable: `{?}`;
- clear French words on the same line: put them in angle brackets as one item, e.g. `<et qu'il n'est que juste de>`
  (an approximate reading is fine; mark doubtful words with ?);
- small words or numbers written ABOVE a line (interlinear glosses): do not mix them into the line; add them at the
  end of that line after ` || gloss: ` with what you read and which numbers they stand over if you can tell;
- the long vertical or diagonal pen line drawn across some pages is a later cancellation mark: ignore it, but if it
  hides a digit, use `{?}` or `{a|b}`.
At the end of each file add a line `# doubts: N` with the number of {..} items. Look at each band at full size; zoom
in your mind on struck numbers (the stroke can be easy to miss) and on 1/7, 4/9, 3/5/8, 0/6 shapes.
When all pages are done, write `B/DONE.txt` with the list of files and the total of number groups per page.
