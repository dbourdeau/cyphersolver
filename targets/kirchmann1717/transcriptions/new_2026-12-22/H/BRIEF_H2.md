# Transcribing letters of 1716-17 from microfilm frames (reader H, second job)

Frames: "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/manteuffel1716_r2/695-05/NNNN.jpg", about 4470 x 3750 px. Each
shows two pages: L = left page (left of about x 2200), R = right page. Make your own enlarged crops (PIL). The letters mix French words and numbers.

Job 1, whole pages, every written line, words AND numbers, in this order:
0026R 0027L 0027R 0028L 0029R 0030L 0030R 0031L 0032R 0033L 0033R 0034L 0035R 0036L,
0070R 0071L 0071R 0072R 0073L 0073R 0074L 0075R 0076L 0076R 0077R 0078L 0078R 0079L.
Job 2, ONLY the numbers (each stretch of words = a single token `=`):
0046R 0047L 0050R 0051L 0051R 0052R 0063R 0064L 0080R (the column with numbers only).

One file per page in ".../output/kirchmann_new_2026-12-21/H/" (e.g. 0029R.tsv), header `page	line	text`, one row per written line (line counted from 1).
- Words: as spelt, accents only if plain, `[?]` for an unreadable word. Numbers: separated by single spaces, dots left out.
- **Numbers and strokes.** Two kinds of line cross these numbers. (a) A later hand ruled long lines through whole rows: they are no part of the number.
  (b) The writer struck single numbers with a short stroke of their own, as broad as that number. Enlarge every number from 200 upwards, and every other
  number that seems to have a second stroke, and look for a short stroke BESIDES the long line: thicker, doubled, tilted, or ending with the number.
  Write `x204` if you see its own stroke, `204` if you see it has none, `{204|x204}` if the long line hides it. A number struck where no long line runs is `x`.
  Do not let one kind of number be always struck by habit: look each time. A line UNDER a number is not a stroke; it may be a mark of its own.
- `~` before a number scribbled out with heavy strokes.
- A number small above or below the line or in the margin goes where it belongs, inside `^( )^`. Small serial figures 1 to 10 set above the start of a passage, with or
  without a slanting line, are `<1>`, `<2>` ... and are not cipher numbers.
- **Small French words written above numbers by another hand: write only `[gl]` before the number they start over. Do not read them, do not use them.**
- `{a|b}` when you cannot decide between two readings; `?` for an illegible digit.
- Do not guess what the numbers mean and do not make them fit a pattern: copy what is there, faults included. The clerk's 6 is like a b,
  his 2 like r or z, his 8 like a slanted S, 1 and 7 differ by the top bar, 4 is open. Learn his figures from clear examples first.
- Completeness first: check every line again for numbers left out.

Keep scripts and crops in H/work/. You are the blind reader: open only the frames named here and this brief, no other file of the project; no network; change nothing
outside H/; start no other agents. When done write H/DONE.txt (page, rows, numbers) and finish with a short message: done, and anything that stopped you.
Do not quote your readings in it.
