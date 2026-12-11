# gerlach1252, sub-batch P2 (pp.134-143; scans 0127-0136): second pass v1.0, 4 Dec 2026: 963 of 992 words = 97.08%, passes (20 over); 9 of 10 pages pass

Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). AI session only; no person has checked the signs, the German or the English. Same method as P1 (`/home/claude/gsp/P1/NOTES_P1_pass2.md`) and batches D-N. **The labels were known to the image reader, so the check is not blind.**

First passes used (each page has only one; no page of P2 lies in two batches, so there was no overlap to resolve):
- pp.134-137 (scans 0127-0130): `blind/p124-137/` (key.tsv v1 decode; key_v2 letters equal, asserted).
- pp.138-140 (scans 0131-0133): `blind/p138-150/` (key_v2). Its judge marked slips by count only; `manual_p138.json` ties its 54 E and 11 N letters to signs from the words its JUDGE_NOTES.txt lists, before any image (per-page E and N equal the judge's; one wrong tie, 139 L20, was found by a script check and fixed before p.139 was viewed).
- pp.141-143 (scans 0134-0136): `blind/p141-160/A/` (key_v2).
The frozen first-pass files are unchanged (md5 in `ref_md5.txt`).

## Result (frozen and stamped)

| Page | Scan | Words | Holes | Read | Share | Need = ceil(0.95 x words) | 95% |
|---|---|---|---|---|---|---|---|
| p.134 | 0127 | 106 | 3 | 103 | 97.2% | ceil(100.70) = 101 | yes, 2 over |
| p.135 | 0128 | 96 | 3 | 93 | 96.9% | ceil(91.20) = 92 | yes, 1 over |
| p.136 | 0129 | 101 | 2 | 99 | 98.0% | ceil(95.95) = 96 | yes, 3 over |
| p.137 | 0130 | 93 | 2 | 91 | 97.8% | ceil(88.35) = 89 | yes, 2 over |
| p.138 | 0131 | 103 | 6 | 97 | 94.2% | ceil(97.85) = 98 | no, 1 short |
| p.139 | 0132 | 82 | 4 | 78 | 95.1% | ceil(77.90) = 78 | yes, 0 over |
| p.140 | 0133 | 98 | 2 | 96 | 98.0% | ceil(93.10) = 94 | yes, 2 over |
| p.141 | 0134 | 105 | 4 | 101 | 96.2% | ceil(99.75) = 100 | yes, 1 over |
| p.142 | 0135 | 108 | 0 | 108 | 100.0% | ceil(102.60) = 103 | yes, 5 over |
| p.143 | 0136 | 100 | 3 | 97 | 97.0% | ceil(95.00) = 95 | yes, 2 over |
| **All** | | **992** | **29** | **963** | **97.08%** | **ceil(942.40) = 943** | **yes, 20 over** |

Arithmetic. Words 106 + 96 + 101 + 93 + 103 + 82 + 98 + 105 + 108 + 100 = 992 (994 first-pass words less 2 that are not words: the catchword 141.24 'den' = 142.01 'den', and 137.23 'en', the second half of the cipher word 'drei-en' that the judge cut at the line end, where L22 ends without a divider). Holes 3 + 3 + 2 + 2 + 6 + 4 + 2 + 4 + 0 + 3 = 29. Read 992 - 29 = 963; 963 / 992 = 0.970766 = 97.08%. Need 0.95 x 992 = 942.4, ceil 943; 963 - 943 = 20 over. Independent recount from the body: 992 / 29 / 963 / 943.

Not strict (the 6 letter-left-out words read): 963 + 6 = 969 / 992 = 97.68%. With the 1 doubtful form also read: 970 / 992 = 97.78%.

The whole body was read through as sentences before the count freeze (the P1 lesson); every distinct read form, every marked word left unchanged (14) and every line-start row (13) were checked; one catchword found.

## Sensitivity (against the 963 read words; `sens_P2_out.txt`)

| Case | Arithmetic | Result |
|---|---|---|
| Not strict | 963 + 6 = 969 / 992 | 97.68%, passes |
| Without the 50 words on a moderate call | 963 - 50 = 913 / 992 | 92.04%, fails (30 short) |
| Without the u call (4U for 4L 47, for 4R 46) | 963 - 93 = 870 / 992 | 87.70%, fails (73 short) |
| Without the s call (S3 for MM) | 963 - 18 = 945 / 992 | 95.26%, passes |
| Without the one-sign ARW call (SIG + SEVEN of the p138-150 reader = one ARW) | 963 - 12 = 951 / 992 | 95.87%, passes |
| Without the k call (OAR) | 963 - 10 = 953 / 992 | 96.07%, passes |
| Without the open-4 call (4U > 4L) | 963 - 8 = 955 / 992 | 96.27%, passes |
| Without the p call | 963 - 3 = 960 / 992 | 96.77%, passes |

## Image check (`IMAGE_CHECK_P2.tsv`, 270 rows = 269 targets + 1 EXTRA)

Targets (before any image): 98 doubt-marked, 205 slip signs (188 E + 17 N), 4 unknown units; union 269. Classes: doubt-changed 16, doubt-changed-moderate 11, doubt-confirmed 46, doubt-confirmed-moderate 21, doubt-undecided 4, slip-changed 104, slip-changed-moderate 40, slip-confirmed 20, slip-confirmed-moderate 3, slip-undecided 1, unknown-undecided 4 (= 270). EXTRA: 134 L19 t13, the 7 of 's?iritum' (the judge marked the DOT; the 7 is the slip's other sign): SEVENX. 238 token edits on 151 lines.

Shape calls: 4L > 4U 49 and 4R > 4U 47 (closed printed 4 = u); MM > S3 19 (three legs under a flat top = s; the rounded cursive MM stays f, 138.10 'wufer'); SIG > ARW 12 with 12 SEVEN removed: on pp.138-140 the reader split this hand's one-stroke g (o joined by a level bar to a 7-like hook) into SIG + SEVEN, giving 'de' for g (the p138-150 judge's main slip): 'angeruret', 'furlage', 'grosen', 'obgemelten', 'regis', 'gut', 'ungerisch', 'golt', 'gar', 'gluhe', 'gantz', 'leget'; 4U > 4L 9 (on pp.138-141 the open 4 = l, 'also', 'goldes', 'lot', 'leget', against the closed 4U of 139.09 'uermachet'); ARW/SIG/OL > OAR 11 (k); 4L > 4X 1 ('exempel', the Jupiter-like x, the known class); SEVEN > SEVENX 3; THE > DOT 3; CC > PHI 1 ('auch'), 4R > PLUS 1 ('uermachet'), RH > SQ 1 ('das').

Undecided (9 holes): 134.10 '#ao' (a loop with a crossed upright, not on the sheet), 135.06 'geleret' (a blot), 136.15 'dasel' (OL or OAR at the frame rule), 138.17 'mi?' and 140.19 'nem?' (a lambda-like sign with a tail at the frame rule, the same sign twice), 138.20 'weiten' (a looped 7 or a kite 4R), 138.22 'langen' (one ARW, leaving no e, or SIG + SEVEN), 141.20 'golt' (OL at the frame rule), 143.12 'christallen' (PI or the st ligature).

## Holes (29) and what blocks each

- Hand's own form (13; not-attempted): 134.19 ren, 135.20 putrificwret, 136.05 meinn, 138.03 selm, 138.08 fuslage, 138.09 wufer, 139.13 ia, 139.19 u (a stray letter in the heading), 139.20 aqud, 141.04 granalibtes, 141.15 arflosen, 143.06 wem, 143.14 is.
- Strict, a letter left out (6): 134.08 ach, 135.12 tzwlf, 137.11 uitril, 137.13 uitril, 139.08 un, 140.21 lo.
- Doubtful (1): 141.14 kalden.
- Undecided on the image (9): above.

13 + 6 + 1 + 9 = 29.

## Pages a higher-resolution capture would help

- p.138 (scan 0131; 1 short): L17 t23 (the lambda-like sign), L20 t16 (looped 7 or kite 4R), L22 t10-11 (one ARW or SIG + SEVEN).
- p.139 (0132; 0 over): none undecided; a better image could not lift it.
- p.141 (0134; 1 over): L20 t22 (the sign under the frame rule), L14 t20 (OAR at the crop edge).
- p.140 (0133): L19 t23 (the same lambda-like sign).
The IIIF service serves native size only; a better capture means new photography.

## Project check tool

`wt-gerlach/docs/_check_reading.py --file` on the reading text alone (`/tmp/p2_text.md`): 86 sentences, 58 clean, clean share 0.674, hole rate 0.108: "marginal" (READABLE 0.70). First-pass `reading_p138-150.md` (4 pages): 34 sentences, 10 clean, 0.294. The pages stay "decoded, not read".

## Files (all in `/home/claude/gsp/P2/`)

`RUN_RECORD.tsv`, `FETCH_LOG.txt`, `config.json`, `ref/` + `ref_md5.txt`, `manual_p138.json`, `units_P2.tsv`, `words1_P2.tsv`, `doubts_P2.tsv`, `slips_P2.tsv`, `unknown_P2.tsv`, `targets_P2.tsv`, `calls/`, `CHECK_DRAFT.tsv`, `IMAGE_CHECK_P2.tsv`, `linemap.json`, `linemap_fix.json`, `BLIND_P2_pass2.tsv`, `FREEZE_pass2_P2.txt` + `freeze_pass2/`, `P2_pass2_v31.tsv` (= `P2_pass2_v2.tsv` letters), `P2_v2_firstpass.tsv`, `words_P2.tsv`, `manual_P2.json`, `count_P2_pass2.md`, `reading_P2_pass2_body.md`, `sens_P2_out.txt`, `FREEZE_count_P2.txt` + `freeze_count/`, `reading_P2_pass2.md`, `translation_P2_pass2.md` (29 holes: 20 <..> + 9 ..?), `CROPS_P2.tsv`, `scripts/`.

## Stamps

- `freeze_pass2/stamps/` (P2_pass2_transcription): manifest sha256 c193e3bdea37eb26909fd244140249ba8a08358dfe4749850fb8361659160262 (44 files); RFC 3161 Sectigo and FreeTSA 14:34:56 UTC; OTS submitted.
- `freeze_count/stamps/` (P2_count): d88e898829602e3e81a314afae8a92f668579515e5e155f03be5893f59066478 (29 files); 14:36:20 UTC (both); OTS submitted.

## Not done

No blind recheck of the shape calls; unmarked first-pass words not re-read on the image; no person has checked anything; nothing posted, pushed or emailed.
