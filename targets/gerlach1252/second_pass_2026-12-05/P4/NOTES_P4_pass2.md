# gerlach1252, sub-batch P4 (pp.154, 155, 157, 148a-154a; scans 0147, 0148, 0150-0157): second pass v1.0, 4 Dec 2026: 864 of 890 words = 97.08%, passes (18 over); 8 of 10 pages pass

Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). AI session only; no person has checked the signs, the German or the English. Same method as P1-P3 (`/home/claude/gsp/P1/NOTES_P1_pass2.md`). **The labels were known to the image reader, so the check is not blind.**

Pages and first passes (one per page; no overlap): pp.154, 155 (scans 0147, 0148), p.157 (scan 0150; batch B wrote '157a', MAPPING.tsv gives p.157, relabelled in `ref/BLIND_P4_pass1.tsv` only), pp.148a, 149a, 150a (scans 0151-0153) from `blind/p141-160/B/`; pp.151a-154a (scans 0154-0157) from `blind/p141-160/C/`. Scan 0149 (p.156) has no first pass (left out of batch B; its opening is in the 11 Nov reading) and is not in this pass. The sub-batch was cut "as the scans fall": the 16 scans of pp.154-160 were split into P4 (10 scans) and P5 (6 scans: 155a-157a, 158-160). Frozen first-pass files unchanged (md5 in `ref_md5.txt`).

## Result (frozen and stamped)

| Page | Scan | Words | Holes | Read | Share | Need = ceil(0.95 x words) | 95% |
|---|---|---|---|---|---|---|---|
| p.154 | 0147 | 108 | 1 | 107 | 99.1% | ceil(102.60) = 103 | yes, 4 over |
| p.155 | 0148 | 101 | 2 | 99 | 98.0% | ceil(95.95) = 96 | yes, 3 over |
| p.157 | 0150 | 70 | 2 | 68 | 97.1% | ceil(66.50) = 67 | yes, 1 over |
| p.148a | 0151 | 98 | 6 | 92 | 93.9% | ceil(93.10) = 94 | no, 2 short |
| p.149a | 0152 | 96 | 0 | 96 | 100.0% | ceil(91.20) = 92 | yes, 4 over |
| p.150a | 0153 | 98 | 4 | 94 | 95.9% | ceil(93.10) = 94 | yes, 0 over |
| p.151a | 0154 | 85 | 2 | 83 | 97.6% | ceil(80.75) = 81 | yes, 2 over |
| p.152a | 0155 | 101 | 4 | 97 | 96.0% | ceil(95.95) = 96 | yes, 1 over |
| p.153a | 0156 | 82 | 2 | 80 | 97.6% | ceil(77.90) = 78 | yes, 2 over |
| p.154a | 0157 | 51 | 3 | 48 | 94.1% | ceil(48.45) = 49 | no, 1 short |
| **All** | | **890** | **26** | **864** | **97.08%** | **ceil(845.50) = 846** | **yes, 18 over** |

Arithmetic. Words 108 + 101 + 70 + 98 + 96 + 98 + 85 + 101 + 82 + 51 = 890 (904 first-pass words less 14 not words: 154.01 'dern', the second half of P3's 153.22 'an-dern', and 13 second halves of words cut at line ends, each counted once at its first half). Holes 1 + 2 + 2 + 6 + 0 + 4 + 2 + 4 + 2 + 3 = 26. Read 890 - 26 = 864; 864 / 890 = 0.970787 = 97.08%. Need 0.95 x 890 = 845.5, ceil 846; 864 - 846 = 18 over. Independent recount from the body agrees.

Not strict (3 letter-left-out words read): 864 + 3 = 867 / 890 = 97.42%.

Word breaks: batch B's judge marks no run-ons and batch C's only some; halves cut at a line end without '=' were joined by sense before the freeze (154.06-07 zu-uol, 154.07-08 t-eil, 154.15-16, 154.18-19, 154.23-24, 155.02-03, 155.12-13, 155.17-18, 155.20-21, 157.16-17, 148a.04-05, 148a.18-19, 149a.08-09). Spelling rules as in P3: doubled consonants read (157.13 filttz, 157.17 gemolett, 149a.06 salttz, 152a.23 teill, 153a.10 moll, 153a.14 christall); single for double read (152a.13 ales); doubled vowel a hole (152a.21 wiider); MHG 'sin' (154.05) read; 'uleis' (154a.14, 154a.15) held a hand form as in batch M.

## Sensitivity (against the 864 read words; `sens_P4_out.txt`)

| Case | Arithmetic | Result |
|---|---|---|
| Not strict | 864 + 3 = 867 / 890 | 97.42%, passes |
| Without the s call (S3 for MM, incl. batch C's '^f') | 864 - 20 = 844 / 890 | 94.83%, fails (2 short) |
| Without the u call (4U for 4R/4L) | 864 - 18 = 846 / 890 | 95.06%, passes (0 over) |
| Without the 14 words on a moderate call | 864 - 14 = 850 / 890 | 95.51%, passes |
| Without the x call (4X, 'borax', 'bixe') | 864 - 2 = 862 / 890 | 96.85%, passes |
| Without the 6 doubled-consonant reads | 864 - 6 = 858 / 890 | 96.40%, passes |
| Without the 12 sense-joined halves read | 864 - 12 = 852 / 890 | 95.73%, passes |

## Image check (`IMAGE_CHECK_P4.tsv`, 112 rows = 112 targets)

Targets (before any image): 46 doubt-marked, 85 slip signs (69 E + 10 N + 6 batch C '^f' long-s letters, scored S by that judge but taken here as the known class 'f for long s'), 6 unknown units; union 112. Classes: doubt-changed 3, doubt-changed-moderate 7, doubt-confirmed 25, doubt-confirmed-moderate 7, doubt-undecided 3, slip-changed 37, slip-changed-moderate 4, slip-confirmed 18, slip-confirmed-moderate 1, slip-undecided 1, unknown-changed 2, unknown-changed-moderate 1, unknown-undecided 3 (= 112). 87 token edits on 85 lines: MM > S3 18 (the C reader's 'f for long s' is the flat-topped S3), 4R > 4U 17, # > 4X 2 ('borax' 155.14, 'bixe' 150a.20), SEVEN removed 2 and ST removed 1 (signs the reader doubled or that are not on the page), RH > SQ 2, ST > 4C 1 (153a.05 'sublimiret', the curled 4 of Kohn's l), 4U > 4R 1, 4L > 4U 1, 4U > 4L 1, NINE > EIGHT 1, SIG > SIX 1, others 5.

Undecided (7 holes): 157.12 'filtriret', 148a.20 'saltz' and 150a.03 'distillirten' (the S-shaped sign; at 148a.20 it stands for a, not i), 148a.08 'gr' (one ARW or SIG + SEVEN), 148a.12 (a 9 with a long tail before 'saltz'), 148a.19 'distilliret' and 150a.20 '?s' (ink blots).

## Holes (26) and what blocks each

- Hand's own form (16): 154.06 zuuol, 155.09 machzen, 155.17 ee, 148a.04 kon(ben), 148a.20 codguliret, 150a.17 phiuosophorum, 150a.19 huutzern, 151a.20 lolbelein, 152a.09 souis, 152a.12 sebten, 152a.17 mat, 152a.21 wiider, 153a.09 tzwantzigik, 154a.01 pultzern, 154a.14 uleis, 154a.15 uleis.
- Strict, a letter left out (3): 157.16 distillir, 151a.19 renes, 153a.20 greiniget.
- Undecided (7): above.

16 + 3 + 7 = 26.

## Pages a higher-resolution capture would help

- p.148a (scan 0151; 2 short): L08 t21 (ARW or SIG + SEVEN), L12 t7 (the tailed 9), L19 t20 (blot), L20 t17 (S-shaped sign) and L20 t24 (SIG/SIX at the frame rule).
- p.154a (0157; 1 short): none undecided; the holes are the hand's forms.
- p.150a (0153; 0 over): L20 t20 (blot).

## Project check tool

`_check_reading.py --file` on the reading text alone (`/tmp/p4_text.md`): 79 sentences, 53 clean, clean share 0.671, hole rate 0.102: "marginal" (READABLE 0.70). The pages stay "decoded, not read".

## Files (all in `/home/claude/gsp/P4/`)

`RUN_RECORD.tsv`, `FETCH_LOG.txt`, `config.json`, `ref/` + `ref_md5.txt`, `units_P4.tsv`, `words1_P4.tsv`, `doubts_P4.tsv`, `slips_P4.tsv`, `unknown_P4.tsv`, `targets_P4.tsv`, `calls/`, `CHECK_DRAFT.tsv`, `IMAGE_CHECK_P4.tsv`, `linemap.json`, `BLIND_P4_pass2.tsv`, `FREEZE_pass2_P4.txt` + `freeze_pass2/`, `P4_pass2_v31.tsv` (= `P4_pass2_v2.tsv` letters), `P4_v2_firstpass.tsv`, `words_P4.tsv`, `manual_P4.json`, `count_P4_pass2.md`, `reading_P4_pass2_body.md`, `sens_P4_out.txt`, `FREEZE_count_P4.txt` + `freeze_count/`, `reading_P4_pass2.md`, `translation_P4_pass2.md` (26 holes: 19 <..> + 7 ..?), `CROPS_P4.tsv`, `scripts/` (parse_P.py v3 with the '^f' class; setup_ref.py skipping batch C's TOTAL rows).

## Stamps

- `freeze_pass2/stamps/` (P4_pass2_transcription): manifest sha256 5e3a59c75688291daa82b26b0b9c2ef36f6d472b7a14ee6beb7f91ae88e0331e (42 files); RFC 3161 Sectigo and FreeTSA 14:51:25 UTC; OTS submitted.
- `freeze_count/stamps/` (P4_count): 22c7d127697f13051e9f5477f5808d482f387e035efab21f5a693dd0dd406a1c (29 files); 14:52:29 UTC (both); OTS submitted.

## Not done

No blind recheck of the shape calls; unmarked first-pass words not re-read on the image (an S-shaped sign at 151a.12 'weisen', written EIGHT by the reader and not a target, was read as i); no person has checked anything; nothing posted, pushed or emailed.
