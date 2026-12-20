# Blind reading brief (prague1611 letter 3, 18 Dec 2026)

You read handwriting on images. Work only from the files in this folder (`blind/`). Do not open, list or search any
other file or folder on this machine, and do not use the web. Do not try to decipher anything.

## The material
A letter of 1611 written in a letter-substitution cipher (italic letter shapes, brown ink), with a German
decipherment of the time written below it by a clerk in German Kurrent script (dark ink). Same archive leaf.

- `reference/`: 33 lines of the SAME clerk's German hand from two other letters of the same file, each with its secure
  text in `reference/REFERENCE_TEXT.tsv` (the text is in print since 1853). Study these first and use them as your
  alphabet of this clerk's letter forms: e (two short strokes, easily taken for n), n, u (often with a bow above),
  s (long s, round s), h, z, k, b, d, v/w, r, the "ver-"/"er" loops, the abbreviation strokes, capitals.
- `places/P01` ... `P17`: places in the clerk's German. For each: `Pnn_line.jpg` (the whole line, the place boxed in
  red), `Pnn_word_x3.png` (the place enlarged three times, boxed) and `Pnn_word_x3_contrast.png` (the same, grey with
  raised contrast). The box is placed by machine and may cut a letter at its edge; read the word the box is on. P09 and
  P10 boxes hold more than one word: read every word in the box, in order.
- `places/Q01` ... `Q17`: places in the cipher block. Same three files each.

## What to write
Create `report/READING.tsv` (tab-separated, UTF-8) with one row per place, P01-P17 then Q01-Q17.

For P places, columns:
`place  line_as_read  letters_seen  word  alternatives  confidence  basis  note`
- `line_as_read`: the whole line as you can read it, `?` for what you cannot.
- `letters_seen`: the boxed word letter by letter as the strokes show them, before you decide what word it is
  (e.g. `b-e-y` or `k-e-i-n`; `?` for a letter you cannot see).
- `word`: the German word you read there (period spelling as written).
- `alternatives`: other words the strokes allow.
- `confidence`: high, medium or low.
- `basis`: `letters` if the letter forms decide it, `letters+context` if the letters allow it and the sentence settles
  it, `context` if the letters do not support it and you chose it from the sense alone.
- `note`: which reference letter forms you compared (cite reference file names).

For Q places, columns:
`place  signs  doubtful_signs  confidence  note`
- `signs`: the cipher word sign by sign, using lower-case Latin letters for the italic letter shapes; `ꝛ` for a small
  2-shaped sign sitting on the line (no descender); `5` for a 5-shaped sign; `ä`, `ö`, `q̈` for a letter with two dots
  over it; digits as digits. Count the minims (short vertical strokes) of every n, m, u, i, and say in the note how many
  you see; keep l (tall plain stroke), k (tall stroke with a loop or arm), t (short stroke with crossbar), f (tall with
  crossbar, descending) apart; keep o (closed round) and a (round with a stroke at its right) apart; c and e apart;
  g, q and y (descender shapes) apart.
- `doubtful_signs`: each doubtful sign with its position and the alternatives (e.g. `2: l/k`). Empty if none.
- `confidence`: high, medium or low for the word as a whole.

Then write `report/NOTES.md`: a few lines on how you worked and any place you could not read at all.
Say plainly when you cannot read something; a `?` is a good answer. Nobody wants a guess dressed as a reading.
