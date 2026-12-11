# gerlach1252, batch H (pp.70-79; scans 0063-0072): second pass v1.1, 4 Dec 2026: 898 of 928 words = 96.77%, passes (16 over); pp.71 and 79 under

Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). AI sessions only; no person has checked the signs, the German or the English. Second pass, same method as batches D, E, G and J (`/home/claude/gsp/D/`, `/home/claude/gsp/E/`); the first-pass figures of record (judge strict letters 4652/4772 = 97.49%) are unchanged, and the frozen first-pass `BLIND.tsv` is unchanged (md5 c1e2485db4c18471c84ef1d3edb76654 before and after). **The labels were known to the image reader, so the check is not blind.**

**v1.1.** The v1.0 count (frozen 13:28:56Z, `freeze_count/`, kept unchanged: 899 / 928 = 96.88%) read 78.23 'der', whose SIG? stands under the ink blot and was left undecided on the image. That breaks the strict rule (a word on an undecided sign is a hole). The error was found while this note was being written, after the v1.0 freeze; `scripts/words_H.py` was corrected (an undecided sign now makes a hole even when the letters match), the count rerun (one word changed, `words_H.tsv` diff 1 line), and v1.1 frozen and stamped in its own folder (`FREEZE_count_H_v1_1.txt`, `freeze_count_v1_1/`, 13:32:43Z) before this note, the reading and the translation were rewritten. The image check and the transcription freeze are not touched.

**Test draw.** p.76 was one of the ten pages of the key_v3 fresh-page test (`second_pass_2026-12-04/test/TEST_PAGES.tsv`: pp.21, 30, 32, 43, 47, 76, 93, 98, 172, 176). That test used the first-pass rows and the first-pass judges' verdicts; this pass re-reads p.76 on the image and does not change the test or its figures. The other nine H pages were build pages: R4 (batch H MM = s) rests on them ("H: 31 of 32 MM are s"). R4 carries 38 read words here (Sensitivity).

## Result

| Page | Scan | Words | First pass: marked / read | Second pass: holes / read | Share | Need = ceil(0.95 x words) | 95% |
|---|---|---|---|---|---|---|---|
| p.70 | 0063 | 93 | 11 / 82 | 3 / 93 - 3 = 90 | 96.8% | ceil(88.35) = 89 | yes |
| p.71 | 0064 | 22 | 6 / 16 | 2 / 22 - 2 = 20 | 90.9% | ceil(20.9) = 21 | no, 1 short |
| p.72 | 0065 | 94 | 11 / 83 | 0 / 94 - 0 = 94 | 100.0% | ceil(89.3) = 90 | yes |
| p.73 | 0066 | 75 | 9 / 66 | 1 / 75 - 1 = 74 | 98.7% | ceil(71.25) = 72 | yes |
| p.74 | 0067 | 79 | 6 / 73 | 2 / 79 - 2 = 77 | 97.5% | ceil(75.05) = 76 | yes |
| p.75 | 0068 | 115 | 11 / 104 | 3 / 115 - 3 = 112 | 97.4% | ceil(109.25) = 110 | yes |
| p.76 | 0069 | 101 | 17 / 84 | 5 / 101 - 5 = 96 | 95.0% | ceil(95.95) = 96 | yes (0 over) |
| p.77 | 0070 | 121 | 9 / 112 | 3 / 121 - 3 = 118 | 97.5% | ceil(114.95) = 115 | yes |
| p.78 | 0071 | 129 | 19 / 110 | 5 / 129 - 5 = 124 | 96.1% | ceil(122.55) = 123 | yes |
| p.79 | 0072 | 99 | 16 / 83 | 6 / 99 - 6 = 93 | 93.9% | ceil(94.05) = 95 | no, 2 short |
| **All** | | **928** | **115 / 813 (87.61%)** | **30 / 898** | **96.77%** | **ceil(881.6) = 882** | **yes, 16 over** |

Arithmetic. Words 93 + 22 + 94 + 75 + 79 + 115 + 101 + 121 + 129 + 99 = 928. Holes 3 + 2 + 0 + 1 + 2 + 3 + 5 + 3 + 5 + 6 = 30. Read 928 - 30 = 898; per page 90 + 20 + 94 + 74 + 77 + 112 + 96 + 118 + 124 + 93 = 898. 898 / 928 = 0.967672 = 96.77%. Need 0.95 x 928 = 881.6, ceil 882; 898 - 882 = 16 over. Eight pages pass; p.71 (20 of 22, need 21) and p.79 (93 of 99, need 95) do not; p.76 passes with nothing to spare (96 of 101, need 96). First pass on its own marks (an upper figure: every word marked in the first-pass reading counted as not read, doubt-marked signs in unmarked words counted as read): 11 + 6 + 11 + 9 + 6 + 11 + 17 + 9 + 19 + 16 = 115 marked; 928 - 115 = 813; 813 / 928 = 0.876078 = 87.61%. Gain 898 - 813 = 85 words. An independent recount from the reading body gives the same 928 / 30 / 898 / 882.

Count rule (strict, by cipher words, first-pass word breaks): a word is read only if the key_v3.1 decode of the second-pass transcription gives it. A word the hand writes in another form, a word standing on a sign undecided on the image, and a word with a letter the hand left out are holes. Editorial notes and `{clear}` text of the first-pass reading are not words (928 = the reading's 968 whitespace tokens less 40 tokens of the three drawing notes and the 'No 12' and 'NB.' clear-script notes).

How the count was made. The H first-pass judge gave per-line counts but no per-letter marks; the first-pass reading placed each slip on a word in 115 numbered notes. `scripts/words_H.py` (new for H) ties all 928 reading words to their signs: the decoded forms of the words, in order, equal the judge's letter stream letter for letter across the whole batch (asserted; one word, 'si/ch', runs from p.70 onto p.71), and each word's first-pass tokens are mapped through the IMAGE_CHECK edits to the second-pass tokens and their key_v3.1 letters. A word is read automatically when those letters equal its printed form (for a word printed as decoded with a superscript, the note's probable sense). `manual_H.json` (each entry with its reason): 70.11 read as 'gradibus' and 75.03 read as 'zirckel' (the pass-2 decode gives the word the line wants; the first-pass printed forms 'geradibus' and 'zirckl' are no target); 77.20 'auf' forced to a hole (R4 gives 'aus'); six words classed as the hand's form whatever their undecided sign is ('wergck' x3, 'anfengcllich', 'ton', 'sera'); eight blockers (the eighth, 78.23, added in v1.1). `scripts/make_reading_H.py` writes the count and the reading body. The count was frozen and stamped before this note was written.

The printed forms 'innerthalb' (72.05) and 'quot' (73.12) are counted as read: the first-pass reading printed them as its corrected words, the image confirms the t in both, and both are period spellings (the first-pass judge had counted the t as a slip in each). Treated as holes they would give 898 - 2 = 896 / 928 = 96.55% (still passes; p.72 93/94, p.73 73/75, both pass).

Sensitivity (each count is of words read in the 898; the lists are the same as in v1.1's frozen `sens_H.py` run, 78.23 being in none; lists by `scripts/sens_H.py`, which joins each read word's signs to the IMAGE_CHECK rows and to the MM signs):

| Case | Arithmetic | Result |
|---|---|---|
| Not strict (3 words whose only defect is a letter the hand left out, all signs confirmed: 'instrume(n)t' 74.01, with a nasal bar over the e; 'alo' 78.26; 'd' 79.08) | 898 + 3 = 901 / 928 | 97.09% (passes) |
| Without the 22 words read on a moderate call | 898 - 22 = 876 / 928 | 94.40% (fails, need 882, 6 short) |
| Without the 7 words resting on the k call (o with a rising peaked hook = OAR, written OL or ARW) | 898 - 7 = 891 / 928 | 96.01% (passes) |
| Without the 6 words resting on the de call (SIG + SEVEN close, written ARW? or OAR) | 898 - 6 = 892 / 928 | 96.12% (passes) |
| Without the 20 words resting on the q call (barred reversed 3 = QQ, written SEVENX?) | 898 - 20 = 878 / 928 | 94.61% (fails, 4 short) |
| Without the 7 words resting on the x call (Jupiter-like sign = 4X, written 4C?) | 898 - 7 = 891 / 928 | 96.01% (passes) |
| Without the 6 words resting on n for HASH (upright H with one bar) | 898 - 6 = 892 / 928 | 96.12% (passes) |
| Without the k, de and x words together (no overlap: 7 + 6 + 7 = 20) | 898 - 20 = 878 / 928 | 94.61% (fails, 4 short) |
| Without the 38 words resting on key_v3.1 R4 (MM = s) | 898 - 38 = 860 / 928 | 92.67% (fails, 22 short) |
| z call | no z sign occurs in batch H (no DQ, VQ or dagger 4R) | no line |

- **Moderate (22)**: gradibus 70.11, starck 70.16, sein 70.23, speram 70.23, kan 71.01, uaporosischer 72.09, steter 72.09, merck 72.12, gleich 73.07, bis 74.03, omne 74.10, calcinatio 74.13, materiam 74.16, crescens 76.04, nihilum 76.08, uon 77.07, stuel 77.22, drauf 78.26, gar 79.03, enim 79.10, que 79.12, der 79.17.
- **k (7)**: kosten 70.09, kan 71.01, merck 72.12, zirckel 75.03, mercken 75.07, uorkere 76.20, feuchtikeit 78.08.
- **de (6)**: den 75.03, den 75.14, werden 75.17, unde 78.09, werden 78.17, der 79.17.
- **q (20)**: bequemer 72.03, aqua and quot 73.12, coquendo and recoquendo 73.13, coquendo 73.14, quousque 74.08, quod 74.11, quia, nunquam and aliquid 76.03, aquam 77.03, aqua 78.05, quod and aqua 78.21, aqua 78.22, aque x2 79.08, aqua 79.11, que 79.12 (20 words from 21 QQ rows: quousque has two). Every one stands before a 4U, and the reader's own note named the alternative ("SEVENX/QQ"); the first-pass judge marked all 21 as p-for-q slips. The p of this hand is a different, straight 7 with a crossbar (72.01, 76.01, 74.07 'lapidem', 77.25 'spiratu').
- **x (7)**: ex x4 (77.03, 77.04 twice, 77.24), dixerunt 77.23, extractio 79.07, auxilio 79.13. The first-pass judge marked all 7 as l-for-x slips.
- **n (6)**: noch 70.21, hernachmals 71.04 (printed on 71.03), innerthalb 72.05, solutionibus 74.16 (printed on 74.15), natum 76.04, enim 79.10.
- **R4 (38 read words)**: every 'waser', 'das', 'es', 'mues' and the rest whose s is an MM (list in `scripts/sens_H.py` output, RUN_RECORD step 6). R4 is part of the frozen key, not a call of this pass; it was tested on the ten fresh pages (R3 and R4 together 48 fixed, none broken), p.76 among them. Its one miss in H is 77.20 'auf', a hole here. All 38 slip MM checked on the image are the S3 shape (pi with a flat overhanging top).

Project check tool (`wt-gerlach/docs/_check_reading.py --file`): on `reading_H_pass2.md` as filed (v1.1), 241 sentences, 58 clean, clean share 0.241, hole rate 0.265 (first-pass `reading.md`: 294, 172, 0.585, 0.164). The filed file's backticked line labels (`70.01`) count as bare-number holes and its hole lists and English header add sentences; on the reading text alone (line labels and hole lists stripped, `/tmp/hchk/body_nolabels.md`): 81 sentences, 51 clean, clean share 0.63, hole rate 0.118. By the checker the pages stay "decoded, not read".

## What was done (RUN_RECORD.tsv has every step)

1. Fetch: scans 0063-0072 from `https://iiif.wellcomecollection.org/image/b19695561_00NN.jp2/full/full/0/default.jpg`, plain GET, one at a time, 1 s apart, no retries; all HTTP 200, 3088-3343 x 5250 px; sha256 and md5 in `FETCH_LOG.txt`. The scans were deleted after the pass; the hashes stay.
2. Line map (`scripts/linemap_H.py`, then `linemap.json`): the automatic frame-rule search failed on 7 of 10 scans and was replaced by the darkest column in fixed windows (the inner frame rule on rectos, not the page edge; checked on a preview). The lesson of G and D was checked on every scan: the strip of line 1 against the L01 tokens and the last strip against the last line (`crops/chk_a.jpg`, `chk_b.jpg`, `chk_c.jpg`, deleted; all match). Here the frame merge hit both ends: line 1 merged with the top rule on 0064 (p.71) and 0070 (p.77); the last line merged with the bottom rule on 0063, 0066, 0068 and 0069 (pp.70, 73, 75, 76). Illustration peaks were dropped on 0064, 0066 and 0072. Sign crops by `scripts/sign_H.py` (sign_D.py with the H scan map; word-gap splitting not used).
3. Targets (`scripts/doubts_slips_H.py`, `scripts/targets_H.py`): all 91 doubt-marked signs (`doubts_H.tsv`) and every sign tied to a judged slip (`slips_H.tsv`: 123 signs, 118 E + 5 N, for all 115 notes of the first-pass reading, incl. the 3 `[...]` unknown units). H has no `=?` marks and no `#`. 91 + 123 - 49 = 165 targets. Two tooling faults were fixed before any row was written for the signs concerned (RUN_RECORD).
4. Image check (`IMAGE_CHECK_H.tsv`, one row per sign, 166 rows, with the crop each call rests on): 91 doubt rows: 31 changed + 7 changed (moderate) + 27 confirmed + 16 confirmed (moderate) + 10 undecided = 91. 75 other rows: 11 changed + 2 changed (moderate) + 1 deletion (moderate; a SEVEN not on the page, 70 L11) + 53 confirmed + 4 confirmed (moderate) + 4 undecided = 75. 95 token edits = 166 - 57 confirmed slips - 14 undecided. By change: SEVENX? to QQ 21, ARW? to ARW 13, 4C? to 4X 7, ARW? to SIG SEVEN 5, EIGHT? to EIGHT 5, FL? to FL 5, HASH to H 5, PI? to PI 4, OL to OAR 3, and two each of THE? to THE, 4U? to 4U, SEVENX? to SEVEN, SIG? to SIG, OAR? to OAR, SEVENX? to SEVENX, ARW to OAR, NINE? to NINE, and one each of SEVEN deleted, THE? to CC, H to HASH, SIX? to SIX, SIG? to OAR, H? to H, CC? to CC, HASH? to HASH, ARW to OAR SEVEN, OAR to SIG SEVEN, HASH? to H.
5. `BLIND_H_pass2.tsv` frozen (md5 + sha256 + `date -u` in one command, `FREEZE_pass2_H.txt`, 2026-12-04T13:26:19Z) and stamped before decoding. The first-pass rows were decoded at setup (`H_v2.tsv`, `H_v31_firstpass_raw.tsv`) only to tie judged letters to signs.
6. Decode with the frozen key_v3.1 (`decode_v3.py` checks its md5): R4 fires on all 39 MM; R1 does not fire (every QQ stands before a 4U); otherwise the letters equal key_v2.
7. Reading and count; count frozen and stamped (v1.0 2026-12-04T13:28:56Z; v1.1 13:32:43Z after the 78.23 correction); then this note, the reading, the translation and the crop list.

## Shape calls in this hand (from the check)

- q = a reversed 3 with a curved top, a lower bowl and a middle bar running through (Kohn's barred reversed 3, QQ), always before a 4U ('aqua', 'quod', 'quousque', 'coquendo'); written SEVENX? 21 times. p = a 7 with a flat top, a straight diagonal stem and a crossbar through the stem (SEVENX: 'philosophi' 72.01, 'putrefaction' 76.01, 'lapidem' 74.07, 'spiratu' 77.25). One SEVENX? is a plain 7 with only a nub on the stem ('steter' 72.09, moderate), one a 7 with a nasal bar over it ('instrume(n)t' 74.01, moderate).
- x = the Jupiter-like sign (a 2-like curve crossed by a stem, the foot curled), key_v3's 4X; the reader wrote it 4C? with the note "open figure-4 whose stem curls left at the foot (4C/4L)". 7 of 7 stand where the Latin needs x.
- de = an o with a long steeply rising tail (SIG) and a separate 7 (SEVEN), written ARW? 5 times and OAR once. ARW proper (g) = an o joined by a level bar to a flat-topped 7, one sign (13 ARW? confirmed).
- k = an o with a stroke rising to a peak and turning down (OAR; 'starck' 70.16, 'kochen' 73.04), against OL = an o with a crossing stroke (o+); written OL 3 times and ARW 3 times (in 'zirckel' the reader joined the k and the following 7 into one ARW).
- n = two upright posts with one bar (H); m (HASH) = slanted posts with two crossing bars (#). 5 HASH were H; one H was HASH ('speram' 70.23, moderate).
- MM = the S3 shape (pi with a flat overhanging top and a stem), on all 38 slip MM viewed; R4 reads it s.
- Four times a small o with a short level bar and no 7 stands before the CC of 'werck' / 'anfenglich' (76.10, 77.17, 78.27, 79.01): neither the ARW nor the SIG clearly; undecided. 73.18 writes the full ARW there ('wergck').
- `[...]` units (3): a looped stroke crossing the frame rule (76.18 'for?'), and two ink blots (78.24 'all?s', 79.06 'und?'): undecided.
- Undecided for other reasons: 71.03 'hermetws' (8 or 3), 76.11 'nibht' (the frame rule runs over the circle), 76.13 'sche?unge' (smudged), 76.24 'lu?' and 79.21 's?era' (the scribe's heavy corrections over the sign), 78.23 SIG? under the blot (the word 'der', a hole from v1.1), 79.07 LAM or DEL.

## Holes (30) and what blocks each

The hand's own form, seen on the image (21). Blocker: not-attempted: no image can change these; a reviewer's ruling on the hand's spelling could read some:
- a letter left out (4): 74.01 'instrume(n)t' (n, written as a nasal bar), 78.26 'alo' (s), 79.08 'd' (e), 79.21 'sera' (p; the next sign is also overwritten).
- a letter added or another letter (10): 70.08 'mercurf' (an f sign for s), 70.19 'bstrachte' (s for e), 71.05 'mat', 74.12 'fot', 75.16 'soch', 75.17 'woe', 77.25 'spiratu', 78.12 'dleich' (d for g), 78.27 'anfengcllich', 79.21 'runk' (k for d).
- the 'wergck' cluster (4): 73.18 'wergck' (ARW clear), 76.10 'wer?ck', 77.17 'wer?ck', 79.01 'wer?cks' (small o with a level bar; no reading of it gives 'werck').
- no sense (2): 70.18 's' (a lone s), 75.09 'an'.
- another letter on an undecided sign (1): 79.07 '?on' (LAM or DEL; neither gives n).

Key rule (1): 77.20 'auf': key_v3.1 R4 reads its MM as s ('aus'); the line wants 'auf'. Blocker: not-attempted (the frozen key is not changed; a reviewer could rule on R4's exceptions).

On a sign undecided on the image (8):
- illegible at the IIIF ceiling (1; a higher-resolution capture could settle it): 71.03 'hermetws' (8 with a faded left half, or 3).
- needs-physical-access (7; overlapping ink, which a capture may not separate): 76.11 'nibht' (the frame rule over the circle), 76.13 'sche?unge' (smudged, overwritten), 76.18 'for?' (loop across the frame rule), 76.24 'lu?' (the scribe's correction over the sign), 78.23 'der?' and 78.24 'all?s' (the same ink blot), 79.06 'und?' (ink blot).
- too-short: none.

21 + 1 + 8 = 30.

## Pages under 95% that a higher-resolution capture would help

- p.71 (scan 0064; 20/22, need 21): holes 71.03 'hermetws' (8 or 3, faded) and 71.05 'mat' (hand's form). A capture of scan 0064 could settle 71.03; if it is an 8 the word reads 'hermetis' and p.71 passes (21/22).
- p.79 (scan 0072; 93/99, need 95, 2 short): of its 6 holes, 79.06 'und?' (ink blot) is the only one an image could change, and only by physical access; the other five are the hand's forms ('wer?cks', '?on', 'd', 'runk', 'sera'). A capture alone would not pass p.79.
- p.76 (scan 0069; 96/101) passes with nothing to spare; four of its five holes are needs-physical-access (76.11, 76.13, 76.18, 76.24).
- The Wellcome IIIF service does not serve MS.309 above its native size (batch K, `K/IIIF_CEILING_K.md`).

## Files (all in `/home/claude/gsp/H/`)

- `RUN_RECORD.tsv` (every step, failures included), `FETCH_LOG.txt` (sha256 and md5 of the 10 scans).
- `doubts_H.tsv` (91), `slips_H.tsv` (123 signs for 115 notes), `targets_H.tsv` (165), `CHECK_DRAFT.tsv` (working rows by token index), `IMAGE_CHECK_H.tsv` (166 rows, the IMAGE_CHECK_D format with a crop column; the row for 79 L06 t9 names `crop_p79_L06_t9_.png`, the file written was `crop_p79_L06_t9.png`, see `CROPS_H.tsv`).
- `BLIND_H_pass2.tsv`, `FREEZE_pass2_H.txt`, `freeze_pass2/` (frozen copies and `stamps/`).
- `H_pass2_v31.tsv` (decode), `H_pass2_v2.tsv` (key_v2), `words_H.tsv`, `manual_H.json`, `count_H_pass2.md`, `reading_H_pass2_body.md` (all v1.1), `FREEZE_count_H_v1_1.txt`, `freeze_count_v1_1/` (frozen v1.1 copies and `stamps/`), `FREEZE_count_H.txt`, `freeze_count/` (the superseded v1.0, kept).
- `reading_H_pass2.md` (German, holes marked; header + frozen body), `translation_H_pass2.md` (English, 30 holes marked, the first pass's modern glosses taken out), this note.
- `CROPS_H.tsv` (each image by sha256, bytes, scan and IIIF region; the image files were deleted).
- `scripts/` (`linemap_H.py`, `sign_H.py`, `sheet_H.py`, `strip_H.py`, `doubts_slips_H.py`, `targets_H.py`, `apply_H.py`, `words_H.py`, `make_reading_H.py`, `sens_H.py`, helpers from D and E), `linemap.json`, `linemap_auto.json`, `ref/` (read-only copies of the first-pass files, md5 in `ref_md5.txt`), `key_v3_1/` (frozen copy, md5 equal to its freeze).

## Stamps

- `freeze_pass2/stamps/` (label H2_pass2_transcription): manifest sha256 7014fcd544891d9be5a9624aba1901ec9e238d374019d4f4899c57b8758c33e3 (56 files), RFC 3161 Sectigo 2026-12-04 13:26:19 UTC and FreeTSA 13:26:20 UTC; OpenTimestamps submitted (pending).
- `freeze_count/stamps/` (label H2_count, v1.0, superseded): manifest sha256 fc2bb3d9ddd3a7fd9d38ee7fd86a1038bb58bfc3cef1cd4c23d597ac867bf4cf (11 files), RFC 3161 Sectigo and FreeTSA 2026-12-04 13:28:56 UTC; OpenTimestamps submitted (pending).
- `freeze_count_v1_1/stamps/` (label H2_count_v1_1): manifest sha256 0e637ccc61f80d1c607b0b77faf18beaf21e9ff02b7b59c1fe4328646489d274 (11 files), RFC 3161 Sectigo 2026-12-04 13:32:43 UTC and FreeTSA 13:32:44 UTC; OpenTimestamps submitted (pending).

## Not done

No blind recheck of the shape calls: the q call (20 read words) is the one the batch figure leans on most among the image calls (without it 94.72%), then the moderate calls (without them 94.50%); the k, de and x calls are each below the margin of 16. No person has checked any of it; the class of pp.70-79 stays "decoded, not read" until the maintainers record a reading_review. Unmarked first-pass words were compared with the pass-2 decode by script (two changed: 70.11 'geradibus' to 'gradibus', read; 77.20 'auf' to 'aus' by R4, a hole). Unmarked words with a letter left out that the first-pass judge let stand were not searched for (one seen in passing: 70.09-10 'uorgblich', for 'vergeblich'). Nothing was posted, pushed or emailed.
