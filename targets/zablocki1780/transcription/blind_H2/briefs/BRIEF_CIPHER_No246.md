# Brief: transcribe one cipher despatch (digits only, no decoding), v1.0 4Dec2026

You are given scans of ONE late-18th-century diplomatic despatch written almost wholly in number groups. Your job is to copy every group exactly as written. You are not asked to decode it, and you must not try: no key, no guessing of meanings, no search of the web or of any other source. Work only with the images in this folder and write only your own output files.

## The document

- Archive: AGAD Warsaw, Zbiór Popielów 14 (ZbPop 14), a volume of cipher despatches sent from Berlin, 1790-1792.
- This despatch: No 246, dated on the header (by an index made from thumbnails, not checked) 25 Jan 1792.
- Images: z14_s309R.jpg, z14_s310.jpg, z14_s311.jpg, z14_s312.jpg, z14_s313L.jpg
- Image names: z14_s<scan>.jpg is a whole scan (usually an open double page: L = left page, R = right page). z14_s<scan>L.jpg or ...R.jpg is one page cut from a scan. Pages cut from a scan were cut at the gutter so that no page of another despatch is included.
- The despatch starts at its header ("No 246" at the top left of a page, "Berlin ce ..." at the top right). It ends where the next despatch's header starts or where the writing stops. If the text runs on past the last image you were given, stop there and say so in your notes. Do not transcribe anything that belongs to another despatch number.

## What to write

One file: `CIPHER_No246.txt` (UTF-8), in this exact format.

1. Header lines starting with `# `:
   - `# Zablocki, Berlin. AGAD ZbPop 14. Key-naive transcription from images only.`
   - `# Header as written:` the number and the place and date exactly as written (spelling, full stops, superscripts described in words).
   - `# Pages:` each page you transcribed, e.g. `z14_s320 right page (s320R, 21 lines + catchword)`.
   - `# Clear passages:` any words written in ordinary script (salutation, signature, clear words inside lines), or `none`.
   - `# End:` how the despatch ends (last line, what follows).
   - `# Conventions:` copy the conventions line given below.
   - `# Notes:` one line per remark (cancelled groups, interlinear additions, ink blots, odd marks), each with its line label.
2. Then one line per manuscript line: the line label, a space, then the groups separated by single spaces:
   `s320R01 2734 1021 256 3378 63c 1806`
   - Label = `s` + scan number (as in the image name, no leading zeros) + `L` or `R` (page) + two-digit line number counted from the top of the text on that page (the header line is not counted).
   - A line written between two lines (an interlinear addition): label it as the line above with `i` added, e.g. `s320R07i`, and say in Notes where it belongs.
   - The catchword at the foot of a page (the group repeated from the next page): its own line `s320RCW 2734`.

## Conventions (copy into your header)

`# Conventions: _a = letter written under the group (as seen); ^ = straight underline (prefix); ~ = wavy underline (prefix); ? = doubtful digit (after the group's digits); {clear} = words in ordinary script inside a cipher line, as one braced token; sNNxCW = catchword; a dash in the line is not a group.`

- A small letter written under a group: attach it with an underscore, `1525_a`. A mark under a group that is not a letter: `_+` or `_x` and describe it in Notes.
- A straight underline under a group: put `^` before it, `^2237`. A wavy underline: `~` before it, `~2237`. If one underline runs under several groups, mark each group and say so in Notes.
- A doubtful digit: write your best reading and put `?` straight after the group's digits, `1403?` (or `1525?_a` with a letter). Put the alternative in Notes, e.g. `s320R05 pos 7: 1403? or 1503`.
- Words in ordinary script inside a cipher line: one braced token, `{par le Courier}`. Salutation and signature in clear go in the header (`# Clear passages:`), not in the lines.
- A dash or stroke written in the line (a filler or line-end mark) is not a group: do not write it.
- A struck-through group: leave it out of the line and record it in Notes with its place.

## The hand (read this before you start)

- The digit 5 can look like a 3: a 5 has a 3-shaped body with a small detached flag or dot at its top right. An ink blob at the lower left of a 3 is not the flag. If you cannot tell 3 from 5, write your best reading with `?`.
- 4 is open at the top: do not read it as 11. Tell 1 from 7 by the top stroke.
- No 9 is used in this code: a 9-shaped final is a doubtful 5.
- 0 and 5, and a dropped or added 0, are confused by readers in this hand: check each 0 on a zoom.
- Read every line on crops enlarged 3 times or more. Count the lines on an overview of each page and check your count against it. Zoom on every doubtful digit (keep any montage under 2000 px). Delete your scratch crops at the end.

## Rules

- No decoding, no key, no web, no other source, no other folder. Do not look for or open anything outside this folder.
- Do not change a reading after the fact to make it "look right". When in doubt, mark `?`.
- Scratch files: name every crop or zoom you make crop_*.png, and delete only those. Never delete a file whose name starts with z (the given images).
- When done, freeze with ONE command: `(md5sum CIPHER_No246.txt; date -u) > FREEZE_CIPHER_No246.txt`
- Report in a few lines: lines, groups, doubtful groups (counted by script, not by eye), clear passages, anything that stopped you.

## Output files

`CIPHER_No246.txt`, `FREEZE_CIPHER_No246.txt`. Nothing else.
