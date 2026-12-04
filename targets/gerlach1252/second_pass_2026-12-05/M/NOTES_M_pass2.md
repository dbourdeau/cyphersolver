# gerlach1252, batch M (pp.120-123; scans 0113-0116): second pass v1.0, 4 Dec 2026: 403 of 416 words = 96.88%, passes (7 over); all four pages pass

Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). AI sessions only; no person has checked the signs, the German or the English. Second pass, same method as batches D, E, F and H (`/home/claude/gsp/H/`, `/home/claude/gsp/F/`). The first-pass figures of record (judge strict letters 1857/1924 = 96.52%) are unchanged, and the frozen first-pass `BLIND.tsv` is unchanged (md5 bb81f7e7cb185e8bd9ae78c1d4a30b3c before and after). **The labels were known to the image reader, so the check is not blind.**

## Result

| Page | Scan | Words | First pass: marked / read | Second pass: holes / read | Share | Need = ceil(0.95 x words) | 95% |
|---|---|---|---|---|---|---|---|
| p.120 | 0113 | 102 | 19 / 83 | 4 / 102 - 4 = 98 | 96.1% | ceil(96.9) = 97 | yes (1 over) |
| p.121 | 0114 | 99 | 14 / 85 | 2 / 99 - 2 = 97 | 98.0% | ceil(94.05) = 95 | yes (2 over) |
| p.122 | 0115 | 107 | 12 / 95 | 3 / 107 - 3 = 104 | 97.2% | ceil(101.65) = 102 | yes (2 over) |
| p.123 | 0116 | 108 | 16 / 92 | 4 / 108 - 4 = 104 | 96.3% | ceil(102.6) = 103 | yes (1 over) |
| **All** | | **416** | **61 / 355 (85.34%)** | **13 / 403** | **96.88%** | **ceil(395.2) = 396** | **yes, 7 over** |

Arithmetic. Words 102 + 99 + 107 + 108 = 416 (= the 416 whitespace words of the first-pass reading lines; M's reading has no clear-script or editorial words). Holes 4 + 2 + 3 + 4 = 13. Read 416 - 13 = 403; per page 98 + 97 + 104 + 104 = 403. 403 / 416 = 0.968750 = 96.88%. Need 0.95 x 416 = 395.2, ceil 396; 403 - 396 = 7 over. All four pages pass; p.120 and p.123 by one word each. First pass on its own marks (an upper figure: every word the first-pass reading marked, 56 corrected + 5 `[?]`, counted as not read): 19 + 14 + 12 + 16 = 61 marked; 416 - 61 = 355; 355 / 416 = 0.853365 = 85.34%. Gain 403 - 355 = 48 words. An independent recount from the reading body gives the same 416 / 13 / 403 / 396, and a rerun from the frozen copies in a scratch folder gives identical files.

Count rule (strict, by cipher words, first-pass word breaks): a word is read only if the key_v3.1 decode of the second-pass transcription gives it. A word the hand writes in another form, a word on a sign undecided on the image, and a word with a letter the hand left out are holes. This was checked before the count was frozen (the H lesson): every read word's pass-2 letters equal the word shown, and no read word stands on an undecided sign. Single s for ss is read as the hand's spelling (5 words, below).

How the count was made. `scripts/words_M.py` (words_H.py adapted to M's reading and note format and to `#` units) ties all 416 reading words to their signs: the decoded forms of the words, in order, equal the judge's letter stream letter for letter across the whole batch (asserted), and each word's first-pass tokens are mapped through the IMAGE_CHECK edits to the second-pass tokens and their key_v3.1 letters. A word is read automatically when those letters equal its printed form. `manual_M.json` (each entry with its reason): 5 read-as (the `#` words: S3 on the image; 'geflosenen' 120.06, 'muset' 122.23, 'laset' 123.07 and 123.18, 'giset' 123.21, the hand's single s, as in the plain 'laset' 121.08 and 'giset' 120.02-03 that the first-pass judge read as sense); 5 strict holes; 7 hand-form classes naming the sign; 1 blocker. `scripts/make_reading_M.py` (make_reading_H.py plus a 'strict' status) writes the count and the reading body. The count was frozen and stamped before this note was written.

Sensitivity (each count is of words read in the 403; lists by `scripts/sens_M.py`, output `sens_M_out.txt`):

| Case | Arithmetic | Result |
|---|---|---|
| Not strict (the 5 words with a letter the hand left out read: 'allewge' 120.11, 'uiol' 121.05, 'albalde' 122.03, 'od' 122.22, 'nich' 123.02) | 403 + 5 = 408 / 416 | 98.08% (passes) |
| Without the 30 words read on a moderate call | 403 - 30 = 373 / 416 | 89.66% (fails, need 396, 23 short) |
| Without the 32 words resting on the u call (closed printed 4 = 4U, written 4R) | 403 - 32 = 371 / 416 | 89.18% (fails, 25 short) |
| Without the 8 words resting on the p call (7 with a mid bar = SEVENX, written SEVEN) | 403 - 8 = 395 / 416 | 94.95% (fails, 1 short) |
| Without the u and p words together (32 + 8 - 5 in both = 35) | 403 - 35 = 368 / 416 | 88.46% (fails, 28 short) |
| Without the 5 single-s words (S3 for #) | 403 - 5 = 398 / 416 | 95.67% (passes, 2 over) |
| Without the 3 words on the k call (OAR, written ARW) | 403 - 3 = 400 / 416 | 96.15% (passes) |
| Without the 3 'mit' / 'domit' words (DOT for THE) | 403 - 3 = 400 / 416 | 96.15% (passes) |
| Without the 2 words on the l call (OL, written ARW) | 403 - 2 = 401 / 416 | 96.39% (passes) |
| Without 'hermetis' 121.01 (STAR for a barred X) | 403 - 1 = 402 / 416 | 96.63% (passes) |
| Without 'stuben' 123.03 (TRI for DQ) | 403 - 1 = 402 / 416 | 96.63% (passes) |
| Without the k, i, l, m and t words together (3 + 3 + 2 + 1 + 1 = 10, no overlap) | 403 - 10 = 393 / 416 | 94.47% (fails, 3 short) |

- **Moderate (30)**: tut 120.02, geflosenen 120.06, euer 120.09, must 120.13, mit 120.14, springen and euch 120.20, sigillum and hermetis 121.01, wie 121.02, nun 121.05, den 121.08, domit 121.22, gemachsam 122.06, alles 122.07, ist 122.16, drei 122.19, muset 122.23, bis 123.01, fleust 123.02, stuben 123.03, laset 123.07, zu 123.10, aus 123.17, laset and es 123.18, mit 123.20, giset 123.21, spiritum 123.22, mercurium 123.23.
- **u (32)**: every word of the judge's 'r for u' class (32 of 32): tut, uir, uom, spiritu, must, nur, anfullen, putrificiren, uber, uiolen (p.120); sigillum, uiola, putrefaction, zusetzen, zuschmeltzen, nun, durch, auf, funcke (p.121); stulpet, zugeschmeltzten, zuschmelzet, nun, laufe, genugck, zugeschmelzet (p.122); zuschmelzen, zu, lune, putrefaction, spiritum, mercurium (p.123). The two signs are told apart on the page: r is the kite 4, whose stem ends in a lower V with a point ('drauf' 120.03, 'druber' 120.04, 'her-' 121.01), u the printed 4 with a straight stem and flat foot. All 32 were checked one by one and then side by side (contact sheets). The first-pass reader wrote `4R?` with the note "4R/4U" on 12 of them.
- **p (8)**: spiritu 120.04, putrificiren 120.16, springen 120.20, putrefaction 121.03, spitze 121.16, stulpet 122.02, putrefaction 123.06, putrefaction 123.18 (the judge's 'e for p' class, 8 of 8; it suspected a key-table error). Every one is a 7 with a short second bar crossing the stem at mid height; the plain e-7 of this hand has none (120.05, 120.09, 121.06, 122.05, 123.12 compared). The batch figure leans hardest on this call: without it the batch is 1 short.
- **s (5)**: the five `#` units, the S3 shape. The figure also rests on reading single s for ss in these five words.
- **k (3)**: ledigck 120.13 and 120.23, kalt 122.13. **i (3)**: mit 120.14, domit 121.22, mit 123.20. **l (2)**: lochlein 121.11, alles 122.07.
- key_v3.1 rules: none fire on M, so no rule carries any read word.

Project check tool (`wt-gerlach/docs/_check_reading.py --file`): on `reading_M_pass2.md` as filed, 134 sentences, 37 clean, clean share 0.276, hole rate 0.249 (first-pass `reading.md`: 130, 20, 0.154, 0.364). The backticked line labels and the hole lists count against it. On the reading text alone (labels and hole lists stripped, `/tmp/mchk/body_nolabels.md`): 37 sentences, 24 clean, clean share 0.649, hole rate 0.115. That is "marginal" by the checker (READABLE 0.70, MARGINAL 0.45): the pages stay "decoded, not read".

## What was done (RUN_RECORD.tsv has every step, failures included)

1. Fetch: scans 0113-0116 from `https://iiif.wellcomecollection.org/image/b19695561_0NNN.jp2/full/full/0/default.jpg`, plain GET, one at a time, 1 s apart, no retries. All HTTP 200, 3230-3400 x 5250 px. sha256 and md5 are in `FETCH_LOG.txt` (its page column was first written 82-85, an octal slip of the shell, and corrected). The scans were deleted after the pass; the hashes stay.
2. Targets, built before any image was opened (`scripts/doubts_slips_M.py`, `scripts/targets_M.py`):
   - all 41 doubt-marked signs (`doubts_M.tsv`);
   - every sign in a judged slip (`slips_M.tsv`, 67 signs = 62 E + 5 N). M's judge marks each slip letter in upper case and each unknown as `#`, a format neither H's numbered notes nor D/E's `[x]` marks. A new script ties each upper-case letter and `#` to its sign by position, after asserting that the judge letters equal the BLIND lettered units on 93/93 lines. Per-line E and N equal the judge's columns on every line;
   - every `#` unit (`unknown_M.tsv`, 5; all among the slip signs);
   - no `=?` marks occur.
   This gives 41 + 67 - 19 = 89 targets.
3. Line map (`scripts/linemap_M.py`, `linemap.json`): the automatic frame-rule search found the right rule on two scans only. It was replaced by the darkest column in fixed windows: the inner frame rule, never the page edge. Line 1 of 0113 (p.120) merged with the top frame rule and was set by a strip. Line 1 and the last line of every scan were checked against the BLIND tokens (all 8 match; counts 23, 23, 23, 24 equal BLIND).
4. Image check (`IMAGE_CHECK_M.tsv`, 89 rows with the crops each call rests on). Sign crops by `scripts/sign_M.py`, sheets by `scripts/sheet_M.py`, zooms up to 3x, and reference sheets of the same hand for each shape call.
   - **Doubt rows (41)**: 11 changed + 6 changed (moderate) + 9 confirmed + 14 confirmed (moderate) + 1 undecided = 41.
   - **Slip-only rows (48)**: 27 changed + 14 changed (moderate) + 5 confirmed + 2 confirmed (moderate) = 48.
   - **Signs outside the list**: none changed.
   - **Token edits**: 81 = 89 - 7 confirmed slips - 1 undecided.
   - **Label changes (58)**: 4R to 4U 32, SEVEN to SEVENX 8, # to S3 5, THE to DOT 3, ARW to OAR 3, 4L to 4U 2, ARW to OL 2, X to STAR 1, DQ to TRI 1, ARW to DQ 1. The other 23 edits only remove a doubt mark.
5. `BLIND_M_pass2.tsv` was frozen (md5 + sha256 + `date -u` in one command, `FREEZE_pass2_M.txt`, 2026-12-04T13:43:42Z) and stamped before decoding. The first-pass rows were decoded only after this freeze.
6. Decode with the frozen key_v3.1 (`decode_v3.py` checks its md5): no rule fires, and the letters equal key_v2.
7. Reading and count. The count was frozen and stamped (2026-12-04T13:45:20Z) before this note, the reading, the translation and the crop list were written.

## Shape calls in this hand

- u = a closed printed 4: a small closed triangle at the upper left, a bar to the right, and a straight stem with a flat foot (4U). r = the kite 4 (4R): the cross with a lower V ending in a point. The first-pass reader wrote u as 4R 32 times, and as 4L twice ('euer' 120.09, 'fleust' 123.03).
- p = a 7 with a short second bar crossing the stem at mid height (like ㅋ; SEVENX). e = the plain 7.
- k = an o with a stroke rising steeply to a peak and turning down (OAR). l = an o with a stroke crossing its right side (OL). g = an o joined by a level bar to a flat-topped hook (ARW). The reader wrote ARW for all three.
- s, written `#` 5 times: two posts under a bar, a stroke rising through the bar, crossed, as in ホ. This is key_v3's S3.
- i in 'mit' / 'domit' (3 times): a round circle with a stub from the left edge to the centre, read as DOT. The reader wrote THE; the THE (b) of this hand is a pointed oval with a full bar (six compared).
- m in the heading (121.01 'hermetis'): an x with a long level stroke through its crossing, the asterisk form (STAR). The reader wrote X?, "struck through".
- t in 'stuben' 123.03: a small down-pointing triangle with a lead-in, no tall stem (TRI). The reader wrote DQ.
- d in 'od' 122.22: a stem with a small loop on its left (DQ), crowded against the run-on mark. The reader wrote ARW?.
- Undecided: 123.02, the fourth sign of 'her?us': a small loop with a lead-in rising left and a tail rising right, SIG (d) or SIX (a).

## Holes (13) and what blocks each

The hand's own form, seen on the image (7). Blocker: not-attempted. No image can change these; a reviewer's ruling on the hand's spelling could:
- 120.08 'fleis' (PHI, u, where f is wanted: 'uleis');
- 120.17 'wollet' (4U for l: 'woulet', moderate);
- 120.19 'oder' (ARW, g: 'oger', blotted, moderate);
- 121.18 'meret' (an extra ST: 'mereet');
- 122.02 'oder' (LEO: 'ooer');
- 123.09 'wirt' (SQ and EUR: 'airr');
- 123.13 'oder' (SEVENX or ZH: 'odpr', moderate).

Strict rule, a letter the hand left out (5). Blocker: not-attempted (a rule, not a reading problem): 120.11 'allewge', 121.05 'uiol', 122.03 'albalde', 122.22 'od', 123.02 'nich'.

On a sign undecided on the image (1). Blocker: illegible at the IIIF ceiling; a higher-resolution capture could settle it: 123.02 'heraus' (SIG or SIX; SIX gives 'heraus').

Needs-physical-access: none. Too-short: none.

7 + 5 + 1 = 13.

## Pages a higher-resolution capture would help

No page is under 95%. Two pass by one word and could tip:
- **p.123 (scan 0116; 104/108, need 103)**: line 2, sign 18 (123.02 'her?us', SIG or SIX) is the batch's one undecided sign. Read as SIX it adds a word.
- **p.120 (scan 0113; 98/102, need 97)**: two read words rest on blotted signs:
  - line 2, sign 1 ('tut', 4U under an ink blot, moderate);
  - line 19, sign 11 ('oger', a blotted ARW that keeps 'oder' a hole).

The Wellcome IIIF service does not serve MS.309 above its native size (batch K, `K/IIIF_CEILING_K.md`), so a better capture means new photography.

## Files (all in `/home/claude/gsp/M/`)

- `RUN_RECORD.tsv` (every step, failures included); `FETCH_LOG.txt` (sha256 and md5 of the 4 scans).
- `doubts_M.tsv` (41), `slips_M.tsv` (67 signs: 62 E + 5 N), `unknown_M.tsv` (5 `#`), `targets_M.tsv` (89), `CHECK_DRAFT.tsv` (working rows by token index), `IMAGE_CHECK_M.tsv` (89 rows, the IMAGE_CHECK_H format with a crop column).
- `BLIND_M_pass2.tsv`, `FREEZE_pass2_M.txt`, `freeze_pass2/` (frozen copies and `stamps/`).
- Decodes: `M_pass2_v31.tsv` (pass 2) and `M_pass2_v2.tsv` (key_v2, identical letters); `M_v2.tsv` and `M_v31_firstpass_raw.tsv` (first-pass rows, decoded after the freeze).
- Count: `words_M.tsv`, `manual_M.json`, `count_M_pass2.md`, `reading_M_pass2_body.md`, `sens_M_out.txt`; frozen as `FREEZE_count_M.txt` and `freeze_count/` (frozen copies and `stamps/`).
- `reading_M_pass2.md` (German, holes marked; header + frozen body, body identical to the frozen copy) and `translation_M_pass2.md` (English, 13 holes marked, the first pass's modern glosses taken out).
- `CROPS_M.tsv` (215 image files by sha256, bytes, scan and IIIF region; the image files and scans were deleted).
- `scripts/` (`linemap_M.py`, `sign_M.py`, `sheet_M.py`, `strip_M.py`, `doubts_slips_M.py`, `targets_M.py`, `apply_M.py`, `words_M.py`, `make_reading_M.py`, `sens_M.py`, helpers from H).
- `linemap.json` and `linemap_auto.json`; `ref/` (read-only copies of the first-pass files, md5 in `ref_md5.txt`); `key_v3_1/` (frozen copy, md5 equal to its freeze).

## Stamps

- `freeze_pass2/stamps/` (label M2_pass2_transcription): manifest sha256 1d976208a9a696dd05406e9b3c6b7a7c53b7608e12bb12c93ef043883cf81d79 (30 files). RFC 3161 Sectigo and FreeTSA 2026-12-04 13:43:43 UTC; OpenTimestamps submitted (pending).
- `freeze_count/stamps/` (label M2_count): manifest sha256 446dd7dd40c963ce4663657942cba9367f1ce053e65f6e556a3af93111618cc3 (11 files). RFC 3161 Sectigo and FreeTSA 2026-12-04 13:45:20 UTC; OpenTimestamps submitted (pending).

## Not done

- **No blind recheck of the shape calls.** The u call (32 words) and the p call (8 words) carry the result: without the p call alone the batch is 1 short. Both rest on a distinction the hand makes consistently on these pages and that the reader saw beside reference signs. The first-pass judge had flagged both classes as systematic ('the u sign is often read as r'; 'likely a key-table error').
- **Not searched**: unmarked first-pass words with a letter left out that the judge let stand were not searched beyond the judge's own notes ('albalde', 'nich', 'uiol') and 'allewge'.
- **No reviewer**: no person has checked any of it, and the class of pp.120-123 stays "decoded, not read" until the maintainers record a reading_review.
- Nothing was posted, pushed or emailed.
- **Hand-typed times**: some RUN_RECORD times were first typed ahead of the clock and then corrected to the shell clock (noted in the record).
