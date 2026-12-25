# Brief: transcribe French manuscript pages as written
A diplomatic transcription, line by line, of late-18th-century French letter copies. No translation, correction, modernising or completion; no web;
open only the images in your own folder, and this brief. Someone else copies the same pages: do not look for that copy. Do not write a line without having its image open.
Images: s<scan><L|R>_<1|2|3>.jpg = one page (L left, R right or single page) cut into 3 overlapping bands, top to bottom (write each line once). Bands may be blank.
Output: one UTF-8 file. Before each new letter a `#` line with its heading as written (number, place, date, received line). Then one line per manuscript line:
`z423_s211R01 text as written` (label = z423_ + page + two-digit line number; heading not counted).
- Spelling, accents, capitals, punctuation as written; long s as s. Divide words by sense. Superscript abbreviations on the line (VMté, Mr, Cte).
- Struck-out words left out and recorded in a `#` line; words added above the line put in their place, and recorded in a `#` line.
- Doubtful word `[word?]`; unreadable `[...]`. Never a probable word for an unread one. Catchwords, folio numbers and signature: in `#` lines only.
- Groups of figures, if any: copy them in braces `{123 456}` and say so in a `#` line.
Enlarge what is unclear (python with PIL: <python> -I -B; crops named crop_*.png in your image folder). Delete nothing.
Report ONLY: number of lines per page, number of doubtful and unread words, the SHA-256 of your file, and any page that seems not to follow the one before. Quote no word of the text in the report.
## Added for this lot
- If a page holds the end of one letter and the start of another, put the `#` heading line between them. A blank page: `# BLANK z423_s16R`. Write the file page by page as you go.
