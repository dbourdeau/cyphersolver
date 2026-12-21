# Transcribing cipher numbers from microfilm frames of 1716-17 (reader H)

Frames: "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/manteuffel1716_r2/695-05/NNNN.jpg", about 4490 x 3740 px. Each
shows two pages: L = left page (about x 250-2230), R = right page (about x 2180-4250); writing between about y 600 and y 3300.

The letters mix French words and cipher numbers. Transcribe EVERY cipher number of these pages, in this order:
0059R 0060L 0060R 0061L 0061R 0062L 0062R, 0109R 0110L 0110R, 0053L 0056R 0058L 0068R 0069L 0069R, 0044R 0045L 0107R 0108L,
0081L 0081R (only the RIGHT-hand column of each, the one with numbers), 0083R 0084L 0084R 0085L 0085R 0086L 0086R 0087L,
0088R 0089L 0089R 0091R 0092L 0092R 0094L 0094R 0095L 0095R 0096L 0096R.

One file per page in "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/kirchmann_fix4_2026-12-21/H/" (e.g. 0059R.tsv),
header `page	line	text`, one row per written line that holds numbers (line = its place on the page, counting all written lines from 1).
- Numbers separated by single spaces, dots left out. Every stretch of French words between numbers, however long, is the single token `=`.
- Many numbers are struck through, each by its own thin stroke: write `x` before them (`x204`). Look at each number for its own
  stroke. A long line drawn through a whole passage, and a line UNDER a number, are not strokes.
- `~` before a number scribbled out with heavy strokes.
- Completeness matters most. Look between the lines and in the margins: a number written small above or below the line, or in the margin,
  goes where the caret or its position puts it, inside `^( )^`, e.g. `36 100 ^(12 13)^ 30`. A single digit added above counts too.
- French words written small above numbers are not transcribed.
- `{a|b}` when you cannot decide between two readings; `?` for an illegible digit or number.
- Do not guess what the numbers mean and do not make them fit any pattern: copy what is on the paper, faults included.
  This clerk's 6 can look like a b, his 8 like a slanted S, his 2 like r; learn his figures from clear examples first.

How: crop and enlarge with Python/PIL (half a page, 1500-1600 px wide, is a good start), read line by line, and check every line once more against the
crop for left-out numbers. Keep scripts and crops in ".../output/kirchmann_fix4_2026-12-21/H/work/".
You are the blind reader: open only the frames named here and this brief. Open no other file of the project, use no network, change nothing
outside your folder, start no other agents. When done write DONE.txt (page, rows, numbers, insertions found) and finish with a short message:
done, and anything that stopped you. Do not quote your readings in it.
