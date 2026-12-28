# CEHM v145: reyes1886 groups on the 1885 cipher/translation pairs

Written 27/12/2026 before any cipher group was transcribed or aligned.

## Not blind
The writer has seen both pages of DLI.3.405.1 at screen size (cipher and translation) and the v145 note (which
reports that the first 14 groups of 405 give "reservadamente"), and the reyes1886 context values
12=ch, 20=p, 40=j, 53=v, 82=ch. No occurrence of those five groups has been located or aligned.

## Material
Cipher groups transcribed from the CEHM scans (DLI.3.405, 472, then 432, 417, 461, 464, 458 as budget allows);
translation = the contemporary "Traducción" on the same record, transcribed as written.
Key = targets/reyes1886/key.tsv as on origin/main (built from DLI.3.524.1 only), unchanged.

## Method (script align.py)
Global alignment of the decoded sequence (known groups = key letter; unknown groups = wildcard; clear words kept
as letters) with the translation letters (lower case, no accents; a group may take "ch" as one unit).

## Sure occurrence of a group
The group is read without doubt on the image (not marked "?"), it takes one translation unit, and among the 3
tokens on each side at least 4 are known letters (key groups or clear words) equal to the aligned translation letter.

## Verdicts
- Gate: on sure-context groups already in the key, agreement >= 0.90, else no verdict at all.
- "confirmed": at least 2 sure occurrences, all with the same value. Compared then with the context value.
- "seen once": exactly 1 sure occurrence.
- "conflict": sure occurrences disagree; reported, not decided.
- New groups (absent from key.tsv): same three classes; only "confirmed" ones go into an extended key.
## Controls
200 keys with the letters permuted among the same groups: agreement rate and number of sure occurrences.
Real key must beat all 200.
