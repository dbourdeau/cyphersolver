AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# DEPARTURE_H1_D2 v1.0 5Dec2026: a prior-art check of the Cabinet's French tables (ZbPop 453 and 454) before any further key work

Malcolm McBratney's decision, 5 December 2026 13:01 AEST, option B: treat this as a prior-art check. If a contemporary key fits, there is nothing to break. This file is frozen and stamped before any table is opened. It changes nothing in PREREG_H1 s2 or s4: the held-out list, seeds, window, bar and controls stay as they are. The held-out sheets stay sealed.

## Tables tested

- AGAD Zbiór Popielów 454 h36: the French two-part table reaching about 5604, with "Raguza 5052".
- Every page of ZbPop 453 and 454 that round 5 (upstream FRENCH_SEARCH_r5) did not open at full size: 453 h19-h21, h24-h35, h40-h43, h45-h46; 454 h32, h34-h35, h37-h38.
- Also the pages round 5 rejected only on range: 453 h22, h37, h39, h44 and 454 h33, h39.
- Pages that are not French cipher tables (titles, Polish or Italian tables, rules pages) are listed as such and not tested.
- Images: the szukajwarchiwach "_max" JPEGs, plain GET. The hash list is read in Chrome, read-only.

## Data used

Training groups only: the 11,680 deduplicated groups from train/T01-T12 (ana/lines_dedup.json). No held-out scan (70, 76, 90-101, 289) is opened.

## What counts as a fit (fixed now)

1. **Screen.** A table passes the screen if its values cover the training word ranges: at least 40 of the 60 most frequent training values above 5 have an entry in the table, under its own rules.
2. **Fit test.** For a table that passes the screen:
   - decode the passage made of training groups 1000-1099 of lines_dedup.json, under the table's own rules;
   - decode every occurrence of "3125 2299".
3. **The table fits** only if both hold:
   - at least 60 of the 100 passage groups give French that reads as connected sense (judged by me, the runner, with the decoded passage saved in full);
   - "3125 2299" gives one consistent phrase every time.
4. **Anything else is "does not fit".** The result is recorded per table: screened out, tested and failed (with counts), or fits.

## What follows

- **If a table fits:** it is recorded in PRIOR_ART as a contemporary key. If PREREG_H1 allows it, the frozen held-out test is then run once with that table as the frozen key. The table is transcribed into KEY_FR_v1.tsv, frozen, hashed and posted on #1023 before any held-out block is transcribed. A filing is made only at the gate, and describes the result exactly as a first reading with the archive's key, not a break.
- **If nothing fits:** back to option A. Malcolm is emailed an estimate of runs and hours before any more Fable runs.

The checks were done with AI tools and no person checked each record by hand.
