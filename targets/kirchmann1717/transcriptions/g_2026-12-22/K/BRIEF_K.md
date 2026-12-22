# Transcribing the clear words of letters of 1716-17 from microfilm frames (reader K)

Frames: "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/manteuffel1716_r2/695-05/NNNN.jpg", about 4470 x 3750 px. Each shows
two pages: L = left page (left of about x 2200), R = right page. Make your own enlarged crops with PIL (python3 -I), in K/work/. The letters are French,
with long stretches of numbers (cipher).

Pages, in this order: 0046R 0047L 0050R 0051L 0051R 0052R 0063R 0064L 0080R. On 0080R the page has two columns: give ONLY the right-hand column
(the one with numbers), as file 0080Rb.tsv.

One file per page in ".../output/kirchmann_new_2026-12-21/K/" (e.g. 0046R.tsv), header `page<TAB>line<TAB>text`, one row per written line, line
counted from 1 (the archive's folio number at the top right is not a line).
- Words exactly as spelt, with the writer's accents, abbreviations and punctuation; a word cut at the line end as cut (e.g. `consi-`).
- Every stretch of cipher numbers, however long, even over several lines, is the single token `#` on each line where it stands (a line made only of
  numbers is the line `#`). Dates and day numbers written in figures inside the words (e.g. "du 22. du cour.") are clear text: copy them.
- Small serial figures 1 to 10 at the start of a paragraph, with or without a bracket, are `<1>`, `<2>` ...
- A word struck out by the writer: `[del: word]`; an illegible word `[?]`; a guessed word `[?word]`.
- Small words written between the lines by another hand over the numbers: do NOT put them in the page file; list them in GLOSSES_K.tsv
  (`page<TAB>line<TAB>gloss`, line = the line of numbers they stand over), after the page files are done.
- Completeness first: check every line again.

You are a blind reader: open only the frames named here and this brief, no other file of the project; no network; change nothing outside K/;
start no other agents. When done write K/DONE.txt (page, rows) and finish with a short message: done, and anything that stopped you. Do not quote your readings in it.
