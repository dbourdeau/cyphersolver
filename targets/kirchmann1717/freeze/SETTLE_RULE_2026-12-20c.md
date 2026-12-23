# Settlement rule c for kirchmann1717 (written 20 Dec 2026 by Claude Opus 5.5, kirchmann_fix, before any settler sees a place)

Why: the independent check of 20 Dec 2026 (output/verify_kirchmann_2026-12-20/NOTES.md) found disputed groups counted
without an image settlement (the doubt rule), and settlements made by a party: the lead agent alone after decoding (N1,
18 Dec), reader A (January files), reader B (covering letter, 0107R, 0108L). Those settlements are reverted
(scripts/make_base.py: N1 to the frozen *_settled.tsv; January files and covering letter to the merge of A and B) and
the places are settled again under this rule. This rule takes over rule b (freeze/SETTLE_RULE_2026-12-20b.md) for the
places below and changes nothing that rule b settled.

Scope (settle/PLACES_S1.tsv, settle/PLACES_S2.tsv, made by scripts/gen_places.py from the reverted base):
- mode `choose`: every doubtful group `{a|b}` of the reverted base of N1 (0059R-0062R), files 0081 and 0083-0094, and
  0044R, 0045L, 0107R, 0108L; the two N1 groups the lead agent changed on 18 Dec that were not doubtful (0059R run 5
  x211/x241; 0061R run 4 68/66), given with both values; the checker's three places (0087L x404/x204; 0110R 464/484 twice);
- mode `look`: twelve groups whose one-digit check was decided by the lead agent toward the word (verdict `misread`, or
  "cannot be told, counts either way"); the settler gets the place and no options;
- file 0068R after its new double transcription and merge (its doubtful groups, mode `choose`).

1. The settler is a helper agent (Claude Opus 5.5) that is not a party: it has not transcribed or settled any place it
   settles, and has seen no key, decode, reading, clear text of the time or earlier settlement of these pages. It gets
   only the frames, band crops cut from them without marks, the place list (page, run, the clear words on the page just
   before the run, the run's first groups, the group's index and neighbours, and in `choose` mode the options), a
   crop/enhance tool, and this rule's criteria. It is told not to decipher and not to choose by sense.
2. Evidence is the full-resolution frame. A digit call needs the digit's defining features (closed or open loop, ascender
   or descender, head, tail) to match one shape of this hand on the same page and no other shape to fit the ink. A strike
   is present when a thin continuous line crosses the numeral body and is distinct from the digits' own strokes and from
   grain; absent when the body is clean; if the band through the numeral is black, blotted or lost, it cannot be told.
   A long pen line across the page is a later cancellation, not a strike; a number crossed out with heavy strokes or a
   blot is a clerk's deletion, `~N`.
3. For each place the settler writes: value, struck (yes/no/cannot tell), confidence (sure/likely/cannot tell), what it
   sees, and when it cannot tell, whether the deciding ink is ABSENT on the film (black, blotted, under a line, at the
   gutter or edge) or PRESENT BUT AMBIGUOUS.
4. `choose`: settled when the settler is sure or likely and its value is one of the options, or when it is sure of a
   third value. Otherwise the place stays doubtful and its word is a hole: the one-digit doubt rule is not used
   (count_reading.py --no-doubt-rule).
   `look`: as rule b, point 6: 'slip' (written as transcribed), 'misread' (written as the alternative the settler
   reads, with that value), 'undecided' (the settler cannot tell the transcribed value from a one-digit alternative;
   recorded as 'slip' with the note 'undecided', counted by the read bar's one-digit rule, and listed), 'other' (a hole).
5. Class of every place left open: IMAGE-LIMITED when the deciding ink is absent (blocker: a better image of the original);
   PERSON-WORTHY only when the ink is present but ambiguous, the settler's call and a second blind call by another helper
   that is not a party (same inputs, frozen before comparison) do not agree on a definite value, and a reason is stated.
   The checker's three places are classed SETTLED, IMAGE-LIMITED or PERSON-WORTHY the same way.
6. The lead agent of kirchmann_fix applies the calls mechanically (scripts/apply_c.py), changes none, and does not run a
   decode or count between this rule's time stamp and the hash of the settled files. The settler's outputs, the settled
   files, the place lists and the scripts are hashed and the manifest's SHA-256 time-stamped (FreeTSA) before the decode
   and count are rerun.
7. After the decode, the count is rerun with targets/kirchmann1717/scripts/count_reading.py (two marked additions: the
   --no-doubt-rule switch; an option such as ?6 has no value). A reading file may change only to write what the key now
   gives for a word that was a hole or [?]; every change is listed. The count is reported before (reverted base) and after.
8. The places the parallel review (output/review_kirchmann_places_2026-12-20/RESULT.tsv) calls SETTLED are applied by
   script as that review states them; places it leaves open stay as they are.
