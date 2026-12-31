# R1944: rule for the key and the held-out test (written before any calculation, 31 Dec 2026)

## What is already known (contamination, declared)
- The Berlin table of `targets/bourdeaux1799/dudout/berlin-table/` (1799-1800, 436 HIGH codes) was run on the whole of R1944
  on 7 Dec 2026, not pre-registered: 0.77 on 26 words. We have read that HIGH decode, both pages, before writing this rule.
  So the held-out test below is NOT blind for the HIGH codes. It is blind for the MED codes: their values on this letter
  have not been looked at.
- `targets/R1944/NOTES.md` already proposes 927+ = Cyffer and 237: = zyn. The same 927+ stands on the held-out page.
- The clear text is the ministry's copy of the time. Nothing here is a new reading of the letter.

## Portions
- Building part: fol. 294r, lines L01-L07, against the clear from "De Heer van Rosencrantz" to "waar in zyn Cyffer".
- Held-out part: fol. 294v, lines L08-L11, against the clear from "was, is geforceerd" to "over te brengen".
  The cut is the page break; the clear is cut after the second "Cyffer" (927+, last group of L07).

## Key measured
K = the 436 HIGH codes of TABLE-BERLIN-H.tsv (unchanged) + the values fixed on the building part by hand alignment
(codes that the HIGH table lacks, or that it contradicts there: then the R1944 value replaces it and the conflict is listed).
MED and LOW codes enter K only where the building part confirms them. They are not used otherwise, because
bourdeaux1799 showed that HIGH+MED stays under the bar.
A value is fixed on the building part only if (a) the table (any class) gives it and it stands at its place, or (b) it is the
only group left between two fixed neighbours for a whole piece of the clear. Else the group stays open.
K is frozen (SHA-256) before the verso is decoded with it.

## Score (one run)
Script `measure.py`. A group marked `?` is left out. A valued group is "placed" when its value stands in the clear of the
portion, in the order of the groups, without overlap; an edge without hyphen must be a word edge. The score is the largest
number of placed groups divided by the number of valued groups (dynamic programming, same for the controls).
Spelling: lower case, no accents, ij=y, z=s, ck=k, aa=a, ee=e, oo=o, ae=a. Nulls are left out.
Controls: 200 keys with the values of K permuted among its codes, seed 1801.

## Bar
The key holds if score >= 0.85 AND score >= best control + 0.30 AND at least 12 valued groups. Otherwise nothing is committed.

## Declared beside it, not deciding
1. The same score for the MED codes alone on the verso (blind part), with 200 controls.
2. K without the codes fixed on the building part (HIGH only).
After the test the verso is aligned in its turn to complete the published table; those values are marked as added after the test.

## Status of a value in the published table
Attestations = number of times the code stands at its place in R1944, and beside it the number in the Berlin table.
- sure: Berlin table HIGH and at its place here, or fixed at two or more places here.
- probable: Berlin table MED or LOW and at its place here.
- once: no value in the Berlin table, fixed here at one place only by its neighbours.
- open: anything else, and every conflict.
