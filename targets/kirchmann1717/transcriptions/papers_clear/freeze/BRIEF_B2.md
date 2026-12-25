# Blind reading of clear French text on microfilm frames of 1717 (reader B2)

Frames: "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/manteuffel1716_r2/695-05/NNNN.jpg", 4482 x 3742 px. Each shows two pages: L = left page (about
x 250-2230), R = right page (about x 2180-4250); the writing lies between about y 650 and y 3300.
Pages to read: 0044R 0045L 0053L 0054R 0055L 0055R 0056R 0058L 0066L 0066R 0067L 0067R 0068R 0069L 0069R 0081L 0081R 0107R 0108L 0110L 0110R

Task: transcribe the CLEAR French, one file per page in "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/kirchmann_papers_2026-12-21/B2/" (e.g. 0084L.tsv), header
`page	line	text`, one row per written line of the page, numbered from 1 (a heading, date or folio number above the text may be line 0).
- Spelling, abbreviations (V.E., S.M., Mr.), accents and punctuation as written. Do not modernise, correct or complete.
- Every run of cipher numbers, however long, is the single token `#`; a line that is all numbers is just `#`.
- Small words written between the lines over the numbers are glosses: put them in GLOSSES.tsv (`page	line	gloss`), not in the page file.
- A word struck out: `[del: word]`. A word cut at the line end: as cut (`fai-` then `re`), also where the numbers take up the rest of the word.
- Illegible word `[?]`; guessed word `[?word]`. Signature, address and later notes at the foot: as written, on their own lines.
0081L and 0081R are sheets in two columns: write the left column as 0081La.tsv / 0081Ra.tsv and the right column as 0081Lb.tsv / 0081Rb.tsv. 0054R 0055L 0055R 0066L 0066R 0067L 0067R are entirely clear French (drafts with corrections: words struck out go in `[del: ...]`, words added between the lines go in their place in the line, written `^word^`).

How: crop and enlarge with Python/PIL (e.g. a third or a quarter of a page at a time, 1500-1600 px wide), read every line, and look again
larger at any word you are unsure of. Keep your scripts and crops in "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/kirchmann_papers_2026-12-21/B2/work/".
You are the blind reader: open only the frames named above and this brief. Open no other file of the project (no transcription, key,
decode, reading, notes, other reader's folder), and use no network. Change nothing outside your folder. Do not start other agents.
When done, write DONE.txt with one line per page (page, number of lines, number of [?] and [?word]) and finish with a two-line message
saying it is done. Do not quote your readings in the message.
A second task (settling places on other pages) may follow by message.
