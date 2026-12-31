# R1944: a partial key from the clear copy and the Berlin table (31 December 2026)

Contributed by Brice Dudout (L'Europe chiffrée). Alignment, key and measurement were made by AI agents (Claude Opus 5.6).
No person has checked them. The alignment and the test were made without opening an image; a blind copy of the groups was made afterwards.

The text of this letter has been known since its own time: the ministry's clear copy stands on fol. 295. **What is added here
is the key, not a reading.** The code is the Berlin code of the same envoy, rebuilt in `targets/bourdeaux1799`
(`dudout/berlin-table/TABLE-BERLIN.tsv`, letters of 1799-1800). R1944 was not among the letters of that table.

## Files
- `key.tsv`: one line for each of the 106 different codes of the letter, with status, times and places here, and the Berlin value beside it.
- `alignment.tsv`: the 115 groups against the clear copy. `build_key.py` makes `key.tsv` from it.
- `heldout/`: the rule, the frozen key, the script and the result of the test.

## The key
| status | codes | groups | meaning |
|---|---|---|---|
| sure | 29 | 35 | HIGH in the Berlin table and at its place here, or fixed at two or more places here |
| probable | 21 | 22 | MED or LOW in the Berlin table and at its place here (also two nulls) |
| once | 9 | 9 | not in the Berlin table; fixed here at one place, as the only group between two fixed neighbours |
| open | 47 | 49 | not fixed by the alignment, or in conflict |

66 of 115 groups have a value. New beside the Berlin table: 927+ Cyffer (three places, already proposed in `NOTES.md`), and once each
116v R-, 657 eigentlyke, 62v renvoy, 545. door, 525v van een, 284: waar door, 283: waar, 69: was, 125v "reden, dat".

669= is counted sure for L08.10 (om); its second place, L10.5, stays open.

## Held-out test
The rule was written and hashed first. The key was built on fol. 294r (the 436 HIGH codes of the Berlin table and 29 values fixed on that page),
frozen, and run once on fol. 294v.

| valued groups | at their place | score | best of 200 shuffled keys | gap | bar |
|---|---|---|---|---|---|
| 12 | 11 | 0.917 | 0.500 | +0.417 | 0.85, +0.30, 12 groups: **passed, with no margin** |

What limits it:
- **Not blind.** The HIGH codes had been run on the whole letter on 7 December 2026 (0.77 on 26 words), and we had read that output.
  Eleven of the 12 valued groups are HIGH codes; the twelfth is 927+.
- The part meant to be blind (MED codes alone) has one valued group on this page, not at its place. It says nothing either way.
- 12 valued groups is exactly the minimum. One of the 11 placed is `29` (-a-), and the transcription in `targets/toulon1803` gives it a mark.
  If that were right, 10 of 11 would remain, under the minimum. The blind copy below has no mark on it. With that whole transcription, run afterwards: 10 of 10,
  best shuffled key 0.400 (`heldout/AFTER-THE-TEST.txt`).
- The one miss is the second 669= (om), where the clear has "heeft". The table has 667= heeft, but the blind copy also reads 669=.

Run it again from the repository root:

    H=targets/R1944/dudout/key-3112/heldout
    python $H/measure.py $H/KEY-K.tsv targets/R1944/texts/R1944_transcription.txt $H/clear_294v.txt 8 11 1801 200

In the frozen files, `building_values.tsv` counts the dash in line L02 as a place, so its numbers after L02.2 are one higher than in `alignment.tsv`.

## Conflicts with the Berlin table, left open
- 652~ stands for "Hy"; the table has -hei- (same sound).
- 301~ stands for -nom- in "genomen"; the table has n- four times and -nom- once.
- 733~ is -en- twice here; the table has -ren and -en, two each. Given as probable.

## Suggestions, not in the key
626: could be "geworden": it is the only word common to its two stretches, and 622: is "wierd", 631: "worden". 191: could be "Vry".
In line L10 the order suggests 549: willen, 61~ naar, 29 with a mark Petersburg, 653: zenden.

## Earlier work on this letter in the repository
- `targets/R1944`: the clear copy found and transcribed, and the transcription of the groups used here.
- `targets/toulon1803/R1944_transcription.txt` and `R1944_alignment.tsv` (September 2026): a second transcription and an earlier alignment.
  The two transcriptions differ at 22 of 115 groups (some only in the mark). That alignment gives about one word to each group and leaves 13 and 8 groups without a
  counterpart; ours lets syllables and nulls stand, and the two agree on
  twelve codes (237:, 927+, 480v, 953=, 185v, 283:, 981:, 875+, 148~, 595~, 736~, 58).
- `targets/bourdeaux1799/dudout/berlin-table/r1944-hint/`: the unregistered run of 7 December.

## Blind copy of the groups, after the test (Nationaal Archief 2.01.08 inv. 257, scans 0432 and 0433)
A new AI agent that had seen neither text nor key copied the eleven lines from the public scans. The question was fixed before: does the sign after 29 belong to 29? It read
`29` without a mark, then two short oblique strokes standing alone after the dot, as after 348 in L11. So the test keeps its 12 groups. It was not run again.

At the other doubtful places it reads 669= (L10.5), 31 with the 3 written over another figure (L08.3), 62v (L02.6) and 69: (L08.1), as our copy does. It differs from our copy at:
- L04.2: 585v, where we have 525v and `toulon1803` has 335v. The value "van een" stands at this one place only, so the code is not settled.
- L03.10: 545 without a dot above. L08.6: 556: with two dots. L05.8: 267=, the code of the table. L09.2: 354 without a mark, the code of the table.

The key and the frozen files are not changed.
