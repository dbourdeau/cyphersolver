# gerlach1252, sub-batch P5 (pp.155a-157a, 158-160; scans 0158-0163): second pass v1.0, 4 Dec 2026: 504 of 523 words = 96.37%, passes (7 over); 5 of 6 pages pass

Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). AI session only; no person has checked the signs, the German or the English. Same method as P1-P4 (`/home/claude/gsp/P1/NOTES_P1_pass2.md`, `/home/claude/gsp/P4/NOTES_P4_pass2.md`). **The labels were known to the image reader, so the check is not blind.**

Pages and first pass: all six from `blind/p141-160/C/` (key_v2), the only first pass of these scans. P5 is the second half of "P4 pp.154-160 ... or as the scans fall" (16 scans split 10 + 6). Frozen first-pass files unchanged (md5 in `ref_md5.txt`).

## Result (frozen and stamped)

| Page | Scan | Words | Holes | Read | Share | Need = ceil(0.95 x words) | 95% |
|---|---|---|---|---|---|---|---|
| p.155a | 0158 | 58 | 0 | 58 | 100.0% | ceil(55.10) = 56 | yes, 2 over |
| p.156a | 0159 | 87 | 2 | 85 | 97.7% | ceil(82.65) = 83 | yes, 2 over |
| p.157a | 0160 | 90 | 4 | 86 | 95.6% | ceil(85.50) = 86 | yes, 0 over |
| p.158 | 0161 | 99 | 4 | 95 | 96.0% | ceil(94.05) = 95 | yes, 0 over |
| p.159 | 0162 | 94 | 2 | 92 | 97.9% | ceil(89.30) = 90 | yes, 2 over |
| p.160 | 0163 | 95 | 7 | 88 | 92.6% | ceil(90.25) = 91 | no, 3 short |
| **All** | | **523** | **19** | **504** | **96.37%** | **ceil(496.85) = 497** | **yes, 7 over** |

Arithmetic. Words 58 + 87 + 90 + 99 + 94 + 95 = 523 (= the 523 first-pass words; none dropped). Holes 0 + 2 + 4 + 4 + 2 + 7 = 19. Read 523 - 19 = 504; 504 / 523 = 0.963671 = 96.37%. Need 0.95 x 523 = 496.85, ceil 497; 504 - 497 = 7 over. Independent recount from the body agrees.

Not strict (4 letter-left-out words read): 504 + 4 = 508 / 523 = 97.13%. With the doubtful 'goset' also read: 509 / 523 = 97.32%.

## Sensitivity (`sens_P5_out.txt`)

| Case | Arithmetic | Result |
|---|---|---|
| Not strict | 504 + 4 = 508 / 523 | 97.13%, passes |
| Without the s call (the batch C '^f' sign = S3) | 504 - 21 = 483 / 523 | 92.35%, fails (14 short) |
| Without the 4 words on a moderate call | 504 - 4 = 500 / 523 | 95.60%, passes |
| Without the u call | 504 - 3 = 501 / 523 | 95.79%, passes |

The C judge scored its 'f for long s' (^f) as sense; here all 24 such signs on P5 were looked at and are the flat-topped S3 (s), so the words read as written (waser, giset, laset, das ...). Without that call P5 fails.

## Image check (`IMAGE_CHECK_P5.tsv`, 65 rows = 65 targets)

Targets (before any image): 28 doubt-marked, 45 slip signs (20 E + 1 N + 24 '^f'), 1 unknown; union 65. Classes: doubt-changed 2, doubt-changed-moderate 1, doubt-confirmed 17, doubt-confirmed-moderate 5, doubt-undecided 2, slip-changed 26, slip-changed-moderate 1, slip-confirmed 5, slip-confirmed-moderate 3, slip-undecided 2, unknown-undecided 1 (= 65). 53 token edits on 50 lines: MM > S3 24, 4R > 4U 3, RH > SQ 1 ('daumen'), THE > CC 1 ('zeicnet'), ARW > SIG SEVEN 1 ('werden').

Line-map failure (logged): the large heading of p.157a (L15, 'ingresus') gave two peaks, so L16-L22 were first mapped one line late; fixed before any image call (strips checked).

Undecided (5 holes): 157a.18 'preparirter' (the S-shaped sign), 158.17 'su?set', 159.03 'dasel?' (a sign under the frame rule), 160.07 '?aser' and 160.12 '?m' (signs at the crop edge or under the frame rule; the crops drifted and were not redone again).

## Holes (19)

- Hand's own form (9): 156a.18 erlennen, 157a.05 larttet, 158.11 granauirte, 158.15 unnen, 159.04 kolbes, 160.01 dg, 160.11 gols, 160.20 wid, 160.21 sit.
- Strict, a letter left out (4): 156a.17 zeicnet, 157a.16 ingrsus, 157a.20 mchen, 160.20 ren.
- Doubtful (1): 158.10 goset.
- Undecided (5): above.

9 + 4 + 1 + 5 = 19.

## Pages a higher-resolution capture would help

- p.160 (scan 0163; 3 short): L07 t13 and L12 t21 (signs under or at the frame rule); a second look at the existing scan with better-placed crops may settle them before any new photography.
- p.158 (0161; 0 over): L17 t17. p.157a (0160; 0 over): L18 t10 (the S-shaped sign needs a key ruling).

## Project check tool

`_check_reading.py --file` on the reading text alone (`/tmp/p5_text.md`): 46 sentences, 28 clean, clean share 0.609, hole rate 0.117: "marginal" (READABLE 0.70). First-pass `reading_p141-160.md` (whole file, 30 pages): 266 sentences, 124 clean, 0.466. The pages stay "decoded, not read".

## Files (all in `/home/claude/gsp/P5/`)

`RUN_RECORD.tsv`, `FETCH_LOG.txt`, `config.json`, `ref/` + `ref_md5.txt`, `units_P5.tsv`, `words1_P5.tsv`, `doubts_P5.tsv`, `slips_P5.tsv`, `unknown_P5.tsv`, `targets_P5.tsv`, `calls/`, `CHECK_DRAFT.tsv`, `IMAGE_CHECK_P5.tsv`, `linemap.json`, `linemap_fix.json`, `BLIND_P5_pass2.tsv`, `FREEZE_pass2_P5.txt` + `freeze_pass2/`, `P5_pass2_v31.tsv` (= `P5_pass2_v2.tsv` letters), `P5_v2_firstpass.tsv`, `words_P5.tsv`, `manual_P5.json`, `count_P5_pass2.md`, `reading_P5_pass2_body.md`, `sens_P5_out.txt`, `FREEZE_count_P5.txt` + `freeze_count/`, `reading_P5_pass2.md`, `translation_P5_pass2.md` (19 holes: 14 <..> + 5 ..?), `CROPS_P5.tsv`, `scripts/`.

## Stamps

- `freeze_pass2/stamps/` (P5_pass2_transcription): manifest sha256 86a1cd3be4f3c0e607a8ec8329c5a351c450094b2e444a2de004c4916c1cc6f6 (39 files); RFC 3161 Sectigo 14:56:08, FreeTSA 14:56:09 UTC; OTS submitted.
- `freeze_count/stamps/` (P5_count): baee5c992fd383d50507109c940b7182578c84c2cd4d883072f94873dbc65959 (29 files); 14:56:42 UTC (both); OTS submitted.

## Not done

No blind recheck of the shape calls; three drifted crops left undecided rather than redone; unmarked first-pass words not re-read on the image (157a.20 'mchen', 158.10 'goset', 160.20 'ren' were unmarked by the judge); no person has checked anything; nothing posted, pushed or emailed.
