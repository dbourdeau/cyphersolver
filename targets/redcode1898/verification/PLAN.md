# Frozen plan: Woodford's cipher telegram of 27 Jan 1898 and the Madrid digit rule

Written 11 Dec 2026 by an AI agent (Claude Opus 5.5) before running `test_woodford.py` on Woodford's text. No person has checked it.

## Question
Woodford's cipher telegram from Madrid, 27 Jan 1898 (NARA M31 roll 124, frame 0063), has no period decipherment on the form. His despatch No. 131 of the same date (frame 0064) confirms its text in clear: Spain appreciates the friendly character of the Maine's visit to Havana and will return the courtesy. Weber (Masked Dispatches, 2013, p. xvi n. 3) says the Madrid legation rearranged the digits of 1876 Red Code numbers: message = d1 d5 d4 d2 d3 of the codebook number. Does that rule, applied to Woodford's groups, place each group in the alphabetical stretch of the Red Code where his clear words belong?

## Evidence used (frozen)
- `settled_tokens.tsv`: the glossed Red Code telegrams of Lee (Havana, 10 Feb and 8 Apr 1898) and Dent (Kingston, 4, 20, 21, 24 Apr 1898), two blind transcriptions (A and B) agreeing on all 180 tokens; five glosses on Lee 10 Feb settled on the image with the Department's fair copy (frame 0067) where the gloss is faint. Lee's April numbers carry an additive of 450, which the Department clerk subtracted on the forms; the table uses the clerk's codebook numbers.
- Six codebook values printed by Weber (confidential 21742, letter 37757, seventh 49498, America 12641, books 18178, clerks 20375).
- `woodford_clear.txt`: the confirmation text.

## Test
`python3 -I test_woodford.py`. Anchors are single-word glosses only. A dynamic programme aligns Woodford's 22 tokens to the clear text (his clear words of/to/the/by must match; each of the 17 code groups takes one or more consecutive words). A group fits when one of its words sorts between the glosses of the nearest anchors below and above its transformed number. Each of the 120 digit permutations is scored the same way.

**Pass:** Weber's rule (14532) fits at least 13 of 17 groups, no permutation other than 14532 and 14523 reaches its score, and 14523 does not exceed it. 14523 differs only in the order of the last two digits, which the anchors cannot resolve. That is why the bar was amended before the freeze, after the plants showed the tie. Also reported, with no pass condition: the identity rule (straight numbers) and a null that shuffles the anchors' glosses 200 times (seed 1898).

## Controls already run (before the freeze)
Plants (`plants_results.txt`): each glossed text was re-enciphered with Weber's rule and its own glosses were removed from the anchors. 5 of 6 passed. The miss is the 4-group text, which ties. In the plants, Weber's rule fitted 94-100% of groups against a best other permutation at 66-81%.

## Disclosure
While reading the images, before this plan, the agent worked out by hand about ten of Woodford's groups under Weber's rule and saw that several fell near the expected words. The test is therefore not blind to that impression. Its force rests on the 118-permutation comparison and the shuffled-gloss null, which do not depend on the agent's judgement.
