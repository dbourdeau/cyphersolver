# Blind reading of clear French text on microfilm frames of 1717 (reader B1)

Frames: "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/manteuffel1716_r2/695-05/NNNN.jpg", 4482 x 3742 px. Each shows two pages: L = left page (about
x 250-2230), R = right page (about x 2180-4250); the writing lies between about y 650 and y 3300.
Pages to read: 0083R 0084L 0084R 0085L 0085R 0086L 0086R 0087L 0088R 0089L 0089R 0090L 0091R 0092L 0092R 0094L 0094R 0095L 0095R 0096L 0096R 0097L (a letter in French, partly in cipher numbers), then 0099R 0100L 0100R 0101L 0102R 0103L (clear French, another hand)

Task: transcribe the CLEAR French, one file per page in "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/kirchmann_papers_2026-12-21/B1/" (e.g. 0084L.tsv), header
`page	line	text`, one row per written line of the page, numbered from 1 (a heading, date or folio number above the text may be line 0).
- Spelling, abbreviations (V.E., S.M., Mr.), accents and punctuation as written. Do not modernise, correct or complete.
- Every run of cipher numbers, however long, is the single token `#`; a line that is all numbers is just `#`.
- Small words written between the lines over the numbers are glosses: put them in GLOSSES.tsv (`page	line	gloss`), not in the page file.
- A word struck out: `[del: word]`. A word cut at the line end: as cut (`fai-` then `re`), also where the numbers take up the rest of the word.
- Illegible word `[?]`; guessed word `[?word]`. Signature, address and later notes at the foot: as written, on their own lines.
Second task: the cipher numbers of 0095L, 0096L and 0096R only (every run on those three pages), in files CIPHER_0095L.tsv, CIPHER_0096L.tsv, CIPHER_0096R.tsv, columns `page	run_no	line	groups`, one row per written line of a run, run_no counting the runs of the page from 1. A run is an unbroken stretch of numbers between clear words. Groups separated by single spaces, dots dropped. Many numbers are struck through, each with its own thin stroke through it: write `x` before such a number (`x204`). This matters: look at every number for its own stroke. A long vertical or diagonal line drawn through the whole passage is not a stroke. `{a|b}` = you cannot decide between two readings, `?` an illegible digit or group, `~` before a number scribbled out with heavy strokes. Do not guess at what the numbers mean.

How: crop and enlarge with Python/PIL (e.g. a third or a quarter of a page at a time, 1500-1600 px wide), read every line, and look again
larger at any word you are unsure of. Keep your scripts and crops in "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/kirchmann_papers_2026-12-21/B1/work/".
You are the blind reader: open only the frames named above and this brief. Open no other file of the project (no transcription, key,
decode, reading, notes, other reader's folder), and use no network. Change nothing outside your folder. Do not start other agents.
When done, write DONE.txt with one line per page (page, number of lines, number of [?] and [?word]) and finish with a two-line message
saying it is done. Do not quote your readings in the message.
A second task (settling places on other pages) may follow by message.
