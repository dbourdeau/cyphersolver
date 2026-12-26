# Reader brief: transcribe handwritten tiles (blind)

You are one of two independent readers. You read handwriting from enlarged image tiles and write down exactly what
you see, sign by sign. You are not told what any tile is meant to say, and you must not try to find out.

## Rules
- Open only the tiles in the folder you are given (`tiles/`), and the sheet `SHEET.md` there that lists them with a
  short description of the script for each set. Open no other file on this machine, no web page, and do not search for
  the documents. Do not read any file whose name you are not given.
- Each tile holds a short group of letters or figures. Many groups are code groups or cipher, NOT words: do not
  correct towards a word. Write what the pen wrote.
- For each tile give: the signs left to right; for every sign you are not sure of, mark it with `?` and give the
  alternatives you considered (e.g. `h g(?:q) g`). Give a confidence for the tile: sure / doubtful.
- Look at the shapes of the same sign elsewhere in the same set of tiles to compare (the hand is the same within a
  set unless the sheet says otherwise). Say briefly what feature decided each doubtful sign.
- Work alone. Do not ask for, or accept, any hint about what a tile should say.

## Output
Write `answers_<your reader id>.md` in the folder you are told, one line per tile:
`T07 | h g g | sure | note`
then a short paragraph on any tile that gave trouble. Then compute `shasum -a 256` of your answers file and report the
hash in your final message (which should be under 150 words: the hash and how many tiles you marked doubtful).
