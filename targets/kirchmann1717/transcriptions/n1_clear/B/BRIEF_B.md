# Blind reading of the clear text of a French letter, 1717 (microfilm frames)

Frames (4482 x 3742 px; each shows two pages, left and right):
/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/manteuffel1716_r2/695-05/0059.jpg ... 0062.jpg
Pages to read: 0059R (right page of 0059: it begins "Copie de la lettre de 131"), 0060L, 0060R, 0061L, 0061R, 0062L, 0062R.
The letter mixes clear French with runs of cipher numbers (groups of digits separated by dots, some struck through).

Task: transcribe the CLEAR French only, following the rule in
/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/kirchmann_final_2026-12-20/n1clear/RULE_N1_CLEAR.md (point 2):
- one file per page in the folder .../n1clear/B/: 0059R.tsv, 0060L.tsv, ..., 0062R.tsv; header `page	line	text`;
- one line of the file per written line of the page, numbered from 1 (a heading or folio number may be line 0);
- spelling, abbreviations, accents and punctuation as written; do not modernise or correct;
- every run of cipher numbers, however long, is the single token `#` (do not transcribe the numbers);
- leave out small interlinear words written above the numbers (later glosses);
- a word struck out by the copyist: `[del: word]`; a word cut at the line end: as cut (`fai-` then `re`);
- illegible word `[?]`, guessed word `[?word]`.
Crop and enlarge the frames yourself with Python/PIL in your own scratch folder (contrast enhancement is fine).
Read only the frames, this brief and the rule. Open no other file of the project (no transcription, decode, reading,
notes, anchors). Change nothing else, post nothing, use no network.
When done, write DONE.txt in .../n1clear/B/ with one line per page: page, number of lines, number of [?].
