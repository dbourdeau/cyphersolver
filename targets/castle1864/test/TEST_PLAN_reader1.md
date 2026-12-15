# Castle journals (Clements M-1730), coded passages: test plan

Written 2 Dec 2026 before running any test. Author: AI agent (Claude Opus 5.5); nobody has checked this.

Alphabets used (read from the page images, not from memory, not from OCR alone):
- Four-element code ("Alphabet of four elements for flags in motion"), Myer, *A Manual of Signals*, new ed. 1868 (New York: Van Nostrand), p. 107; code signals (5 end of word, 55 end of sentence, 555 end of message) p. 108. Internet Archive `manualofsignalsf00myerrich`, PDF leaves 141-142.
- Two-element General Service Code, same book p. 68 (3 end of word, 33 sentence, 333 message), leaf 86.

## Tests, in order

T1. 1865 digit passages (PDF p366 and p369): direct look-up in the four-element alphabet, group by group. Pass = every complete group is a letter of the table and the letters make English words at the 5 / (5) marks. Fail = groups outside the table or no words.

T2. Same digit passages, direct look-up in the two-element General Service Code (only if T1 fails; digits 3 and 4 cannot occur in that code, so expected to fail).

T3. 1864 stroke passage (PDF p223 with p224): the symbols are strokes `|`, `/`, `\` with `5` and `5-5-5` as terminators, so the four-element code (5 = end of word, 555 = end of message) is the working frame. Test: map the three stroke shapes to digits in every possible way (all 4^3 = 64 assignments of {|,/,\} to {1,2,3,4}, plus the 2^3 = 8 assignments to {1,2} for the two-element code) and look each group up directly. Score = number of readable groups (whole group in the table) on the fully seen line (p223 lines 1-2, 11 groups). Pass = an assignment reads every seen group and the word between terminators is English. Only the steep strokes that could be either `|` or `\` are flagged as doubt; the test is rerun with each doubtful stroke switched.

T4. If T3 gives nothing: treat each distinct stroke group as one unknown letter (a cipher-disk or private substitution) and check whether the group count, repeats and word lengths could fit English at all; solve as simple substitution only if there are enough groups (rule of thumb: under about 25 letters of text a simple substitution is not uniquely solvable; report that, do not force a reading).

A failed test is a result and stays in NOTES_castle.md.
