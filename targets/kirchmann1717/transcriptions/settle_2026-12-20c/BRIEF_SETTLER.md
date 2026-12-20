# Brief for a blind image settler, kirchmann1717, 20 Dec 2026

You read handwritten numbers on microfilm images of early-18th-century French letters (Sächsisches Staatsarchiv,
Hauptstaatsarchiv Dresden, 10026 Geheimes Kabinett, Loc. 00695/05). The numbers are cipher groups written between clear
French words. Two transcribers disagreed about some groups, or a group needs a fresh look. You look at each place on the
image and say what the ink shows. You never see a key, a decipherment, a reading, a clear text of the time or any
earlier settlement, and you must not try to decipher anything or pick a value because it "makes sense". Only the ink counts.

Folder (all paths below are relative to it):
`/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/kirchmann_fix_2026-12-20/settle/`

## What you may open
- your place list (`PLACES_S1.tsv` or `PLACES_S2.tsv`, as your task says), this brief, `crops/<page>_b1.jpg` ... `_b5.jpg`
  (five overlapping horizontal bands of each page, top to bottom, enlarged 1.2x, no marks), and the archive frames
  `../../../sources/raw/manteuffel1716_r2/695-05/NNNN.jpg` (one frame holds two pages: L = left half, R = right half).
- Tools (run with python3): `crop.py SRC OUT x0 y0 x1 y1 [maxside]` (pixel box of the frame or fractions 0-1; maxside
  default 1800) and `enhance.py SRC OUT x0 y0 x1 y1 [scale]` (a sheet of views of a small box: enlarged nearest and
  bicubic, contrast stretch, gamma 0.5 and 2, three thresholds). Write your crops into your own `zoom/` folder (S1/zoom or
  S2/zoom). Draw nothing on the images.
- Open nothing else in the project: no other folder, no .txt/.tsv/.md/.py file other than those named here.

## The place list
Each row: `id`, `mode` (choose or look), `page`, `frame`, `side`, `run` (a stretch of numbers between clear words; runs
are numbered down the page), `anchor_words` (the clear words written just before the run, on the page), `run_starts` (the
run's first groups as transcribed), `run_groups` (groups in the run), `group_index` (0 = first group of the run),
`before` and `after` (up to four groups on each side as transcribed; a group in braces `{a|b}` is itself undecided),
`options` (choose mode only). Find the run by its anchor words and first groups, then count to the place; check against
the neighbours. A run can go over several lines.

## How the numbers are written
Groups are separated by dots. A group "struck through" has a single thin line drawn through it (written `x204`). A group
crossed out with heavy strokes or blotted out by the clerk is a deletion (write `~204`). A long diagonal or vertical pen
line across much of the page is a later cancellation mark, not a strike; if it covers the place, say so. Watch the shapes
1/7, 4/9, 3/5/8, 0/6, 2/3 and whether a thin line runs through the number. Before calling a digit, compare it with
unambiguous examples of the same digit in this hand on the same page. A thin line counts as a strike only if it is
continuous across the number's body and distinct from the digits' own strokes and from film grain; it counts as absent
when the body is clean at every enhancement; if the band through the number is black, blotted or lost, say cannot tell.

## What to write
One tab-separated file with a header line, one row per place, in your folder (`S1/SETTLER_S1.tsv` or `S2/SETTLER_S2.tsv`):
`id  value  struck  confidence  ink  note`
- `value`: the number as the ink shows it, in the same notation (`x204` struck, `~204` deleted). In choose mode it may
  be one of the options, or another value if the ink plainly shows another. In look mode, write what is written. If you
  cannot decide, write the values you still consider in braces, e.g. `{x204|x207}`.
- `struck`: yes / no / cannot tell.
- `confidence`: sure / likely / cannot tell.
- `ink`: `clear` when you made a call; when you cannot tell: `absent` (the deciding part is black, blotted, under a line,
  at the gutter or edge, or lost on the film) or `ambiguous` (the ink is there but fits two shapes).
- `note`: a few words on what you see (shapes, where the strike runs, which exemplar you compared with).
When the file is complete, write `DONE.txt` in your folder with the counts of sure / likely / cannot tell.
Work carefully; take the time each place needs. Do not report readings in any other form, and do not open other files.
