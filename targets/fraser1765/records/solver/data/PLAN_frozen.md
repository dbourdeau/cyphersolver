# Frozen test plan: Fraser to Gage, Ilinois 27 April 1765, cipher postscript (gage.2137.041 images 29-30)
Written 17 Nov 2026 by the worker agent (AI) BEFORE any attempt to solve. No key, partial key or trial decoding
has been made. The hash of this file, the settled transcription and the two scripts is recorded in
NOTES_fraser1765.md with the time from `date`.

Text: data/transcription_settled.txt (first readings; inserted letters in place; struck word left out; capitals
treated as the same sign as their lower-case letter; punctuation dropped). Rule J: a word that opens a line with a
colon is joined to the last word of the line before (two cases: P1L02/P1L03 and P2L01/P2L02) and belongs to the
earlier line.

(a) Fitting text: 11 of the 16 lines of image 29 (two thirds, rounded up), drawn by
random.Random(20261117).sample(['P1L01'..'P1L16'], 11).
(b) Statistics and word list: Alvord and Carter, Illinois Historical Collections vols 10 (The Critical Period
1763-1765) and 11 (The New Regime 1765-1767), Internet Archive OCR text, held locally
(output/sweeps_2026-11-16/sweep_gage_papers/print/); these volumes print letters of Fraser, Gage, Croghan and
others of 1763-1767. Word list = every letter-string occurring at least twice (lower-cased; one-letter words only
'a' and 'i'); letter statistics = word-internal letter trigrams with word boundaries from the same list.
Model: each cipher sign stands for one plain letter; two signs may stand for the same plain letter (homophones
allowed); nulls and signs standing for two letters are NOT modelled (the word lengths look like ordinary English
word lengths); a sign seen only in held-out text has no value and its word counts as not read.
Solver: hill-climbing with 120 random restarts x 4,000 steps (change one value or swap two), seed 1765; score =
trigram log-likelihood of the decoded words + 3 points per letter of each decoded word found in the word list.
(c) Held-out text: the other 5 lines of image 29 and all 4 lines of image 30.
(d) Test, run once: share of held-out cipher words that, decoded with the fitted key, are words in the word list.
Pass mark (fixed now): at least 0.80. Controls: 1,000 keys made by shuffling the fitted key's plain values among
its cipher signs (seed 27041765); the held-out share must also exceed the highest control.
(e) Outcomes: PASS = held-out share >= 0.80 and above every control. MISS = fitting worked but either condition
fails. VOID = no key reaches a share of 0.70 of fitting words in the word list (no test run).
Hypothesis tested first (H1, from the heading 'K k' on image 29): a shift alphabet (all 26 shifts, direct and
reversed, which includes a=K and K=a). If any reaches 0.70 on the fitting text it is the fitted key and the general
solver is not run. Otherwise the general solver runs.
One run only: scripts/solve.py writes data/solve_run.json. Anything done after the run (reading doubtful letters,
departures from the mechanical decode) is reported separately and does not change the test result.
