# Protocol, Ilten codes A (1697) and B (1705-06): key from the interlinear gloss

Written 31 Dec 2026, before any count or alignment. Disclosure: the transcriptions of all four letters had been read
by eye before this was written, so the held-out test is run by an automatic aligner that sees the training part only.
The two codes are never mixed.

## Data (frozen: origin/main 316dda9fc2d)
letters_BC_1705_1706.txt, letter_D_1706.txt (code B); letter_A_1697.txt (code A). Runs `[groups = gloss]`.
Normalisation of glosses: lower case, accents removed, ß = ss, only letters a-z kept.
Runs separated only by spaces, line ends or punctuation form one block: the interliner's gloss may slip over a run
boundary, so a value may cross it (at a penalty). Unglossed runs are not used and break a block.
A group with a hidden digit ('?') takes part in the alignment but never enters the key.

## Aligner (align.py)
Each group of a block takes a contiguous, possibly empty, piece of the gloss, in order, all letters used.
Dirichlet model per group, Gibbs sampling, fixed seeds, 12 restarts, best joint score kept. No hand correction.

## Held-out measure, code B
Training: letters B and D. Held out: the whole of letter C. One run.
Token tested: a token of a glossed run of C whose group has a non-empty training value.
Agreement: the largest number of tested tokens of the block that can be placed exactly, in order, in the gloss, the other
tokens being free (0-16 letters).
Tier 2 = at least 2 concordant training occurrences and none discordant; tier 1 = every other training value.
Primary figure: tier 2, group 224 ("de", very frequent) and nulls left out. Also reported: tier 1, distinct groups.
Control: 200 random permutations of the training values among the groups tested.
Bar: primary figure at least 80 % and above every control. Below it, key B is not committed.

## Held-out measure, code A
74 groups: too few for a fixed split. Leave-one-block-out: each block is predicted from the others, same rules, all tiers
pooled, 200 permutations. Descriptive (low power); bar: above at least 95 % of the controls.

## Final key
Built on all glossed runs from the aligner's proposal, then read through by hand; every hand change is listed.
- `confirmed`: at least 2 occurrences with the same value and no unexplained counter-example.
- `single attestation`: one occurrence; `direct` when the gloss stands over that group alone, `split` when the value is
  our cut of a longer gloss.
- `doubtful`: occurrences that disagree, or a cut that cannot be fixed.
- Same value written otherwise (French / German word, spelling, inflection of a word group) is a variant, and is listed.
Agreement of the final key on the full set is a consistency figure (in sample), not a test.
No published reading, state or review changes. Nothing is relaxed after the result.
