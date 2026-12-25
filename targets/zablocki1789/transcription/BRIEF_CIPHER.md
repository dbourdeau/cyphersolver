# Brief: transcribe number-cipher pages (digits only, no decoding)
You copy every group of digits exactly as written, from page images. You are not asked to decode, and must not try: no key, no
guess of meaning, no web, no other folder. Work only in your own folder and open only its images. Never open any other file on this machine.
Do not write a line without having its image open. Nobody else's reading is given to you; do not look for one.

Images: s<scan><L|R>_<1|2|3>.jpg = one page (L left, R right) cut into 3 overlapping bands, top to bottom. The last line(s) of
a band come back at the top of the next: write each manuscript line once. A band may be blank.
## Output: one file, CIPHER.txt, UTF-8
One line per manuscript line: `s410R07 2264 1484 2770 ...` (label = page + two-digit line number from the top of the text).
Before each despatch header page, a line `# HEADER s410R: <number, place, date as written>`.
- Small letter written UNDER a group: `1613_a`. Curved or wavy mark under a group: `~` before it. Straight underline: `^` before it.
- Doubtful digit: best reading then `?` after the digits, `1403?`, and a line `# NOTE s410R05 pos 7: 1403 or 1503`.
- Words in ordinary French script inside or between cipher lines: braced, `{et que même sa Majesté}`, one braced token per manuscript line.
- Group added above the line, or by a footnote sign (*, +): give the addition as its own line labelled with `i` (`s427L09i ...`) and
  say in a # NOTE where the sign stands. Struck-through group: leave out, say so in a # NOTE.
- Catchword (group repeated at the foot of the page): own line `s410RCW 2338`.
## The hand
- The digit 6 is written like the letter b: `25b` is 256, `b44` is 644, `22bb` is 2266. A small a, b, c ... UNDER the group is a real letter.
- 3 and 5 look alike: a 5 has the body of a 3 plus a small flag, tick or stroke at its top right (or a flat top bar); a 3 has none.
  Look at EVERY 3 and 5 for it. If you cannot tell, use `?`.
- 4 is open at the top (`411` can look like `4 11` joined: check). 1 against 7: the 7 has a top stroke and usually a descender. 0 against 5/6: check. 9 hardly occurs.
- `141` versus `14`, `2411` versus `241`: count the strokes.
- Count the groups on each line on the image and in your copy: they must agree.
- When a group is not clear, cut and enlarge it (python with PIL: /private/tmp/claude-501/s/129075132856/scratchpad/cehmvenv/bin/python3 -I -B; save crops as crop_*.png in your folder). Delete nothing.
- Do not harmonise: if the same group seems written two ways, copy each as you see it.
When finished, check by script that every token is digits with an optional letter mark, then report: lines and groups per page, number of doubtful groups. Hand back
only that short report; the file is the result.
