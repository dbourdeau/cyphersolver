AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# DEPARTURE_H1_D4 v1.0 5Dec2026: the frozen key KEY_FR_v1, its decoder, and how the single test is run

**What this file does.** It freezes the key and the decoder before any held-out block is cropped or transcribed. It also sets down, before the test, every working rule that PREREG_H1 s 4 leaves open. It is frozen, hashed, stamped and posted on #1023 before the test starts. Malcolm McBratney chose option A on 5 December 2026 at 17:08 AEST ("a"): freeze and run the single test as registered, knowing the J ceiling set out in s 1.

**What does not change.** The held-out sheets (s98R, s70R, s76L, s289L; scans 70, 76, 90-101 and 289 excluded from key work) stay as they are, and so do the seeds (20261112 and 7), the 5,000 shuffles per seed, the 120-group window, the 65% bar (78 of 120), the gate per block (never pooled), the blind readers A and B, the blind judge and the statistic J. No held-out image or group has been seen by the runner or by any solver.

## 1. How the key was built (training scans only)

- **Fable runs.** Malcolm McBratney approved them on 5 December 2026: "do c and use fable" at 14:26 AEST, and at 15:39 AEST "Yes on more fable ... till you reach the goal no need to keep asking just keep going". A further approval came at 16:39 AEST.
- **Transcription.** Training text came from 12 + 3 + 5 + 7 Fable readers over four batches, giving about 40,000 groups after de-duplication. Each reader's transcript was audited and passed clean.
- **Solver rounds.** Each round was audited and passed clean:
  - F1-F3: the layout.
  - G1-G5: slices of the code book; G5 found the selector rule.
  - H1-H5: full book words; H5 found that codes ending in 0 are nulls.
  - K1-K5: completion.
  - L1-L3: whole-letter sense review.
- **Crib.** The No I word list (ZbPop 453) was used as a crib, on training data only, and is disclosed.
- **Runner edits.** Values supplied from history rather than read from the text were removed: 464 (a year) and the surnames at 6007, 6031, 6105 and 6133. Note-values were also removed.
- **Held-back controls.** Four windows of training rows were held back from every solver: two from batch 2 and two from batch 3. Each was scored by a fresh blind Fable judge as the key grew.

| Key | c3A | c3B | c4A | c4B |
|---|---|---|---|---|
| round 4 (F2) | 32% | 50% | - | - |
| KEY_r5 (J5) | 71.7% | 83.3% | 84.2% | 71.7% |
| KEY_r6 + decoder (J6) | 75.0% | 89.2% | 89.2% | 87.5% |
| KEY_r7 + decoder (J7) | 75.0% | 95.0% | 90.8% | 89.2% |

Pilot J ranks on the same windows (seed 99, not a test seed, 5,000 shuffles), KEY_r7: 610, 5, 1, 181. J reaches rank 1 only when nearly every decoded letter falls in a lexicon word. A single "j'ai" (spelled "iai", which cannot be segmented), or one name the lexicon lacks, is enough to lose rank 1. This is reported now, before the test.

## 2. The frozen key and decoder

- **KEY_FR_v1.tsv.** This is KEY_r8, with 1,088 codes, each marked S or P with its source.
- **dec.py (dec7 v1.0).** The decoding rules:
  - **Nulls.** Every code ending in 0 is a null. So are the bands 68-100, 223-399, 457-473, 485-499, 680-799, 1000-1999, 2400-2499, 2890-2999, 3140-3299, 3300-4899, 4900-4999, 5140-5999, and 6300 and above, unless the key values the code.
  - **Selector digits.** A digit n after a code of 500 or more strikes the last n letters of that word ('_' is not counted). A digit after a smaller code is a stray.
  - **Blocks.** A block is decoded as one stream, so a digit at the start of a line joins the word before it.
  - **Stops and other tokens.** 219 is shown as '.', 222 as '¶', and the symbols as ','. An unvalued code is shown as [code].

## 3. Working rules for the single test (PREREG_H1 s 4), fixed now

1. **Crops.** test_chunker.py cuts each held-out block from its template top in HELDOUT_H1.tsv down to the page foot, in crops of about 5 lines, using the same line finder as training. The runner never opens these images.
2. **Readers.** Readers A and B are two fresh Fable runs per block. Each works in its own folder, with the training reader prompt (PROMPT_TEMPLATE.txt, frozen here), Read and Write only, and is audited. Neither sees the key, the other reader or any decode.
3. **Consensus** (test_build.py). The two readings of each line are aligned token by token, with exact match. A group counts only where A and B agree. A disagreement, or a group one reader lacks, is shown as '?' and is judged N.
4. **Window.** The window is the first 120 decoded entries from the block's first line that are not null and not a stop mark ('.', '¶', ','). Stop marks are left out so that punctuation cannot add easy S marks. This is the stricter reading of "groups that are not null", and it is the reading used on the controls. '?' and [code] entries count, and are judged N.
5. **Judge.** One fresh Fable judge sees only JUDGE_<block>.txt (number TAB value): no key, no ciphertext, no translation. The prompt is frozen here (JUDGE_PROMPT.md, the J6/J7 prompt). Strict share = S / 120.
6. **J** (jstat.py v1.2). J uses the prereg lexicon, lang/lexicons/fr.json.gz (sha256 f41eefdc…366f), with words of 2 or more letters seen 3 or more times, in the lexicon's own early spelling (j→i, v→u; lang/lm.py, scheme 'early').
   - J is computed over the window's letters with a best segmentation by dynamic programming.
   - There are 5,000 shuffles at seed 20261112 and 5,000 at seed 7. In each shuffle the values are permuted among the valued codes, and the frozen decoder re-decodes the same consensus groups.
   - Rank = 1 + the number of shuffles with J ≥ the real J (ties count against).
7. **Gate per block.** A block passes if strict ≥ 78/120 and J ranks 1 at both seeds. Blocks are never pooled. Every result is posted on #1023, pass or fail.

## 4. Files frozen with this departure (SHA256SUMS)

KEY_FR_v1.tsv, dec.py, jstat.py, test_chunker.py, test_build.py, PROMPT_TEMPLATE.txt, JUDGE_PROMPT.md, and the control results (CONTROLS_RESULTS.tsv).

The checks were done with AI tools and no person checked each record by hand.
