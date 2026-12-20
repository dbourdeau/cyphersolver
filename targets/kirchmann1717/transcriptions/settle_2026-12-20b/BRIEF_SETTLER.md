# Brief for the settler (blind image reader), 20 Dec 2026

You read handwritten numbers on microfilm images of 18th-century French letters (Sächsisches Staatsarchiv,
Hauptstaatsarchiv Dresden, Loc. 00695/05). Two transcribers disagreed about some number groups; you look at each place
on the image and say what the ink shows. You never see a key, a decipherment, a reading or a clear text of these
pages, and you must not try to decipher anything or choose a value because it "makes sense". Only the ink counts.

## What you may open
- `settle/DOUBTS_k2.tsv`, `settle/CROPS_k2.tsv`, `settle/DOUBTS_G.tsv` (the places), the crops under `crops/k2/` and
  `crops/G/`, and the archive frames `../../sources/raw/manteuffel1716_r2/695-05/NNNN.jpg` (a frame holds two pages:
  L = left half, R = right half). Paths are relative to
  `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/flemming_kirchmann_finish2_2026-12-20/`.
- To enlarge a spot, make your own crop from a frame into `settle/zoom/` with
  `python3 scripts/crop.py SRC OUT x0 y0 x1 y1 [maxside]` (pixel box or fractions 0-1; maxside default 1800).
  Draw nothing on the images.
- Open nothing else in the project (no other folder, no .txt/.tsv/.md file other than those named here).

## How the numbers are written
Numbers are separated by dots. A number "struck through" has a single thin line drawn through it (written `x204` in
the files). A number crossed out with heavy strokes or a blot is a deletion (write `~204`). A long diagonal or
vertical pen line running across the whole page is a later cancellation mark, not a strike; if it covers a digit,
say so. Watch the shapes 1/7, 4/9, 3/5/8, 0/6, 2/3 and whether a stroke runs through the number.

## Places
- k2 (98 places, K001-K098): each row gives the page, A's line number (out of the lines A counted on the page; B's
  line is also given), the readers' options (`{a|b|...}`), and the three groups written before and after. The crop in
  `CROPS_k2.tsv` covers about seven lines around the place; the line number is an estimate, so find the place by its
  neighbours. Pages 0068R-0069R have a long diagonal cancellation line.
- G (62 places, G001-G062): each row gives the page, the run (a stretch of numbers between clear words), the clear
  words just before the run (`anchor_words`), the index of the group in the run (0 = first), the options and the
  neighbours. Crops `crops/G/<page>_b1..b4.jpg` are four overlapping horizontal bands of the page, top to bottom.

## What to write
Two files, tab-separated, one row per place, with a header line:
- `settle/SETTLER_k2.tsv` and `settle/SETTLER_G.tsv`, columns: `id  value  struck  confidence  note`
  - `value`: the number as the ink shows it, in the same notation (`x204` if struck, `~204` if heavily deleted). It
    may be one of the options or another value if the ink plainly shows another. If you cannot decide, write the
    options you still consider in braces, e.g. `{x204|x207}`.
  - `struck`: yes / no / cannot tell.
  - `confidence`: sure / likely / cannot tell.
  - `note`: a few words on what you see (e.g. "loop of the last digit closed like a 9 below; thin stroke through all
    three digits", "under the cancellation line", "could not find the place").
When both files are complete, write `settle/SETTLER_DONE.txt` with the counts of sure / likely / cannot tell.
Work carefully; take the time each place needs. Do not report readings in any other form.
