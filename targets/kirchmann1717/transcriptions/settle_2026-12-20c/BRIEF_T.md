# Brief: blind third reader and second blind calls, kirchmann1717, 20 Dec 2026

Same task and limits as a blind settler: you say what the ink shows; you see no key, decode, reading or other reader's
call, and you do not decipher or choose by sense. Folder: `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/kirchmann_fix_2026-12-20/settle/`.
Open only: this brief; `T/PLACES_T.tsv`; the exemplar sheets it names (`../../review_kirchmann_places_2026-12-20/exemplars/ex*.png`
only, nothing else in that folder); the frames `../../../sources/raw/manteuffel1716_r2/695-05/NNNN.jpg`; `crops/` band crops;
the tools `crop.py` and `enhance.py` (described in `BRIEF_SETTLER.md`, which you may read). Put your crops in `T/zoom/`.

Criteria (stamped rule): a digit call needs the digit's defining features (closed or open loop, ascender or descender,
head, tail) to match one shape of this hand on the same page, and no other shape to fit the ink at any enhancement level.
A strike is present when a thin continuous line crosses the numeral body, visible at two or more threshold levels and
distinct from the digits' own strokes, joins and film grain; absent when the body is clean at every level; if the band
through the numeral is black, blotted or lost, it cannot be told.

Write `T/CALLS_T.tsv`, tab-separated with a header: `id  value  struck  confidence  ink  note` (value in the notation
`x204` struck, `204` unstruck, `{a|b}` if undecided; confidence sure / likely / cannot tell; ink clear / absent / ambiguous;
note: what you measured, with pixel positions where useful). For T09 write one row per group (T09a, T09b, ...) with the
page and neighbours in the note, value = what is written, and in the note: bar 0-3 yes/no/cannot tell, line beyond the
group yes/no. Then write `T/DONE.txt`.
