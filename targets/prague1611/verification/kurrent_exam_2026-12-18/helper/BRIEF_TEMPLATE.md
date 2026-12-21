# Reading brief (one fold of a handwriting test)

You read handwriting on images. Work only from the files in the folder FOLDER. Do not open, list or search any other
file or folder on this machine, and do not use the web. Do not try to decipher anything.

## The material
Lines of German written in 1611 by one clerk in German Kurrent script (dark ink on paper). Latin words in the same
lines are in a rounder italic hand.
- `examples/`: lines of this clerk's hand (X01.png ...), each with its text in `examples/EXAMPLES_TEXT.tsv`. The text
  is as written by the clerk: period spelling (vnnd, dess, alless, dz = das), letters in parentheses expand an
  abbreviation stroke on the page, words struck out on the page have been painted over with paper colour. Study these
  first and use them as your alphabet of this clerk's letter forms: e (two short strokes, easily taken for n), n, u
  (often with a bow above), s (long s, round s), h, z, k, b, d, v/w, r, the "ver-"/"er" loops, the abbreviation strokes,
  capitals.
- `read/`: lines of the same hand (R01.png ...) to read. Strokes of the lines above and below reach into each crop;
  read only the main line across the middle. Painted-over patches are struck words: skip them.

## What to write
Create `report/READING.tsv` (tab-separated, UTF-8), one row per file in `read/`, columns:
`file  text  doubtful_words  note`
- `text`: the whole line as written, in the clerk's spelling, word by word; `?` for a word you cannot read at all.
- `doubtful_words`: the words of your text you are not sure of, each with the alternatives the strokes allow
  (e.g. `bey (kein?)`).
- `note`: anything else (which example lines you compared).
Read each word from its letter forms. Say plainly when you cannot read something; a `?` is a good answer. Nobody
wants a guess dressed as a reading.
When done, reply with one line: how many lines you read and how many words you marked `?`.
