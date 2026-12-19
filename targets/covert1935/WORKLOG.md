# Catalogue 1287 · work log

Contributed by [obvioussss](https://github.com/obvioussss) using OpenAI Codex (GPT-6), including separate Codex readers for the image and the source checks. No human transcription or verification claimed.

- 2026-12-15 · Confirmed [claim 2469](https://github.com/dbourdeau/cyphersolver/issues/2469) and the existing fork. Cloned upstream, read CONTRIBUTING, README conventions and lang/README.
- 2026-12-15 · Checked the catalogue, its 3 November vetting and the US societies sweep. Ran known.py on John Raphael Covert, John Covert, JRC), Financial, Covert 1935 and Vesuvius Crucible. No separate target or solution found.
- 2026-12-15 · Searched editions, exhibition literature, articles, Cryptiana, Cryptoole and public DECODE data. Found discussion and reproductions, no published reading in the material checked. See [PRIOR.md](PRIOR.md) for exclusions.
- 2026-12-15 · Opened the PMA finding aid, the financial and puzzle series and the linked digital object. The shortened link led to a deleted Dropbox item. An older Penn link and web archive lookups yielded no usable page.
- 2026-12-15 · Compared the PMA folder list with Penn. The series note on a notebook led to a false pointer. Found the actual key record at JRC 1/23. No scan of that file was available to test.
- 2026-12-15 · Checked the chronology. The 1935 daybook predates issuance of Social Security numbers. Did not use an identifier or assume a common system across years.
- 2026-12-15 · Located the public inside-cover image n1 in Mazow (2003). Compared the clipped calendar with all nine inventoried daybook years. 1935 and 1946 fit.
- 2026-12-15 · Checked the partly legible names in the Bloomfield directories. The overlap favors 1946. The names supplied no numerical crib. See [DATING.md](DATING.md).
- 2026-12-15 · Inspected the margins, neighboring columns, labels and repetitions. No clear duplicate, deciphered sibling, interlinear text or applicable key values found.
- 2026-12-15 · Copied the short Tuesday calculation and the three aligned stacks. Tested the repeated strings as sums and next-day carries. A trial requiring distinct digits for the left angle and the open curve missed a balance by 990.
- 2026-12-15 · Transcribed the three lower registers line by line. Compared the two seven-place opening figures and the next day's first entry. Rechecked crossing strokes, final ovals and overwritten places on enlarged views.
- 2026-12-15 · Obtained a separate image transcription of the 51 lower rows before comparing keys. Standardized shape labels and retained its doubt markers in second_pass.tsv.
- 2026-12-15 · Counted 64 amounts, 400 positions, 14 firm shape types and four exactly repeated strings. The shared English normalizer in lang/lm.py discarded the digits of the Tuesday sum. Scored exact numerical equalities instead.
- 2026-12-15 · Allowed repeated digit values, leading zeros and unconstrained assignments. Exhaustive search over six equations gave the zero function and one nonzero key. The extra shapes for 0, 3 and 9 resolved apparent carry problems.
- 2026-12-15 · Built and ran the synthetic control with changed amounts and key, identical widths, 400 places and the same damage mask. Recovered 14 values and 378 visible digits. A one-place alteration rejected the original key.
- 2026-12-15 · Replayed the historical search. Nine further arithmetic relations balanced. Eight with no fitted row IDs alone recovered the same 13 values present in them. Several amounts recur across days.
- 2026-12-15 · Found 329 exact labels and one value-equivalent difference among 330 mutually firm positions in the two passes. Rechecked doubtful places. A proposed pair of small Monday figures misses by one and the Tuesday hooks conflict. Retained all 22 gaps in the main reading.
- 2026-12-15 · Rebuilt the full key with five equations in the second transcription alone. Seven complete relations there agree. Evaluated all 15 first-pass relations by exact elimination for bases 2 through 36, both directions. Only decimal left to right admits a nonzero solution.
- 2026-12-15 · Generated the literal line pairs, replayed them from the saved key and counted 378 of 400 resolved places, 309 in fully resolved numbers. Filed as a partial numerical worksheet. No external check or collection-wide claim.
- 2026-12-15 · The first profile check flagged two technique fields and the write-up checker required structured doubt entries. Added them. Re-ran the project checks for the profile, texts, doubts, gaps and reading. The year remains explicitly unknown. The prose checker treats the TSV as a single unit, so its score has no bearing on the digit count.
