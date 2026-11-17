# Second frozen plan (written 17 Nov 2026 after plan 1 ended VOID), Fraser 1765 cipher
Why a second plan: plan 1 (data/PLAN_frozen.md, hashes in data/PLAN_HASHES.txt) ran once at 11:45 EST and ended
VOID: its best key read 0.662 of the fitting words as words (mark 0.70). Its decoding of the FITTING lines was
nevertheless largely readable English ("after writing this better i tispatehet it trom him ..."). The worker then
fitted a key BY HAND on the same 11 fitting lines only (data/key_plan2.json). The held-out lines (P1L02, P1L03,
P1L07, P1L08, P1L10, P2L01-P2L04) have NOT been decoded by any script or by hand before this plan was hashed.
This is disclosed: plan 2 is a second registration made after seeing the plan-1 fitting output, not a blind
first run.
Test (run once by scripts/plan2_test.py): the frozen key applied mechanically to the settled transcription
(data/transcription_settled.txt, unchanged since plan 1, first readings, rule J joins). Measure = share of held-out
cipher words whose decoding is in the same period word list as plan 1 (Illinois Historical Collections 10-11,
strings occurring at least twice). Pass mark: at least 0.80, and above the highest of 1,000 controls made by
shuffling the key's plain values among its cipher signs (seed 27041765). Also reported, not part of the pass rule:
the same share on the fitting words, and the share among held-out words free of any letter marked doubtful.
Outcomes: PASS / MISS as in plan 1. Corrections of transcription made after the run are reported separately as
departures from the mechanical decode and do not change the result.
