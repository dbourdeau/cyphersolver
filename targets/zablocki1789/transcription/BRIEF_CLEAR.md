# Brief: transcribe one French manuscript page as written
A diplomatic transcription, line by line, of a late-18th-century French letter copy. No translation, correction, modernising or completion; no web, no
other folder; open only the images in your own folder. Do not write a line without having its image open.
Images: s<scan><L|R>_<1|2|3>.jpg = one page cut into 3 overlapping bands, top to bottom (write each line once). Bands may be blank.
Output: CLEAR.txt, UTF-8. `#` lines first: heading as written (number, place, date, received line). Then one line per manuscript line:
`z372_s310R01 text as written` (label = z372_ + page + two-digit line number; heading not counted).
- Spelling, accents, capitals, punctuation as written; long s as s. Divide words by sense. Superscript abbreviations on the line (VMté, Mr, Cte).
- Struck-out words left out and recorded in a `#` line; words added above the line put in their place, and recorded in a `#` line.
- Doubtful word `[word?]`; unreadable `[...]`. Never a probable word for an unread one. Catchwords and signature: in `#` lines only.
Enlarge what is unclear (python with PIL: /private/tmp/claude-501/s/129075132856/scratchpad/cehmvenv/bin/python3 -I -B; crops named crop_*.png). Delete nothing. Report: lines, doubtful words.
