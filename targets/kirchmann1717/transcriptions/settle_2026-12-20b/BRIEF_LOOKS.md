# Brief 2 for the settler: blind reads of single groups (20 Dec 2026)

Same rules as `settle/BRIEF_SETTLER.md`: ink only, no deciphering, no sense, open only the files named here, the
frames, and your own zoom crops (`settle/zoom2/`). This time you get no options: say what is written.

## Places
1. `settle/LOOKS_k2.tsv` (28 places, L01-L28): Loc. 00695/05; page (L = left half of the frame, R = right half),
   A's line estimate out of the page's lines, the clear words before the run (truncated), and the three groups
   written before and after the place. Frame: column `frame`.
2. `settle/LOOKS_F.tsv` (29 places, F01-F29): Loc. 00695/03 and 00695/04 (frames under
   `../../sources/raw/manteuffel1716_r2/695-03/` and `695-04/`); frame file, page side, the clear words before the
   run, the number of the group in its run (approximate), and five groups with the place in the middle. If the place
   is not on the page named, look on the other half of the frame and on the frames just before and after, and say
   where you found it.

## What to write
`settle/LOOKS_k2_read.tsv` and `settle/LOOKS_F_read.tsv`, tab-separated with a header:
`id  value  struck  confidence  found_on  box  note`
- `value`: the number as written (`x214` if struck with one thin line, `~214` if heavily deleted); if you cannot
  decide between shapes, the readings you still consider in braces.
- `struck`: yes / no / cannot tell. `confidence`: sure / likely / cannot tell.
- `found_on`: frame and page where you found it (e.g. `0391L`), or `not found`.
- `box`: the pixel box in the frame (x0,y0,x1,y1) of a crop showing the group with a little of its line (about
  600 x 200 pixels), so a person can be shown the same spot.
- `note`: a few words on the shapes.
Then write `settle/LOOKS_DONE.txt` with counts.
