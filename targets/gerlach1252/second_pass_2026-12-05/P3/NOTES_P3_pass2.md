# gerlach1252, sub-batch P3 (pp.144-153; scans 0137-0146): second pass v1.0, 4 Dec 2026: 940 of 969 words = 97.01%, passes (19 over); 9 of 10 pages pass

Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). AI session only; no person has checked the signs, the German or the English. Same method as P1 and P2 (`/home/claude/gsp/P1/NOTES_P1_pass2.md`). **The labels were known to the image reader, so the check is not blind.**

First passes used (one per page; no overlap): pp.144-149 (scans 0137-0142) `blind/p141-160/A/`; p.150 (scan 0143) `blind/p138-150/` (batch A ends at p.149 and batch B starts at p.151, so the p138-150 pass is p.150's only first pass); pp.151-153 (scans 0144-0146) `blind/p141-160/B/`. All with key_v2. The p.150 judge marked slips by count only: `manual_p138.json` ties its 14 E letters to signs from its JUDGE_NOTES list, before any image. Frozen first-pass files unchanged (md5 in `ref_md5.txt`).

## Result (frozen and stamped)

| Page | Scan | Words | Holes | Read | Share | Need = ceil(0.95 x words) | 95% |
|---|---|---|---|---|---|---|---|
| p.144 | 0137 | 105 | 2 | 103 | 98.1% | ceil(99.75) = 100 | yes, 3 over |
| p.145 | 0138 | 117 | 2 | 115 | 98.3% | ceil(111.15) = 112 | yes, 3 over |
| p.146 | 0139 | 90 | 4 | 86 | 95.6% | ceil(85.50) = 86 | yes, 0 over |
| p.147 | 0140 | 102 | 4 | 98 | 96.1% | ceil(96.90) = 97 | yes, 1 over |
| p.148 | 0141 | 85 | 3 | 82 | 96.5% | ceil(80.75) = 81 | yes, 1 over |
| p.149 | 0142 | 96 | 4 | 92 | 95.8% | ceil(91.20) = 92 | yes, 0 over |
| p.150 | 0143 | 79 | 1 | 78 | 98.7% | ceil(75.05) = 76 | yes, 2 over |
| p.151 | 0144 | 114 | 1 | 113 | 99.1% | ceil(108.30) = 109 | yes, 4 over |
| p.152 | 0145 | 100 | 6 | 94 | 94.0% | ceil(95.00) = 95 | no, 1 short |
| p.153 | 0146 | 81 | 2 | 79 | 97.5% | ceil(76.95) = 77 | yes, 2 over |
| **All** | | **969** | **29** | **940** | **97.01%** | **ceil(920.55) = 921** | **yes, 19 over** |

Arithmetic. Words 105 + 117 + 90 + 102 + 85 + 96 + 79 + 114 + 100 + 81 = 969 (977 first-pass words less 8 not words: the catchword 147.24 'den' = 148.01 'den', and 7 second halves of words cut at a batch B line end, each counted once at its first half). Holes 2 + 2 + 4 + 4 + 3 + 4 + 1 + 1 + 6 + 2 = 29. Read 969 - 29 = 940; 940 / 969 = 0.970072 = 97.01%. Need 0.95 x 969 = 920.55, ceil 921; 940 - 921 = 19 over. Independent recount from the body agrees.

Not strict (11 letter-left-out words read): 940 + 11 = 951 / 969 = 98.14%. With the 2 doubtful forms also read: 953 / 969 = 98.35%.

**Word breaks of batch B.** The batch B judge marks no run-on words, and the B reader writes '=' at some line ends only. Two fixes, both before the count freeze: (1) `parse_P.py` v2 joins a word when the BLIND line ends in '=' (found before the transcription freeze; 22 joins); (2) seven halves with no '=' were joined by sense in `manual_P3.json` (151.20-21 ni-cht, 152.01-02 len-ger, 152.10-11 wi-der, 153.01-02 gemei-ne, 153.03-04 precipi-tato, 153.09-10 precipi-tati, 153.13-14 unt-er): the first half is read as the whole word, the second is not a word. 153.22 'an' runs on to p.154 L01 'dern' (P4) and is counted here as 'andern'. In P1 and P2 (frozen) the same check finds 4 lines ending in '=' that the judges left as two words (125.15, 128.08, 139.08, 140.21); left as frozen.

**Spelling rules applied** (as in the judges' practice): a doubled consonant is read as a period spelling (144.04 salttz, 145.09 seinn, 151.15 konnett, 153.20 puluerr; cf. 'setzenn', 'woll', 'mall', 'teill'); a doubled vowel (147.12 ascheen) is a hole. 'iha' (= ja) is the hand's form (145.19, 148.13 unmarked; 152.05 marked) and is read. 'lucker' (144.05, unmarked) supports P1's 'luckersten' (125.05, held doubtful there).

## Sensitivity (against the 940 read words; `sens_P3_out.txt`)

| Case | Arithmetic | Result |
|---|---|---|
| Not strict | 940 + 11 = 951 / 969 | 98.14%, passes |
| Without the 27 words on a moderate call | 940 - 27 = 913 / 969 | 94.22%, fails (8 short) |
| Without the u call (4U for 4R 17, 4L 3) | 940 - 20 = 920 / 969 | 94.94%, fails (1 short) |
| Without the removed doubled 7s (SEVEN > -) | 940 - 5 = 935 / 969 | 96.49%, passes |
| Without the x call (Jupiter-like = 4X, 'fix') | 940 - 4 = 936 / 969 | 96.59%, passes |
| Without the p call | 940 - 3 = 937 / 969 | 96.70%, passes |
| Without the 4 doubled-consonant reads | 940 - 4 = 936 / 969 | 96.59%, passes |
| Without the 7 sense-joined halves | 940 - 7 = 933 / 969 | 96.28%, passes |

## Image check (`IMAGE_CHECK_P3.tsv`, 148 rows = 147 targets + 1 EXTRA)

Targets (before any image): 89 doubt-marked, 72 slip signs (67 E + 5 N), 5 unknown units; union 147. Classes: doubt-changed 3, doubt-changed-moderate 6, doubt-confirmed 62, doubt-confirmed-moderate 14, doubt-undecided 3, slip-changed 22, slip-changed-moderate 14, slip-confirmed 15, slip-confirmed-moderate 3, slip-undecided 1, unknown-changed 4, unknown-undecided 1 (= 148). EXTRA: 152 L23 t17, the hook of an OAR that the first reader wrote as a separate SEVEN ('dancket'). 125 token edits on 102 lines: 4R > 4U 17, SEVEN removed 5 (a reader's doubled 7 'steehen', and the hook of an ARW/OAR written as a 7), SEVEN > SEVENX 4, # > 4X 4 (the Jupiter-like x of 'fix' 151.24, 152.01, 152.02, 152.09: Kohn's x seen in the text), 4L > 4U 3, SIG > ARW 3, OL > OAR 3, 4U > 4L 2, HASH > H 2, THE > DOT 2, HASH > PST 1 (p.147 heading 'precipitatio'), 4R > ZH 1 (the dagger z, 'schmelzet'), STAR > HASH 1, HB > PLUS 1. 150 L15 t9 is Kohn's 4C (figure 4 with a curled foot, l: 'soll'), seen in the text and confirmed.

Undecided (5 holes): 146.24 'spiritum' and 153.07 'quecksilber' and 152.08 'precipitiret' (the S-shaped i-sign, also in P1, not in key_v3.1 as frozen), 149.09 'solang' (SIG or ARW under the frame rule), 149.11 'rot' (an o with a long bar and a lambda).

**Failure in the line map (logged)**: the large heading of p.147 (L06) gave two peaks, so L07-L23 were first mapped one line early; the first/last-line strip had shown a full line under the caption of the short L24 and this was missed at first. Found during the p.147 image check, fixed before any p.147 call was recorded, every p.147 crop from L07 on redone.

## Holes (29) and what blocks each

- Hand's own form (11): 144.23 angezriget, 145.12 stuien, 145.16 rost, 146.16 mint, 146.23 feuden (signs not targets: **image check owed**), 147.10 gmmeldet, 147.12 ascheen, 148.05 kaun, 149.11 wirr, 152.15 erecipitiret, 152.16 alsl.
- Strict, a letter left out (11): 144.21 ach, 146.13 zeihen, 147.17 graes, 148.13 uitril, 148.14 uitril, 149.21 ach, 150.03 ach, 151.01 scmelzet, 152.01 nict, 152.08 wide, 152.16 wi.
- Doubtful (2): 147.15 erhaltes, 153.21 ilf.
- Undecided (5): above.

11 + 11 + 2 + 5 = 29.

## Pages a higher-resolution capture would help

- p.152 (scan 0145; 1 short): L15 t0 (is there a faint bar on the 7 of 'precipitiret'?), L16 t25 (the 4 at the frame rule in 'also'); the S-shaped sign L08 t8 needs a key ruling, not an image.
- p.149 (0142; 0 over): L09 t24 (SIG/ARW under the frame rule), L11 t11.
- p.146 (0139; 0 over): L23 'feuden' (signs not checked).
The IIIF service serves native size only.

## Project check tool

`_check_reading.py --file` on the reading text alone (`/tmp/p3_text.md`): 85 sentences, 54 clean, clean share 0.635, hole rate 0.106: "marginal" (READABLE 0.70). The pages stay "decoded, not read".

## Files (all in `/home/claude/gsp/P3/`)

`RUN_RECORD.tsv`, `FETCH_LOG.txt`, `config.json`, `ref/` + `ref_md5.txt`, `manual_p138.json`, `units_P3.tsv`, `words1_P3.tsv`, `doubts_P3.tsv`, `slips_P3.tsv`, `unknown_P3.tsv`, `targets_P3.tsv`, `calls/`, `CHECK_DRAFT.tsv`, `IMAGE_CHECK_P3.tsv`, `linemap.json`, `linemap_fix.json`, `BLIND_P3_pass2.tsv`, `FREEZE_pass2_P3.txt` + `freeze_pass2/`, `P3_pass2_v31.tsv` (= `P3_pass2_v2.tsv` letters), `P3_v2_firstpass.tsv`, `words_P3.tsv`, `manual_P3.json`, `count_P3_pass2.md`, `reading_P3_pass2_body.md`, `sens_P3_out.txt`, `FREEZE_count_P3.txt` + `freeze_count/`, `reading_P3_pass2.md`, `translation_P3_pass2.md` (29 holes: 24 <..> + 5 ..?), `CROPS_P3.tsv`, `scripts/` (parse_P.py v2).

## Stamps

- `freeze_pass2/stamps/` (P3_pass2_transcription): manifest sha256 409a57c5e2e11f9198e3a1dfbeec40051b9d17e9fbcc3c01a85ec3c4f39d7dfa (44 files); RFC 3161 Sectigo 14:44:24, FreeTSA 14:44:25 UTC; OTS submitted.
- `freeze_count/stamps/` (P3_count): 7255093191777eb65aeeef5316874c833ec90cd98644c5f97a930bfa7ad9ca3a (29 files); 14:45:47 / 14:45:48 UTC; OTS submitted.

## Not done

No blind recheck of the shape calls; unmarked first-pass words not re-read on the image (146.23 'feuden' is one); no person has checked anything; nothing posted, pushed or emailed.
