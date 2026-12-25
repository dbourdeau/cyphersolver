# Brief: transcribe number-cipher pages (digits only, no decoding)
You copy every group of digits exactly as written, from page images. Do not decode and do not try: no key, no guess of
meaning, no web. Open only the images of the folder you are given, and this brief; no other file on this machine. Someone else copies the same pages: you
are not shown that copy and must not look for it. Do not write a line without having its image open.

Images: s<scan><L|R>_<1..4>.jpg = one page (L left, R right or single page) cut into 4 overlapping bands, top to bottom. The last line(s)
of a band come back at the top of the next: write each manuscript line once. A band may be blank.
## Output: one UTF-8 file
One line per manuscript line: `s410R07 2264 1484 2770 ...` (label = page + two-digit line number from the top of the text, starting at 01 on each page).
Before a page that has a despatch heading: `# HEADER s410R: <number, place, date as written>`.
- Small letter written UNDER a group: `1613_a`. Curved or wavy mark under a group: `~` before it. Straight underline: `^` before it.
- Doubtful digit: best reading then `?` after the digits, `1403?`, and a line `# NOTE s410R05 pos 7: 1403 or 1503`.
- Words in ordinary French script inside or between cipher lines: braced, one braced token per manuscript line.
- Group added above the line or by a sign: put it at its place in the line if the place is clear, and say so in a # NOTE. Struck-through or blotted group: leave out if struck, `[?]` if blotted, and # NOTE.
- Catchword (group alone at the foot of the page, repeated on the next): own line `s410RCW 2338`.
## The hand
- 6 is written like the letter b: `25b` is 256, `b44` is 644. 9 can look like g or have a long curved tail running under its neighbours: that tail is not an under-mark. A small a, b, c, d UNDER the group is a real letter.
- 3 and 5 look alike: a 5 has a small flag, tick or stroke at its top right (or a flat top bar); a 3 has none. Look at EVERY 3 and 5. If you cannot tell, use `?`.
- 4 is open at the top (`411` can look like `4 11`). 1 against 7: the 7 has a top stroke and usually a descender. Check 0 against 5/6.
- Count the strokes in `141`/`14`, `1112`/`112`, `2411`/`241`. Count the groups of each line on the image and in your copy: they must agree.
- When a group is not clear, cut and enlarge it with PIL (<python> -I -B), saving crop_*.png in your image folder. Delete nothing.
- Do not harmonise: if the same group seems written two ways, copy each as you see it.
When finished, check by script that every token has a legal form, then report only: lines and groups per page, number of doubtful groups. Do not quote the text.
## Added for this lot
- The groups of this hand run from about 70 to about 3800, mostly two to four digits. Write the file page by page as you go. No line written from memory: reopen the band when in doubt.
- Give each page's label its own numbering; a blank page gets one line `# BLANK s219L`.
