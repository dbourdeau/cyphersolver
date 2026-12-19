# PREREG v1 - bonde1675code246: one held-out test of the System 2 table on 113R L19-L33 (Brice Dudout, 7 Dec 2026)

Written and frozen (MANIFEST_v1.sha256, `tools/holdout/freeze.py`) before any decoding of these lines. The freeze commit
is pushed to the fork branch `dudout/bonde1675code246-held-out` before `measure.py` runs (README, step 3, first option).

## Key (`key_v1.tsv`)
- Viktor Kvant's System 2 table, `contributor_kvant/nyckel_sys2.tsv` (SHA-256 77bc167543c5a186442bb9d541e258ee9e198441d692d2ed08d2f59b5028400e, as in his SHA256SUMS.txt and
  merged in #1315), columns `tal` and `varde` only, **unchanged**: 103 values, doubled consonants kept (212 tt, 216 ll,
  220 mm, 224 nn, 246 tt). Codes absent from the table break the decoded run (measure.py).
- The table was built from 114 left and the main Bonde system (his plan_locked.md); 113 right was not in its material.
  We have added nothing to it and will not change it after the run.

## Held-out passage (`holdout_v1.txt`)
- 113 right, cipher lines L19-L33: 301 groups. Transcribed on 14 Nov 2026 by two blind sub-agents and an arbiter
  (`transcriptions/113R_L19-L33/passA.tsv`, `passB.tsv`, `arbitrage_fr.md`), frozen that day as
  `transcriptions/113R_L19-L33_final.tsv`, SHA-256 d428dfd358ae68a7eb33528d96ef89c2cf1862427b789eaf77665ab64aa9e391,
  the hash published in `protocol/PREREG-CODE246-ADDENDUM-1.md` (on main through PR #647).
- `holdout_v1.txt` = column 2 of that file, first choice where the arbiter left two (`a|b` -> a), one illegible group `?`
  (H25 rank 21). Written on 27 Nov 2026 by a script that prints no number. Nobody has decoded these groups with any key.
- The third column of the frozen file is the interlinear gloss written OVER lines L19-L33, which is not their clear
  (the chancery gloss runs ahead of the cipher, see NOTES "The gloss runs ahead of the cipher"); it is not used here.

## Reference (`reference_v1.txt`)
- The clear of L19-L33 is the middle of the period gloss G01-G20: from G10 word 4 ("migh") to G19 word 3 ("or###"),
  71 words, 318 letters. Bounds fixed on 27 Nov from the training alignments only (113R L18 ends on "behagade",
  114L begins on "...beklaga").
- Text: `REFERENCE-G05-G20.txt` (SHA-256 96e9e2715d11...dc23, hash published in ADDENDUM-4 on main), our gloss reading
  checked blind by three sub-agents on 14 Nov. Normalised as in training (abbreviations expanded, w = v, j = i), letters
  marked `#` (unconfirmed) dropped. measure.py then removes diacritics (a-ring, a-umlaut -> a, o-umlaut -> o).
- A few letters may be off at either end (the final e of "behagade" left to L18; "###" of "or###" dropped). Declared here,
  not corrected later.

## Metric and decision (house rule, unchanged)
- `char`: letters matched by difflib between the decode and the reference, over the longer string.
- 200 controls: values of the codes present in the passage shuffled among those codes, seed 1676000.
- PASS only if score >= 0.85 AND score >= best control + 0.30. Also reported, not decisive: rank, z, and a reading of the
  decode against the gloss, word by word.

## Prognosis, written before the run
- On 114 left the same table gives 70 of 128 words sure (NOTES); the gloss reference here has dropped letters and the
  table has no value for some codes. Expected: score about 0.55-0.80, controls about 0.30. **Probably NOT a pass at 0.85;
  the margin probably reached.** If so we will write "clear signal over the controls, threshold not reached", no more.

## Rules
- One run of measure.py. The passage is burnt after it. No change of key, reference or threshold after the freeze.
- No image in the repository (Riksarkivet R0003797).
- Our own key v1 of 27 Nov (frozen locally, never published, never measured) is abandoned and will not be measured on
  this passage.
