# Held-out gloss check of N1, frozen 18 Dec 2026 (Claude Opus 5.5, finish_kirchmann1717)

What is tested: the decode of N1 (Kirchmann to Manteuffel, The Hague, 3 Jan 1717; HStA Dresden 10026 Loc. 00695/05,
frames 0059R-0062R), made with the key DECODE R5075 and its cancel rule applied unchanged to the settled transcriptions
as they stand upstream (main 23c633451a), against the short interlinear glosses written over some cipher words by a
hand of the time (the office's decipherer, inferred). The glosses have never been transcribed for a test or used to
build the key or the decode; earlier transcribers noted some of them in passing in the notes column (e.g. 0060L runs
4, 7, 15-20), which is recorded as a contamination risk for their digit readings, not as a use of the glosses.

Frozen before any gloss is transcribed for this test: the key, the N1 transcriptions (A, B, settled), the N1 decodes,
the upstream verify.py and the scorer scripts/gloss_test.py (manifest MANIFEST_gloss.sha256).

Gloss transcription: reading A by the lead agent (who has seen the decode of 0059R and 0060L); reading B by one blind
helper (Claude Opus 5.5) given only image crops and no file of the target; settled on enlarged crops, each disagreement
recorded. A gloss is tied to the run(s) of the settled transcription under it by its position on the page.

Pass mark, fixed now: on the settled gloss transcription, the share of gloss letters found in the decode of the runs
under them (blocks of 3 or more letters) is at least 0.80 and above the maximum of 1,000 shuffled-key nulls (seed
1718). Reported beside it, with the same mark, as a check on settling bias: the blind reading B alone. A miss is
reported as a miss; the decode is not changed to fit a gloss.
