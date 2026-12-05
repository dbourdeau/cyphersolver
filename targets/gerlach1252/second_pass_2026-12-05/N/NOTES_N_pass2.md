# gerlach1252, batch N (pp.161-170; scans 0164-0173; p.163 has no cipher): second pass v1.0, 4 Dec 2026: 852 of 893 words = 95.41%, passes (3 over); five of nine pages under 95%

Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). AI sessions only; no person has checked the signs, the German or the English. Second pass, same method as batches D, E, F, H and M (`/home/claude/gsp/M/`, `/home/claude/gsp/H/`). The first-pass figures of record (judge strict letters 3672/4081 = 90.0%) are unchanged, and the frozen first-pass `BLIND.tsv` is unchanged (md5 9dc052271cee0df17eac9beeb0241b6d before and after). **The labels were known to the image reader, so the check is not blind.**

**R5.** key_v3.1 = key_v3 minus R2 (`key_v3_1/FREEZE_key_v3_1.txt`); its `key_v3_rules.tsv` lists R1, R3, R4 and R5, and `decode_v3.py` applies R5 (batch N reader only: an FE not before an h sign (C, PLUS) or a k sign (HRT, OAR, ARW) is read r). So **R5 is in key_v3.1**. It is not in the tested set: the fresh-page test drew no N page ("R5 untested", NOTES.md, Second pass; the maintainers' review: "R5 (batch N) was never tested at all and is still in key_v3.1"). Its evidence was built from batch N's own build pages (110 r slips; 159 such FE), so on N it is in-sample. It fires on 157 FE here (156 on signs checked on the image, 1 on an unchecked FE) and carries 126 read words. Without it the batch is 726 / 893 = 81.30% (Sensitivity).

## Result

| Page | Scan | Words | First pass: marked / read | Second pass: holes / read | Share | Need = ceil(0.95 x words) | 95% |
|---|---|---|---|---|---|---|---|
| p.161 | 0164 | 91 | 18 / 73 | 0 / 91 - 0 = 91 | 100.0% | ceil(86.45) = 87 | yes (4 over) |
| p.162 | 0165 | 94 | 25 / 69 | 5 / 94 - 5 = 89 | 94.7% | ceil(89.3) = 90 | no, 1 short |
| p.164 | 0167 | 109 | 31 / 78 | 9 / 109 - 9 = 100 | 91.7% | ceil(103.55) = 104 | no, 4 short |
| p.165 | 0168 | 102 | 18 / 84 | 2 / 102 - 2 = 100 | 98.0% | ceil(96.9) = 97 | yes (3 over) |
| p.166 | 0169 | 113 | 39 / 74 | 7 / 113 - 7 = 106 | 93.8% | ceil(107.35) = 108 | no, 2 short |
| p.167 | 0170 | 98 | 28 / 70 | 5 / 98 - 5 = 93 | 94.9% | ceil(93.1) = 94 | no, 1 short |
| p.168 | 0171 | 98 | 29 / 69 | 4 / 98 - 4 = 94 | 95.9% | ceil(93.1) = 94 | yes (0 over) |
| p.169 | 0172 | 83 | 37 / 46 | 5 / 83 - 5 = 78 | 94.0% | ceil(78.85) = 79 | no, 1 short |
| p.170 | 0173 | 105 | 29 / 76 | 4 / 105 - 4 = 101 | 96.2% | ceil(99.75) = 100 | yes (1 over) |
| **All** | | **893** | **254 / 639 (71.56%)** | **41 / 852** | **95.41%** | **ceil(848.35) = 849** | **yes, 3 over** |

Arithmetic. Words 91 + 94 + 109 + 102 + 113 + 98 + 98 + 83 + 105 = 893 (= the words of the first-pass reading lines, `{...}` clear-script capitals and a lone stop excluded; counted independently from `ref/reading.md`: 893). Holes 0 + 5 + 9 + 2 + 7 + 5 + 4 + 5 + 4 = 41. Read 893 - 41 = 852; per page 91 + 89 + 100 + 100 + 106 + 93 + 94 + 78 + 101 = 852. 852 / 893 = 0.954087 = 95.41%. Need 0.95 x 893 = 848.35, ceil 849; 852 - 849 = 3 over. Four pages pass (161, 165, 168, 170; p.168 with nothing to spare); five do not (162, 164, 166, 167, 169). First pass on its own marks (every footnoted word of the first-pass reading counted as not read: corrected, `[?]` and kept-as-decoded): 18 + 25 + 31 + 18 + 39 + 28 + 29 + 37 + 29 = 254 marked; 893 - 254 = 639; 639 / 893 = 0.715566 = 71.56%. Gain 852 - 639 = 213 words. An independent recount from the reading body gives the same 893 / 41 / 852 / 849, and a rerun from the frozen copies in a scratch folder gives identical files.

Count rule (strict, by cipher words, first-pass word breaks): a word is read only if the key_v3.1 decode of the second-pass transcription gives it. A word the hand writes in another form, a word on a sign undecided on the image, and a word with a letter the hand left out are holes. Checked before the count was frozen (the H lesson): every read word's pass-2 letters equal the word shown, and no read word stands on an undecided sign.

How the count was made. `scripts/words_N.py` (words_M.py adapted to N's reading: lines in code blocks, `[n]` markers, notes giving `decoded *x*` with split marks, `context suggests *x*` as target) ties all 893 reading words to their signs: the decoded forms, in order, equal the judge's letter stream letter for letter across the whole batch (asserted). Two plain words the first pass printed in another form than its own decode are tied by their decoded form and read in the hand's form: 161.14 'driten' (printed 'dritten') and 168.18 'asschen' (printed 'aschen'). `manual_N.json` (each entry with its reason): 30 read-as (each asserted equal to the pass-2 decode), 1 forced hole (R5), 6 strict, 1 hand (a sign outside the target list), 5 blockers. `scripts/make_reading_N.py` writes the count and the reading body. The count was frozen and stamped before this note was written.

Read-as (30). 26 words the first pass left `[?]` or kept as decoded with no usable target, which the pass-2 decode now gives as the word the line wants: 'reuerberir' 161.13; 'nur' 162.02; 'auf' 162.11, 162.13; 'rore' 162.20, 164.15, 166.14, 167.07; 'zigels' 164.03, 164.19; 'dadurch' 164.07; 'feur' 165.07, 166.17, 167.10, 169.06, 169.07, 170.10; 'drein' 165.14; 'uorn' 166.09; 'wider' 166.11; 'lenger' 166.21; 'der' 167.20, 170.12; 'ruret' 167.21; 'euer' 169.03; 'saur' 170.23 (1 + 1 + 2 + 4 + 2 + 1 + 6 + 1 + 1 + 1 + 1 + 2 + 1 + 1 + 1 = 26). 4 more: 'ingresum' 162.08 and 'deselben' 169.19 (single s for ss, as in M), 'linde' 168.06 (the first pass printed 'lind'), 'langck' 166.13 (the hand's ck after g, as 'tagck', 'magck'). 26 + 4 = 30. These rest on the target being chosen after the decode was seen; see Sensitivity.

Sensitivity (each count is of words read in the 852; lists by `scripts/sens_N.py`, output `sens_N_out.txt`; need 849):

| Case | Arithmetic | Result |
|---|---|---|
| Not strict (the 6 words with a letter the hand left out read) | 852 + 6 = 858 / 893 | 96.08% (passes) |
| Without the 126 words resting on key_v3.1 R5 (FE read r) | 852 - 126 = 726 / 893 | 81.30% (fails, 123 short) |
| Without the 72 words resting on the u call (closed 4 = 4U, written 4R or 4L) | 852 - 72 = 780 / 893 | 87.35% (fails, 69 short) |
| Without the u and R5 words together (72 + 126 - 22 in both = 176) | 852 - 176 = 676 / 893 | 75.70% (fails, 173 short) |
| Without the 82 words read on a moderate call | 852 - 82 = 770 / 893 | 86.23% (fails, 79 short) |
| Without the 30 read-as words | 852 - 30 = 822 / 893 | 92.05% (fails, 27 short) |
| Without the read-as and moderate words together (30 + 82 - 21 = 91) | 852 - 91 = 761 / 893 | 85.22% (fails, 88 short) |
| Without the 14 words on the de call (SIG SEVEN, written ARW?) | 852 - 14 = 838 / 893 | 93.84% (fails, 11 short) |
| Without the 11 words on the k call (OAR, written ARW? or OL) | 852 - 11 = 841 / 893 | 94.18% (fails, 8 short) |
| Without the de and k words together (14 + 11 = 25, no overlap) | 852 - 25 = 827 / 893 | 92.61% (fails, 22 short) |
| Without the 5 words on a sign the reader left out (inserted) | 852 - 5 = 847 / 893 | 94.85% (fails, 2 short) |
| Without the 5 words on other label changes (S3 to ST, 4R to TRI, PHI to CC, ARW to OL, OL to SIG) | 852 - 5 = 847 / 893 | 94.85% (fails, 2 short) |
| Without the 4 words on H / HB / HASH / 4L calls | 852 - 4 = 848 / 893 | 94.96% (fails, 1 short) |
| Without the 3 words on the p call (SEVENX) | 852 - 3 = 849 / 893 | 95.07% (passes, 0 over) |
| Without the 2 words on the f call (FL2) | 852 - 2 = 850 / 893 | 95.18% (passes) |
| Without the 2 words on the e call (SEVEN after the 2e-like G) | 852 - 2 = 850 / 893 | 95.18% (passes) |
| Without the 2 words on the l call (open 4L for 4U) | 852 - 2 = 850 / 893 | 95.18% (passes) |
| Without 'erden' 165.17 (EUR removed) | 852 - 1 = 851 / 893 | 95.30% (passes) |

The overlaps (22 in u and R5; 21 in read-as and moderate) are counted from the word lists in `sens_N_out.txt` ("UNION" lines: 176 and 91).

- **R5 (126)**: every read word with an FE read r. The image check saw the EUR body (Kohn's r group: a stem with two bars) with a pale loop on all 157 FE targets kept as FE, so the r rests on the image as well as on the rule; but the label was left FE (as H left MM for R4), so the decode rests on R5. R5's one miss here is 169.21 'calciniret' (an FE not doubt-marked and not a target, read r: 'ralciniret'), a hole.
- **u (72)**: read words resting on a 4R or 4L target that is a closed printed 4 with a straight stem (4U) on the image (75 signs changed: 72 from 4R, 3 from 4L). The kite 4R (pointed lower V) stays r where seen (161.03, 161.14, 164.08, 165.15).
- **moderate (82)** and the lists of the other calls: `sens_N_out.txt`.
- **The batch figure leans on several calls at once**: it passes by 3 words, and any one of R5, u, read-as, de, k, the inserted signs, the other label changes or the H/HB calls taken away puts it under 95%.

Project check tool (`wt-gerlach/docs/_check_reading.py --file`): on `reading_N_pass2.md` as filed, 260 sentences, 51 clean, clean share 0.196, hole rate 0.272 (first-pass `reading.md`: 541, 219, 0.405, 0.346). The backticked line labels and the hole lists count against it. On the reading text alone (labels and hole lists stripped, `/tmp/nchk/body_nolabels.md`): 77 sentences, 35 clean, clean share 0.455, hole rate 0.145: at the checker's MARGINAL floor (0.45), below READABLE (0.70). The pages stay "decoded, not read".

## What was done (RUN_RECORD.tsv has every step, failures included)

1. Fetch: scans 0164-0173 from `https://iiif.wellcomecollection.org/image/b19695561_0NNN.jp2/full/full/0/default.jpg`, plain GET, one at a time, 1 s apart, no retries (scan ids quoted as strings; no octal slip this time). All HTTP 200, 3359-3450 x 5250 px; sha256 and md5 in `FETCH_LOG.txt`. Scans deleted after the pass; hashes kept and rechecked before deletion (10 of 10 equal).
2. Targets, built before any image was opened (`scripts/doubts_slips_N.py`, `scripts/targets_N.py`):
   - all 373 doubt-marked signs (`doubts_N.tsv`; equals the 373 of NOTES.md, Transcription doubts);
   - every sign in a judged slip (`slips_N.tsv`, 409 signs = 263 E + 146 N). N's judge marks per word (`dcein[SESSS]`), a format none of D/E, H or M used, so a new script ties each E and N letter to its sign by position after asserting that the judge letters equal the BLIND lettered units on 204/204 lines and every bracket length equals its word; per-line E and N equal the judge's columns on every line;
   - every `#` unit (`unknown_N.tsv`, 2, p.170 L02; both among the slip signs);
   - no `=?` marks occur.
   373 + 409 - 225 = 557 targets.
3. Line map (`scripts/linemap_N.py`, `scripts/linemap2_N.py`, `linemap.json`): the automatic frame search found a rule on 2 scans only; replaced by the darkest column in fixed windows (inner frame rule, never the page edge). Frame merges: line 1 on 0165 and the last line on 0165 merged with the frame rules (set from strips); the top rule was taken as a line on 0169, 0171, 0173 and the bottom rule on 0164 (dropped); the large-hand heading 169.11 gave two peaks (set as one). Line 1 and the last line of every scan checked against the BLIND tokens: all 18 match; counts equal BLIND on all nine cipher scans.
4. Image check (`IMAGE_CHECK_N.tsv`, 557 rows with the crops each call rests on). Sign crops by `scripts/sign_N.py`, sheets by `scripts/sheet_N.py`, zooms up to 3.5 units wide and 1.4x, reference crops of the same hand for each shape call; calls per page in `calls_*.txt`, expanded by `scripts/draft_N.py`.
   - **Doubt rows (373)**: 6 changed + 46 changed (moderate) + 284 confirmed + 34 confirmed (moderate) + 3 undecided = 373.
   - **Slip-only rows (184)**: 53 changed + 24 changed (moderate) + 98 confirmed + 6 confirmed (moderate) + 3 undecided = 184.
   - **Signs outside the list**: none changed.
   - **Token edits**: 448 = 557 - 104 confirmed slips - 5 undecided left as written. 318 only remove a doubt mark. Label changes (130): 4R to 4U 72, ARW to SIG SEVEN 15, ARW to OAR 11, 4L to 4U 3, SEVEN to SEVENX 3, HB to H 2, ARW to SEVEN 2, H to HASH 2, 4U to 4L 2, and one each of S3 to ST, 4R to TRI, H to HB, FE to EUR, FE to FL2, EUR to FL2, 4U to SEVEN 4L, 4L to SEVEN 4L, PHI to CC, OL to SIG, OL to SEVEN OL, X to SEVEN X, SEVEN to SEVEN H, H to 4L, ARW to OL, OL to OAR, EUR removed, 4R to 4R? (undecided). 72 + 15 + 11 + 3 + 3 + 2 + 2 + 2 + 2 + 18 = 130.
5. `BLIND_N_pass2.tsv` frozen (md5 + sha256 + `date -u` in one command, `FREEZE_pass2_N.txt`, 2026-12-04T14:08:01Z) and stamped before decoding. The first-pass rows were decoded only after this freeze.
6. Decode with the frozen key_v3.1 (`decode_v3.py` checks its md5): R5 fires on 157 FE; no other rule fires.
7. Reading and count. The count was frozen and stamped (2026-12-04T14:11:05Z) before this note, the reading, the translation and the crop list were written.

## Shape calls in this hand

- FE? (the reader's note "EUR body with a tall light-ink ascender loop", 159 doubt-marked + 1): the euro-like r sign with a pale loop above, on every page. The true fe ligature (a tall f joined to an e) occurs at 170.01 before C. Two FE?/EUR? were the F-like FL2 (stem with two bars), f: 'auf' 162.11 and 162.13, as 161.05 'luft' and 162.19 'auf'.
- u = a closed printed 4: a small closed triangle upper left, bar to the right, straight stem (4U). r = the kite 4 whose lower V ends in a point (4R). l = the open 4 whose short top stroke does not close on the stem (4L).
- de = an o with a tail rising steeply (SIG) and a separate 7 (SEVEN); the reader wrote ARW? (15). g (ARW) = an o joined by a level bar to a flat-topped 7. Where the hand writes the 2e-like G the o is the G's loop and the 7 after it is e (166.21 'lenger', 170.08 'fugen').
- k = an o with an arm rising to a peak and turning down (OAR); written ARW? (11) or OL (1).
- p = a 7 with a short bar across the stem at mid height (SEVENX): 165.08, 166.12, 169.11.
- n = two upright posts with one bar, the left post rising above it (H); s = HB, a tall middle stem through a bar on three legs; m = HASH (169.02, 169.08 written H?).
- Signs the reader left out (inserted, 5): a 7 after ARW in 'zigels' (164.03, 164.19), a 7 in 'stopfel' 166.10 and 'ofen' 167.12, an H at the ruling in 'einen' 168.21. One sign removed: the EUR of 'erdren' 165.17 is the SIG's tail.
- Undecided (6 signs): 164 L06 t25 (q-like loop), 167 L22 t0 (4 over another stroke), 168 L10 t8 (ARW or SIG SEVEN), 169 L05 t12 (THE or DOT under a blot), 170 L02 t9 and t11 (the two `#`: a small z with a flat base; an e-shaped loop with a tail).

## Holes (41) and what blocks each

The hand's own form, seen on the image (28). Blocker: not-attempted. No image can change these; a reviewer's ruling on the hand's spelling could:
- p.162: 162.05 [?] 'werg'; 162.19 'lelet' (open 4L, moderate); 162.20 'oler' (OL, moderate); 162.21 [?] 'dor'; 162.23 'lleinen' (OL, moderate).
- p.164: 164.01 'sanen'; 164.03 'acch' (CC, not PHI); 164.05 [?] 'gck'; 164.07 [?] 'bret'; 164.07 'ofen' (target 'ofes' kept as decoded, no context target); 164.16 'hineoin'; 164.20 'iederm' (moderate); 164.23 'uerschmiuet' (4U, moderate).
- p.166: 166.04 'drnne'; 166.06 'hineinnen'; 166.11 'deuchte'; 166.19 'aueoren'; 166.19 'alnewege'.
- p.167: 167.13 'silbgr' (moderate); 167.14 'schwewel'; 167.21 'ten'.
- p.168: 168.08 'ne'; 168.09 'lbern' (the hand's split 'si. / lbern').
- p.169: 169.08 'serarf'; 169.09 'dancget' (ARW, moderate); 169.22 [?] 'walgnbrcgisch'.
- p.170: 170.09 'distillaret'; 170.16 'ogn'.

Not checked (1): 166.13 'geharen': the judge marked the a, so the 4R that gives r was not a target and was not looked at. Blocker: not-attempted (a sign outside the target list).

Strict rule, a letter the hand left out (6). Blocker: not-attempted (a rule, not a reading problem): 165.13 [?] 'kugl', 165.15 [?] 'reurberiren', 166.20 'zulegn', 167.10 'regiren', 168.01 'wedaschen', 170.09 'uemachet'.

Key rule (1): 169.21 'calciniret': R5 reads its FE as r ('ralciniret'). Blocker: not-attempted (the frozen key; never changed).

On a sign undecided on the image (5). Blocker: illegible at the IIIF ceiling; a higher-resolution capture could settle it: 164.06 [?] 'zirgeuhs' (164 L06 t25); 167.21 'darrch' (167 L22 t0; not 'durch' in any case); 168.10 'schegwaser' (168 L10 t8; the i of 'scheid' is not written in any case); 169.05 'erstlbch' (169 L05 t12; DOT would give 'erstlich'); 170.02 [?] 'ub#r#ogen' (170 L02 t9, t11; SEVEN and EPS would give 'uberzogen').

28 + 1 + 6 + 1 + 5 = 41.

Needs-physical-access: none. Too-short: none.

## Pages a higher-resolution capture would help

The Wellcome IIIF service does not serve MS.309 above its native size (batch K, `K/IIIF_CEILING_K.md`), so a better capture means new photography.

- **p.169 (scan 0172; 78/83, need 79, 1 short)**: line 5, sign 12 (169.05, the blotted oval: DOT gives 'erstlich' and the page passes); line 9, sign 15 ('dancget': ARW or OAR).
- **p.167 (scan 0170; 93/98, need 94, 1 short)**: line 22, sign 0 (the overwritten 4); line 13, sign 24 ('silbgr'); line 14, sign 20 ('schwewel').
- **p.162 (scan 0165; 89/94, need 90, 1 short)**: line 19, sign 7 ('lelet': open 4 or g); line 20, sign 16 ('oler': OL or SIG); line 23, sign 13 ('lleinen': OL or OAR).
- **p.166 (scan 0169; 106/113, need 108, 2 short)**: line 4, sign 2 ('drnne'); line 13, sign 17 (the 4R of 'geharen', not checked here); line 11, sign 10 ('deuchte').
- **p.164 (scan 0167; 100/109, need 104, 4 short)**: line 6, sign 25 (undecided); line 3, sign 10 ('acch': CC or PHI); line 16, sign 18 (blotted 9 of 'hineoin'); line 20, sign 4 ('iederm'); line 23, sign 21 ('uerschmiuet').
- **p.168 (scan 0171; 94/98, need 94, 0 over)**: line 10, sign 8 (undecided).
- **p.170 (scan 0173; 101/105, need 100)**: line 2, signs 9 and 11 (the two `#`).

## Files (all in `/home/claude/gsp/N/`)

- `RUN_RECORD.tsv` (every step, failures included); `FETCH_LOG.txt` (sha256 and md5 of the 10 scans).
- `doubts_N.tsv` (373), `slips_N.tsv` (409 signs: 263 E + 146 N), `unknown_N.tsv` (2 `#`), `targets_N.tsv` (557), `calls_FE.txt` and `calls_161.txt` .. `calls_170.txt` (the calls as made), `CHECK_DRAFT.tsv` (working rows by token index), `IMAGE_CHECK_N.tsv` (557 rows, the IMAGE_CHECK_M format).
- `BLIND_N_pass2.tsv`, `FREEZE_pass2_N.txt`, `freeze_pass2/` (frozen copies and `stamps/`).
- Decodes: `N_pass2_v31.tsv` (pass 2) and `N_pass2_v2.tsv` (key_v2); `N_v2.tsv` and `N_v31_firstpass_raw.tsv` (first-pass rows, decoded after the freeze).
- Count: `words_N.tsv`, `manual_N.json`, `count_N_pass2.md`, `reading_N_pass2_body.md`, `sens_N_out.txt`; frozen as `FREEZE_count_N.txt` and `freeze_count/` (frozen copies and `stamps/`).
- `reading_N_pass2.md` (German, holes marked; header + frozen body, body identical to the frozen copy) and `translation_N_pass2.md` (English, 41 holes marked, the first pass's modern glosses taken out).
- `CROPS_N.tsv` (734 image files by sha256, bytes, scan and IIIF region; the image files and scans were deleted).
- `scripts/` (`doubts_slips_N.py`, `targets_N.py`, `linemap_N.py`, `linemap2_N.py`, `sign_N.py`, `sheet_N.py`, `strip_N.py`, `draft_N.py`, `apply_N.py`, `words_N.py`, `make_reading_N.py`, `sens_N.py`, helpers from M).
- `linemap.json`, `linemap_auto.json`, `linemap_auto2.json`; `ref/` (read-only copies of the first-pass files, md5 in `ref_md5.txt`); `key_v3_1/` (frozen copy, md5 equal to its freeze).

## Stamps

- `freeze_pass2/stamps/` (label N2_pass2_transcription): manifest sha256 86d616886208769ae485ae16c846e832c3a82d828aca7cc457a09715617a052d (53 files). RFC 3161 Sectigo 2026-12-04 14:08:01 and FreeTSA 14:08:02 UTC; OpenTimestamps submitted (pending).
- `freeze_count/stamps/` (label N2_count): manifest sha256 7405cf9ef4c6c448bb01fcddb2a267885f787f1b48893a0582173f472081e3e6 (11 files). RFC 3161 Sectigo 2026-12-04 14:11:05 and FreeTSA 14:11:06 UTC; OpenTimestamps submitted (pending).

## Not done

- **No test of R5.** It carries 126 read words and was built on this batch. A fresh test needs N-type FE signs on pages outside N, or a blind relabelling of the FE signs on the images.
- **No blind recheck of the shape calls.** The u call (72 words), the de call (14) and the k call (11) each put the batch under 95% if taken away.
- **Read-as targets were chosen after the decode was seen** (30 words). Without them the batch is 92.05%.
- **Not searched**: unmarked first-pass words with a letter left out that the judge let stand.
- **No reviewer**: no person has checked any of it; the class of pp.161-170 stays "decoded, not read" until the maintainers record a reading_review.
- Nothing was posted, pushed or emailed.
- **Hand-typed times**: two RUN_RECORD rows were written after the fact ("recorded after the fact"); every time is from the shell clock.
