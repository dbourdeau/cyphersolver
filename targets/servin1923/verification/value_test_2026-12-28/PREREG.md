# Pre-registration: a sibling test of five Clave E values, 28 Dec 2026

Written and hashed (PREREG.sha256) and committed before any letter named below was opened or decoded. Made by an
AI agent of this project, under the maintainer's delegation of 20 Dec 2026. The agent knows the key (`../../key.tsv`)
and the proposed values: every copy made in this test is **key-aware**, not blind.

## Values under test

| Group | Proposed value | Where it was proposed | Places in counted documents |
|---|---|---|---|
| 84 | ENVIADO (a whole word, as 81 JEFE, 82 MOVIMIENTO) | letters_1924-1927 (`key_additions.tsv`): ink note *enviado* (11.1110.1), pencil *el enviado* (12.1200.1) | 6.609.1 (diaz_letters_1921_1922); letters_1924-1927 |
| 37 | K | letters_1924-1927: *Kellog*, *Norfolk* in 12.1214.2 | none counted (12.1214.2 is decoded, not read) |
| 71 | X (pair of 21 = X) | letters_1924-1927: *exponiendose*, 15.1433.1 | letters_1924-1927 |
| 75 | Q (pair of 25 = Q) | *aquí* (11.1071.2), *re-75-uiza* (12.1151.2) | 12.1151.2, 11.1071.2 |
| 98 | unknown; one place, DCXXI.1.115.2 p1.08, *que 98-a-b-u-n-d-a-n* | none | 1.115.2 |

## Letters, and the order they are opened in

From the "Clave E" record of `research/hunt_2026-12-23/mexico5/held.json`, only letters in no servin1923 set (not in
this folder, letters_1924-1927, letters_1922 or diaz_letters_1921_1922; checked by a search of every file of
`targets/servin1923/` for the shelfmark). Named letters with a period gloss come first, then the 1917 neighbours of
1.115.2 (the only place of 98), then letters spread over the volumes:

1. DCXXI.2.143.1 (glossed, per held.json)
2. DCXXI.3.310.1 (glossed under every run, per held.json)
3. DCXXI.8.734.1 (decipherment in pencil at the foot and on the back, per held.json)
4. DCXXI.1.114.2
5. DCXXI.1.117.2
6. DCXXI.2.124.2
7. DCXXI.2.149.2
8. DCXXI.3.248.2
9. DCXXI.4.332.2
10. DCXXI.4.384.2
11. DCXXI.5.474.1
12. DCXXI.6.586.1
13. DCXXI.7.648.1
14. DCXXI.7.687.2
15. DCXXI.8.761.1
16. DCXXI.8.816.2
17. DCXXI.9.837.1
18. DCXXI.9.871.1
19. DCXXI.10.988.2
20. DCXXI.10.1030.2

Images: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/<vol>/<num>/<part>/DCXXI.<vol>.<num>.<part>.000<N>.jpg`,
N = 1, 2, ... until the first missing image, at most 4 per letter; one request at a time, 2 s apart. Kept in `img/`
(git-ignored), not committed.

Stopping rule: letters are opened in the order above. A letter with no Clave E run is skipped and does not count.
Stop after 15 letters with Clave E runs, or as soon as every one of the five groups has 3 occurrences, whichever comes
first; if the list runs out first, stop there.

## What is recorded

For every run in which 84, 37, 71, 75 or 98 occurs: the run as copied (key-aware), the word the key gives with the
tested value, and the period gloss or clear copy over or beside it where there is one. Runs without these groups are
not copied. Nothing else in the letters is read or counted in this pass; the letters are listed in the NOTES as found,
for a later pass.

## Pass criterion (fixed here)

An **occurrence** is one place of the group in a run of a letter opened in this test, its figures legible.

- An occurrence **supports** the value when the word the key gives with it is the word of the period gloss or clear
  copy at that place, or, where there is none, a Spanish word (or a known proper name) that fits its context. A word
  that is right but for a writer's slip in another group still supports it, if the slip is one figure and the tested
  group's letter is the one the gloss gives.
- An occurrence is **contrary** when the gloss or clear copy at that place gives another letter or word for the
  group, or when no Spanish word or name fits with the tested value but one fits with another value.
- Otherwise (illegible gloss, word not settled either way) it is **neutral** and counts for neither side.

A value **passes** when it has at least **2 supporting occurrences in independent places** (two different runs; two
letters preferred, and the result says when both are in one letter), and **no contrary occurrence**. With fewer than
two supporting occurrences it is **not confirmed** (too few) and stays a hole. One contrary occurrence **fails** it.
For 98 the test is open: a value passes only if a gloss or clear copy gives it at 2 places and it also gives a word
at DCXXI.1.115.2 p1.08; otherwise 98 stays a hole.

## What follows from a pass

A value that passes stops being a hole where it occurs in the counted documents, and the count is redone with
`../combined_2026-12-27/count.py` (no document counted twice). The new letters are **not** added as counted documents
in this pass. A count of 95% or more is not called "read" until the README read bar has been checked in full.
