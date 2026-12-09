# gerlach1252, sub-batch P1 (pp.124-133; scans 0117-0126): second pass v1.1, 4 Dec 2026: 918 of 959 words = 95.72%, passes (6 over); 5 of 10 pages pass

Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). AI session only; no person has checked the signs, the German or the English. Second pass, same method as batches D-N (`/home/claude/gsp/M/`, `/home/claude/gsp/H/`), with the lessons of `gsp/AUDIT/AUDIT_PASS2_v1.0_4Dec2026.md`. **The labels were known to the image reader, so the check is not blind.**

Source of the first pass: `blind/p124-137/` (16 Nov 2026), the only first pass of these pages. It was decoded once with `key.tsv` (v1). key_v2 only adds OAR and 4C, and neither label occurs in these rows, so the key_v2 letters equal the first-pass letters (asserted line by line by `scripts/parse_P.py`). The first-pass figure of record (judge strict letters, pp.124-137: 5,667 / 6,097 = 92.9%) and the frozen `BLIND_all.tsv` (md5 8a97b458bd8c9d918f52cc5f87066ab8, sha256 33ed44b7...4af1 = `FREEZE_blind_b.txt`) are unchanged. No other first pass covers pp.124-133, so there was no overlap to resolve here.

## Result (count v1.1, frozen and stamped)

| Page | Scan | Words | Holes | Read | Share | Need = ceil(0.95 x words) | 95% |
|---|---|---|---|---|---|---|---|
| p.124 | 0117 | 70 | 5 | 65 | 92.9% | ceil(66.50) = 67 | no, 2 short |
| p.125 | 0118 | 106 | 3 | 103 | 97.2% | ceil(100.70) = 101 | yes, 2 over |
| p.126 | 0119 | 114 | 6 | 108 | 94.7% | ceil(108.30) = 109 | no, 1 short |
| p.127 | 0120 | 114 | 7 | 107 | 93.9% | ceil(108.30) = 109 | no, 2 short |
| p.128 | 0121 | 115 | 8 | 107 | 93.0% | ceil(109.25) = 110 | no, 3 short |
| p.129 | 0122 | 19 | 0 | 19 | 100.0% | ceil(18.05) = 19 | yes, 0 over |
| p.130 | 0123 | 100 | 1 | 99 | 99.0% | ceil(95.00) = 95 | yes, 4 over |
| p.131 | 0124 | 104 | 6 | 98 | 94.2% | ceil(98.80) = 99 | no, 1 short |
| p.132 | 0125 | 105 | 3 | 102 | 97.1% | ceil(99.75) = 100 | yes, 2 over |
| p.133 | 0126 | 112 | 2 | 110 | 98.2% | ceil(106.40) = 107 | yes, 3 over |
| **All** | | **959** | **41** | **918** | **95.72%** | **ceil(911.05) = 912** | **yes, 6 over** |

Arithmetic. Words 70 + 106 + 114 + 114 + 115 + 19 + 100 + 104 + 105 + 112 = 959 (960 first-pass words less 1 that is not a word: 133.08, a line filler). Holes 5 + 3 + 6 + 7 + 8 + 0 + 1 + 6 + 3 + 2 = 41. Read 959 - 41 = 918. 918 / 959 = 0.957247 = 95.72%. Need 0.95 x 959 = 911.05, ceil 912; 918 - 912 = 6 over. An independent recount from the reading body gives 959 / 41 / 918 / 912.

Not strict (the 7 words with a letter the hand left out read): 918 + 7 = 925 / 959 = 96.45%. With the 6 doubtful forms also read: 925 + 6 = 931 / 959 = 97.08%.

**v1.0 and v1.1.** The count was first frozen and stamped as v1.0: 921 / 959 = 96.04% (`freeze_count/`, 14:22:58Z). Reading the body through as sentences for the translation, three read words did not fit the sense: 130.04 'bret' (= breit, a letter left out; the word Brett does not fit 'tief und tzwo kleine spannen bret'), 131.08 'deuchte' (the sense is 'dichte'), 125.17 'asches'. They were made holes in v1.1 (`manual_P1.json`, reasons in the file), frozen and stamped (`freeze_count_v1_1/`, 14:24:05Z). v1.0 is kept as made. **v1.1 is the figure of this sub-batch.** Lesson applied to P2-P5: read the body through as sentences before the count freeze.

Count rule (strict, by cipher words = first-pass judge words): a word is read only if the key_v3.1 decode of the pass-2 transcription gives it as a real word of the text. A word the hand writes in another form, a word with a letter the hand left out, a doubtful form, a word on a sign undecided on the image and a word with an unknown sign are holes. Every distinct read form was looked at before the freeze; every marked word left unchanged and every line-start call (12 rows) was checked against its joined word; there are no catchwords on these pages.

## Sensitivity (each against the 918 read words; lists in `sens_P1_out.txt`)

| Case | Arithmetic | Result |
|---|---|---|
| Not strict (7 letter-left-out words read) | 918 + 7 = 925 / 959 | 96.45%, passes |
| Without the 75 words read on a moderate call | 918 - 75 = 843 / 959 | 87.90%, fails (69 short) |
| Without the u call (closed printed 4 = 4U, written 4L 129 words or 4R 27) | 918 - 156 = 762 / 959 | 79.46%, fails (150 short) |
| Without the k call (OAR for ARW 24, OL 2) | 918 - 26 = 892 / 959 | 93.01%, fails (20 short) |
| Without the de call (SIG + SEVEN for one ARW) | 918 - 23 = 895 / 959 | 93.33%, fails (17 short) |
| Without the i call (round DOT with a bar stub for THE) | 918 - 9 = 909 / 959 | 94.79%, fails (3 short) |
| Without the s call (flat-topped S3 for MM) | 918 - 8 = 910 / 959 | 94.89%, fails (2 short) |
| Without the p calls (SEVENX/SEVEN either way) | 918 - 4 = 914 / 959 | 95.31%, passes |
| Without HASH > H (H with a lead-in stroke) | 918 - 4 = 914 / 959 | 95.31%, passes |

The u call is the diagnosis of `key_v2/EVIDENCE.md` (the later hand's u is Kohn's closed printed 4); here it was seen sign by sign on the full-size images. The batch passes only if the u, k, de, i and s calls all stand.

## Image check (`IMAGE_CHECK_P1.tsv`, 340 rows = 340 targets, built before any image was opened)

Targets: 106 doubt-marked signs (incl. one `=?`), 287 signs under a judge E or N letter (277 E + 10 N), 7 unknown units; union 340 (`targets_P1.tsv`). Classes: doubt-changed 30, doubt-changed-moderate 19, doubt-confirmed 31, doubt-confirmed-moderate 22, doubt-undecided 3, slip-changed 162, slip-changed-moderate 42, slip-confirmed 18, slip-confirmed-moderate 4, slip-undecided 2, unknown-changed-moderate 3, unknown-undecided 4 (30 + 19 + 31 + 22 + 3 + 162 + 42 + 18 + 4 + 2 + 3 + 4 = 340). 310 token edits on 179 lines. No sign outside the list changed.

Shape calls of this hand (label changes): 4L > 4U 141 and 4R > 4U 27 (closed printed 4, straight stem, flat foot; the kite 4R has a lower V, as 'werme' 124.01, 'proces' 124.09); ARW > OAR 27 (o with a stroke rising to a point, k) and ARW > SIG SEVEN 23 (o with a steep tail and a separate 7, 'de'); THE > DOT 9 (a round circle with a bar stub, i; this hand's THE is a tall pointed oval with a full bar: 'gebrauchen' 125.07, 'alsbalde' 125.21, 'balde' 126.07, 'bis' 126.19); MM > S3 8 (angular three legs under a flat overhanging top, s; the rounded cursive MM stays f, 131.04 'kefel'); HASH > H 4 (H with a long lead-in stroke drawn through the frame rule); # > RH 2 and SQ > RH 1 (slanted rhombus with a bar, w: 'wen', 'warmen'); and 18 single changes.

**A sign not in the key**: an S-shaped sign (like a printed S) stands where i is wanted four times: 124.19 'sublim?ren', 126.13 '?st', 126.15 'w?der', 127.12 'm?t'. It is not on the label sheet and not in key_v3.1 as frozen, so the four words are holes. It is a candidate for a later key table (Kohn's i group), not for this pass.

Undecided (9 holes): 124.15 'armoniack' (4U or 4R), the four S-shaped signs, 127.07 'itzunt' (a TRI+ZX-like ligature), 127.20 'darnach' (SIX or SIG), 131.03 'starckes' (4R or 4U), 133.16 'uiola' (SIG or SIX at the frame rule).

## Holes (41) and what blocks each

- Hand's own form (19; not-attempted: no image can change them, a reviewer's ruling on the hand could): 124.15 salhtz, 126.10 spiratus, 126.21 zusdmen, 126.24 anleine, 127.15 efundt (pfundt), 127.15 seiritus (the line-start sign is a plain 7), 127.19 tautarum, 128.02 gllet, 128.02 zuuur, 128.03 llein, 128.24 lonnet, 128.25 pfeder, 131.02 clden, 131.04 kefel, 131.22 fds, 132.07 hacfen, 132.19 min; and two on signs that were not targets, **image check owed**: 128.09 'alch' (auch) and 131.01 'darmen' (daumen).
- Strict, a letter the hand left out (7): 124.10 mercuro, 124.13 nich, 125.12 steckesten, 128.08 nr, 128.11 sic, 130.04 bret (v1.1), 133.21 uorrictet.
- Doubtful forms held as holes (6): 125.05 luckersten, 126.01 stuntan, 127.25 acuirens, 132.13 deichte, 125.17 asches (v1.1), 131.08 deuchte (v1.1).
- Undecided on the image (9): listed above; illegible at the IIIF ceiling or a sign not in the key.

19 + 7 + 6 + 9 = 41.

## Pages a higher-resolution capture would help (scan, line, sign)

- p.124 (0117; 2 short): L15 t1 (4U/4R in 'armoniack').
- p.126 (0119; 1 short): none undecided by shape alone (the S-shaped signs L13 t0, L15 t21 need a key ruling, not a better image).
- p.127 (0120; 2 short): L07 t13 (the ligature in 'itzunt'), L20 t26 (SIX/SIG in 'darnach'), L16 t0 (is there a faint mid bar on the 7 of 's-piritus'?).
- p.131 (0124; 1 short): L03 t16 (4R/4U), L01 'dar-|men' 4R and L22 t22 SIG.
- p.133 (0126): L16 t24 (SIG/SIX against the frame rule).

The Wellcome IIIF service serves these scans at their native size only (3238-3414 x 5250 px; batch K, `K/IIIF_CEILING_K.md`), so a better capture means new photography.

## Project check tool

`wt-gerlach/docs/_check_reading.py --file` on the reading text alone (labels and hole lists stripped, `/tmp/p1_text.md`): 80 sentences, 48 clean, clean share 0.600, hole rate 0.114: "marginal" (READABLE 0.70, MARGINAL 0.45). First-pass `reading_p124-137.md` (14 pages): 180 sentences, 43 clean, 0.239. The pages stay "decoded, not read" by the checker.

## Files (all in `/home/claude/gsp/P1/`)

- `RUN_RECORD.tsv` (every step, failures included), `FETCH_LOG.txt` (sha256 and md5 of the 10 scans), `config.json`, `ref/` (read-only first-pass copies; md5 in `ref_md5.txt`), `ref/BLIND_P1_pass1.tsv`, `ref/judge_P1.tsv`.
- `units_P1.tsv`, `words1_P1.tsv`, `doubts_P1.tsv`, `slips_P1.tsv`, `unknown_P1.tsv`, `targets_P1.tsv`; `calls/<page>.txt`, `CHECK_DRAFT.tsv`, `IMAGE_CHECK_P1.tsv`; `linemap.json`, `linemap_fix.json`.
- `BLIND_P1_pass2.tsv`, `FREEZE_pass2_P1.txt`, `freeze_pass2/` (copies and `stamps/`).
- `P1_pass2_v31.tsv` (= `P1_pass2_v2.tsv` letters), `P1_v2_firstpass.tsv`; `words_P1.tsv`, `manual_P1.json`, `count_P1_pass2.md`, `reading_P1_pass2_body.md`, `sens_P1_out.txt`; `FREEZE_count_P1.txt` + `freeze_count/` (v1.0), `FREEZE_count_P1_v1_1.txt` + `freeze_count_v1_1/` (v1.1); `count_P1_pass2_v1_0.md`, `reading_P1_pass2_body_v1_0.md`.
- `reading_P1_pass2.md`, `translation_P1_pass2.md` (41 holes kept: 32 <..> + 9 ..?), `CROPS_P1.tsv`.
- `scripts/` (setup_ref, parse_P, targets_P, fetch_P.sh, linemap_P, strip_P, sign_P, sheet_P, add_calls, apply_P, words_P, make_reading_P, sens_P).

## Stamps

- `freeze_pass2/stamps/` (P1_pass2_transcription): manifest sha256 e08f3393fd62826c2e162df23f0f3fc278a45708405c58fe014557390982a629 (39 files); RFC 3161 Sectigo 14:20:10, FreeTSA 14:20:11 UTC; OTS submitted.
- `freeze_count/stamps/` (P1_count, v1.0): a5aab5722f1cce068167e3b562d81d921b4fc6168e34cb16fb87e12cc7aabcbe (28 files); 14:22:58 / 14:22:59 UTC; OTS submitted.
- `freeze_count_v1_1/stamps/` (P1_count_v1_1): 326e47b5766040d6da0ce4666d31cac28c5888bd7df55b970bd3639205e3b5ec; 14:24:05 UTC (both); OTS submitted.

## Not done

- No blind recheck of the shape calls; the u call carries 156 words.
- Two holes rest on signs that were not targets (128.09, 131.01); not opened.
- Unmarked first-pass words whose signs were not targets were not re-read on the image.
- No person has checked anything. Nothing was posted, pushed or emailed.
