# gerlach1252, batch G (pp.50-57, 68, 69; scans 0053-0062): second pass v1.0, 4 Dec 2026: 813 of 857 words = 94.87%, does not pass (2 short)

Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). AI sessions only; no person has checked the signs, the German or the English. Second pass, same method as batches L and O (`second_pass_2026-12-04/`); the first-pass figures of record (strict letters 4484/4580 = 97.90%) are unchanged. **The labels were known to the image reader, so the check is not blind.** No earlier G second pass was found (searched `/home/claude/gerlach_*`, `/home/claude/wt-gerlach`, `second_pass_2026-12-04/`); this is the first.

## Result

| Page | Scan | Words | First pass: marked / read | Second pass: holes / read | Share | Need = ceil(0.95 x words) | 95% |
|---|---|---|---|---|---|---|---|
| p.50 | 0053 | 85 | 12 / 73 | 6 / 85 - 6 = 79 | 92.9% | ceil(80.75) = 81 | no, 2 short |
| p.51 | 0054 | 70 | 6 / 64 | 4 / 70 - 4 = 66 | 94.3% | ceil(66.5) = 67 | no, 1 short |
| p.52 | 0055 | 82 | 6 / 76 | 6 / 82 - 6 = 76 | 92.7% | ceil(77.9) = 78 | no, 2 short |
| p.53 | 0056 | 94 | 6 / 88 | 2 / 94 - 2 = 92 | 97.9% | ceil(89.3) = 90 | yes |
| p.54 | 0057 | 93 | 13 / 80 | 13 / 93 - 13 = 80 | 86.0% | ceil(88.35) = 89 | no, 9 short |
| p.55 | 0058 | 107 | 11 / 96 | 5 / 107 - 5 = 102 | 95.3% | ceil(101.65) = 102 | yes |
| p.56 | 0059 | 97 | 3 / 94 | 2 / 97 - 2 = 95 | 97.9% | ceil(92.15) = 93 | yes |
| p.57 | 0060 | 96 | 5 / 91 | 0 / 96 - 0 = 96 | 100.0% | ceil(91.2) = 92 | yes |
| p.68 | 0061 | 86 | 5 / 81 | 3 / 86 - 3 = 83 | 96.5% | ceil(81.7) = 82 | yes |
| p.69 | 0062 | 47 | 2 / 45 | 3 / 47 - 3 = 44 | 93.6% | ceil(44.65) = 45 | no, 1 short |
| **All** | | **857** | **69 / 788 (91.95%)** | **44 / 813** | **94.87%** | **ceil(814.15) = 815** | **no, 2 short** |

Arithmetic. Words 85 + 70 + 82 + 94 + 93 + 107 + 97 + 96 + 86 + 47 = 857. Holes 6 + 4 + 6 + 2 + 13 + 5 + 2 + 0 + 3 + 3 = 44. Read 857 - 44 = 813. 813 / 857 = 0.948658 = 94.87%. Need 0.95 x 857 = 814.15, ceil 815; 815 - 813 = 2 short. Read per page 79 + 66 + 76 + 92 + 80 + 102 + 95 + 96 + 83 + 44 = 813. First pass on its own marks (an upper figure, doubt-marked signs not counted): 12 + 6 + 6 + 6 + 13 + 11 + 3 + 5 + 5 + 2 = 69; 857 - 69 = 788; 788 / 857 = 91.95%. Gain 813 - 788 = 25 words. Five pages pass (53, 55, 56, 57, 68), five do not (50, 51, 52, 54, 69). Every page and the batch are over 65%; the lowest page is p.54, 80/93 = 86.0%.

Count rule (strict, by cipher words, first-pass word breaks): a word is read only if the key_v3.1 decode of the second-pass transcription gives it. A word the hand writes in another form, a word standing on a sign undecided on the image, and a word with a letter the hand left out are holes. Counted by `scripts/make_reading_G.py` (the logic of `scripts2/make_reading.py`, adapted to the G reading's line format) from `marked_G.tsv` and `manual_G.json`; the count was frozen and stamped before this note was written.

Sensitivity:
- without the 5 words read on a moderate change ('haften' 50.16, 'balde' 51.07, 'ertznei' 52.13, 'nicht' 53.25, 'das' 55.03): 813 - 5 = 808 / 857 = 94.28%;
- without those and the 21 read words that rest on a moderate confirmation (mostly the rounded g: 'gottes', 'ignorant' 54.06, 'gar', 'gantze', 'gotlichen' 55.10, 'weg', 'gleich', 'ligt', 'ding', 'grobheit', 'eingehen', 'ignis', 'regimine', 'glasschalen', 'tzwantzig'; and 'appropriatum', 'cui', 'bequemen', 'uase', 'multa', 'einem' 68.23): 808 - 21 = 787 / 857 = 91.83%;
- 'truckene den' (68.22-68.23, 2 words) is new in this pass and rests on three changes (CC at the frame, the hand's k, 'de' joined); without it 811 / 857 = 94.63%.

## What was done (RUN_RECORD.tsv has every step)

1. Fetch: scans 0053-0062 from `https://iiif.wellcomecollection.org/image/b19695561_00NN.jp2/full/full/0/default.jpg`, plain GET, one at a time, 1 s apart, no retries; all HTTP 200, 3113-3326 x 5250 px; sha256 in `FETCH_LOG.txt`. The scans were deleted after the pass; the hashes stay.
2. Line map: auto ink profile; on scans 0055, 0057 and 0059 line 1 merged with the frame rule and the map was one line off; caught by comparing each strip with its BLIND tokens and redone (RUN_RECORD).
3. Image check (`IMAGE_CHECK_G.tsv`, one row per sign, 195 rows, with the crop each call rests on): all 135 doubt-marked signs of the frozen `blind/p20-178/G/BLIND.tsv` (unchanged, md5 96c5e8098188385b9f0560433bd44c79) and every sign inside a judged slip: the 96 letters the first-pass judge marked E (65) or N (31), tied to their signs by `scripts/doubts_slips_G.py` (60 rows; the rest sit in doubt rows). Doubt rows: 80 confirmed + 25 confirmed (moderate) + 15 changed + 3 changed (moderate) + 12 undecided = 135. Slip rows: 40 confirmed + 2 confirmed (moderate) + 12 changed + 2 changed (moderate) + 4 undecided = 60. 138 token edits: 105 doubt marks removed on confirmation, 32 sign changes, and 1 doubt mark added (54 L02 SEVEN?). 105 + 32 + 1 = 138.
4. `BLIND_G_pass2.tsv` frozen (md5 + sha256 + `date -u` in one command, `FREEZE_pass2_G.txt`) and stamped before decoding.
5. Decode with the frozen key_v3.1 (`decode_v3.py` checks its md5): no rule fires; the letters equal key_v2.
6. Reading and count; count frozen and stamped; then this note, the reading and the translation.

## Shape calls in this hand (from the check)

- k = an o whose arm rises to a peak and comes down to the line, no crossing stroke ('kan' 53 L05, 'bekennen' 54 L08, 'kunst' 50 L05 and 55 L10, 'komme' 69 L07). l = an o whose arm is crossed by a stroke (OL; 'lichen' 50 L05, 'melaus' 54 L08). The reader wrote OL for the k of 'kunst' (50 L05): changed.
- g = an o with a rounded arch, often with a long descender ('ergo' 50 L01, 'gotlichen' 50 L04, 'gedencg' 54 L22).
- 'de' = an o with a rising tail joined to a zigzag 7 ('ander' 53 L23, read SIG SEVEN by the reader). The reader wrote this as one sign (OAR) 9 times: 'kr' for 'der' (53 L24, 55 L07, L08, L18), 'balk' (53 L06), 'erkn' (53 L15), 'enk' (55 L13), 'okr' (56 L07), 'keschwink' (54 L19); and 'gn' (68 L23). All changed to SIG SEVEN. This is the 'SIG + 7 written ARW' of batch L.
- x = a 2-like curve crossed by a stem (Kohn's x, 4X), written 4L 6 times ('radix' 51 L05, 'ex' 55 L05, 'unfixen' and 'fixen' 57 L05, 'fixum' 57 L11, L12): changed, as in batch K.
- One sign removed: the 'f' of 'zutrefglicher' (53 L23) is the descender of the f of 'specificum' in L22; the word is 'zutreglicher'.
- q (QQ, 3 with crossbars on the left) against w (THREE, plain 3): 'wust' (57 L01) is a plain 3, changed; every other QQ? before u confirmed.
- S3? (22 signs, 'MM/S3'): every one is three legs under a flat top (s); all confirmed.

## Holes (44) and what blocks each

The hand's own form, seen on the image (29). Blocker: not-attempted: no image can change these; a reviewer's ruling on the hand's spelling could read some of them (e.g. -gck and k for g as period spellings), which the first-pass judge did not allow:
- k for g: 50.01 'rekis', 50.12 'krosen', 50.21 'wekes', 50.22 'uulki'.
- -gck / -cg clusters: 51.12 'festigcklich', 54.02 'gnugck', 54.14 'bedencgen', 54.22 'gedencg', 55.03 'wergck', 55.12 'wergck', 55.12 'anfangck', 56.23 'dingck', 69.01 'feuchtigcleit'.
- other letters: 50.01 'wn' (3 for i), 51.06 'an' (ab), 52.01 'wolk', 52.11 'temperirtens', 52.15 'cronibis', 54.04 'schiunt', 54.08 'melaus', 54.09 'quan', 54.23 'wiil', 55.11 'due', 55.21 'ietrachtunge', 56.07 'aschem', 69.01 'leine' (moderate: o with a crossed arm).
- no sense: 68.08 'linari', 68.21 'uill'.
- a letter left out: 69.05 'allerrenigste' (allerreinigste; the first-pass judge let it stand as S, a hole under the strict rule).

On a sign undecided on the image (15):
- illegible at the IIIF ceiling (shape at or over the frame rule, or two shapes this hand makes alike; a higher-resolution capture could settle them): 50.07 'hault' (OL? cramped at the frame), 51.13 'zeih' (PLUS? on the frame rule, likely a LAM cut by it), 51.18 'kranckheit' (OL? whose arm runs into the EUR), 52.13 'genomen' (ARW? at the frame), 52.19 '[?]' ('ks' or 'des': one o-with-7 sign or SIG + SEVEN), 53.02 'spiritual' (EIGHT? with a short tail), 54.02 '[?]' ('beano': a reversed-c shape), 54.03 'ignorant' (ARW? at the frame, peaked like k), 54.20 'uorgehendem' (ARW?, joined o and 7), 54.22 'werden' (ARW?, joined o and flat 7), 68.03 'descensio' (THE?, blotted circle at the frame).
- needs-physical-access (ink blot, rubbing or strike-through over the sign, not resolvable from any scan of the same surface): 52.13 'nur' (struck through), 53.20 'mineralia' (a sign under a heavy blot), 54.01 'solches' (2-3 rubbed signs), 54.10 'habe' (THE?, a solid oval blot).
- too-short: none.

Undecided signs (16 rows): 12 doubt rows (50 L07 OL?, 51 L13 PLUS?, 51 L18 OL?, 52 L13 HASH? and ARW?, 52 L19 OAR?, 53 L02 EIGHT?, 54 L03 ARW?, 54 L11 THE?, 54 L21 ARW?, 54 L22 ARW?, 68 L03 THE?) and 4 slip rows (53 L20 SIG and [...1], 54 L02 [...3] and SEVEN?). They leave the 15 words above as holes (53 L20 has two in one word).

## Pages under 95% that a higher-resolution capture would help

- p.51 (66/70, need 67): 2 undecided words ('zeit', 'kranckheit'); one settled would pass the page.
- p.52 (76/82, need 78): 2 capture-type undecided words ('genomen', '[?]' 52.19) plus the struck 'nur'; both capture-type words settled would pass the page.
- p.54 (80/93, need 89): 4 capture-type undecided words ('beano', 'ignorant', 'uorgehendem', 'werden') plus 2 under a blot or rubbing; even all 6 settled give 86, still 3 short (7 of the 13 holes are the hand's forms).
- p.50 (79/85, need 81): 1 undecided word ('hault'); settling it gives at most 80, still 1 short.
- p.69 (44/47, need 45): all 3 holes are the hand's forms; a capture would not help.
- Batch: 11 capture-type undecided words; 2 of them read would bring the batch to 815/857 = 95.10%. The Wellcome IIIF service does not serve MS.309 above its native size (batch K, `K/IIIF_CEILING_K.md`), so this needs a new capture or the volume.

## Files (all in `/home/claude/gsp/G/`)

- `RUN_RECORD.tsv` (every step, failures included), `FETCH_LOG.txt` (sha256 and md5 of the 10 scans).
- `doubts_G.tsv` (135), `slips_G.tsv` (96 judged letters tied to signs), `CHECK_DRAFT.tsv` (working rows by token index), `IMAGE_CHECK_G.tsv` (195 rows, the IMAGE_CHECK_L/O format plus a crop column).
- `BLIND_G_pass2.tsv`, `FREEZE_pass2_G.txt`, `freeze_pass2/` (frozen copies and `stamps/`).
- `G_pass2_v31.tsv` (decode), `G_pass2_v2.tsv` (key_v2, identical letters), `marked_G.tsv`, `manual_G.json`, `count_G_pass2.md`, `reading_G_pass2_body.md`, `FREEZE_count_G.txt`, `freeze_count/` (frozen copies and `stamps/`).
- `reading_G_pass2.md` (German, holes marked), `translation_G_pass2.md` (English, 44 holes marked, the first pass's modern glosses taken out), this note.
- `CROPS_G.tsv` (213 crops `crop_*.png`, each by sha256, bytes, scan and IIIF region; the image files were deleted).
- `scripts/` (`doubts_slips_G.py`, `apply_G.py`, `marked_G.py`, `make_reading_G.py`, `view.py`, `zoom.py`, `cmp.py`, `linemap.py`, helpers), `linemap.json`, `ref/` (read-only copies of the first-pass files, md5 in `ref_md5.txt`), `key_v3_1/` (frozen copy, md5 equal to its freeze).

## Stamps

- `freeze_pass2/stamps/` (label G2_pass2_transcription): manifest sha256 54b6914278da42f882b8d4e521786cda5f0f7027a0f691e8371c4851a00e66c5, RFC 3161 Sectigo 2026-12-04 12:41:05 UTC and FreeTSA 12:41:06 UTC; OpenTimestamps submitted (pending).
- `freeze_count/stamps/` (label G2_count): manifest sha256 74b18235f44aed69e6c33904242226f716971849a5b668cb7b9ec3a98c03bee2, RFC 3161 Sectigo 12:42:58 UTC and FreeTSA 12:42:59 UTC; OpenTimestamps submitted (pending).

## Corrections to frozen notes

Two notes in the frozen `IMAGE_CHECK_G.tsv` guess the word wrongly; the sign calls are unaffected: 56 L18 'eing(eschlossen)' is 'eingehen' (56.18), and 57 L21 'ig(ne)' is 'ignis' (57.21).

## Not done

No blind recheck of the shape calls (as batch O had for k); no person has checked any of it; the class of pp.50-57, 68-69 stays "decoded, not read" until the maintainers record a reading_review. Nothing was posted, pushed or emailed.
