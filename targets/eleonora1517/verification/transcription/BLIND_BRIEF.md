# Blind transcription brief: cipher runs on one letter page (Italian, 1517)

You are one of two independent readers. Do not look for, open or read any other file in `output/screen_princes_2026-12-25/` or anywhere in the project except the images named here and your own output file. Do not try to decipher anything. Your only job is to copy the signs exactly as written.

## Images
Folder: `sources/raw/screen_princes_2026-12-25/vatlib/crops_8213_112v/` (project root `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/`).
- `page_112v_fullsize.jpg`: the whole page (2376 x 3288). `overview.jpg`: the written area.
- `lineNN_a.png` and `lineNN_b.png`: left and right halves of written line NN, enlarged 1.6x (the halves overlap by about 100 px of the original, so a few signs appear in both; count them once).
Crop any region of the full-size page yourself (Python with PIL is available at `output/page_screener_2026-12-24/venv/bin/python`) and enlarge it whenever a sign is doubtful. Keep crops in your scratch area, not in the project.

## What is on the page
An Italian letter in an ordinary cursive hand. Some stretches are not ordinary Italian: they are written in a set of special signs (some look like Greek letters, some like digits, some like Latin letters). Transcribe ONLY those cipher stretches. Where a line is partly clear Italian, write the clear words in square brackets as you read them, so the position of each cipher run is fixed, e.g. `[ne scrive che] <signs> ...`.

## How to write the signs
Use one ASCII label per sign, separated by single spaces; mark a word space with ` / `. Suggested labels (add your own for anything else and describe it):
- `d` small loop with a tall ascender curving back (like Greek delta)
- `o` small round o (note separately if a horizontal stroke runs through or into it: that stroke may be only a join to the next sign; write `o` either way, and say in your notes how often you saw the stroke)
- `4` a sign like the digit 4 with a crossbar, descender below the line
- `e` like Greek epsilon (reversed 3)
- `z` like the digit 3 / Greek zeta, with a tail below the line
- `G` like Greek capital gamma (a T-shape with a long descender)
- `f` like Greek phi (circle crossed by a vertical)
- `q` like Latin q (bowl with straight descender)
- `l` like Greek lambda or an inverted v
- `S` a single long stroke reaching above and below the line (like a long s with no head)
- `T` a long stroke crossed by a short horizontal bar
- `x` like Latin x or Greek chi
- `h` like Greek eta (n-shape with one leg running below the line)
- `c` like a backward c with a tail (or a 9)
- `v` like Latin v or Greek nu
- **Minims:** write every short vertical stroke separately as `i`. Do not merge strokes into u, n or m. After a group of joined minims, put the join type in brackets: `i i(u)` = two minims joined at the bottom like u; `i i(n)` = joined at the top like n; `i i i(u)` etc. If a minim group ends in a rising flick like a v or w, write the flick as `v`.

Mark every doubtful sign with `?` after it and give the alternatives in a note, e.g. `d?` (note: d or o).

## Output
Write `output/screen_princes_2026-12-25/vat8213/blind_<A or B>.md` (the letter you are told) containing:
1. The sign inventory you used: each label, a one-line description of its shape, and how many times you counted it.
2. The transcription, one written line per row: `L01: ...`, `L02: ...`, through the last line that holds cipher signs. Include the bracketed clear words.
3. Notes: every doubtful sign with line, position and alternatives; how you decided word spaces; anything else odd (corrections, blots, signs above the line).
4. Totals: number of cipher signs and cipher words per line and overall.

Report back in under 150 words: totals, the number of doubtful signs, and the three hardest places.
