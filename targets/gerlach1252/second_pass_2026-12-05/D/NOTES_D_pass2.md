# gerlach1252, batch D (pp.20-29; scans 0023-0032): second pass v1.0, 4 Dec 2026: 971 of 993 words = 97.78%, passes (27 over); p.25 under

Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). AI sessions only; no person has checked the signs, the German or the English. Second pass, same method as batches L, O and G (`second_pass_2026-12-04/`, `/home/claude/gsp/G/`); the first-pass figures of record (strict letters 4469/4640 = 96.31%) are unchanged. **The labels were known to the image reader, so the check is not blind.** No earlier D second pass was found (searched `/home/claude/gsp`, `second_pass_2026-12-04/`, `/home/claude/gerlach_*`; `gerlach_DEF_work` holds only the first-pass reading build); this is the first.

**Test draw.** p.21 was one of the ten pages of the key_v3 fresh-page test (`test/TEST_PAGES.tsv`: pp.21, 30, 32, 43, 47, 76, 93, 98, 172, 176). The other nine pages of D were build pages: R1 (QQ not before u = w) rests on batch D's corrected readings ("51 of 55 QQ are w"). In this pass R1 matters for 2 signs only (below).

## Result

| Page | Scan | Words | First pass: marked / read | Second pass: holes / read | Share | Need = ceil(0.95 x words) | 95% |
|---|---|---|---|---|---|---|---|
| p.20 | 0023 | 110 | 17 / 93 | 1 / 110 - 1 = 109 | 99.1% | ceil(104.5) = 105 | yes |
| p.21 | 0024 | 101 | 14 / 87 | 1 / 101 - 1 = 100 | 99.0% | ceil(95.95) = 96 | yes |
| p.22 | 0025 | 93 | 12 / 82 (of 94) | 2 / 93 - 2 = 91 | 97.8% | ceil(88.35) = 89 | yes |
| p.23 | 0026 | 105 | 8 / 97 | 1 / 105 - 1 = 104 | 99.0% | ceil(99.75) = 100 | yes |
| p.24 | 0027 | 100 | 13 / 87 | 3 / 100 - 3 = 97 | 97.0% | ceil(95.0) = 95 | yes |
| p.25 | 0028 | 96 | 19 / 77 | 5 / 96 - 5 = 91 | 94.8% | ceil(91.2) = 92 | no, 1 short |
| p.26 | 0029 | 77 | 15 / 62 | 1 / 77 - 1 = 76 | 98.7% | ceil(73.15) = 74 | yes |
| p.27 | 0030 | 105 | 11 / 94 | 3 / 105 - 3 = 102 | 97.1% | ceil(99.75) = 100 | yes |
| p.28 | 0031 | 101 | 25 / 76 | 3 / 101 - 3 = 98 | 97.0% | ceil(95.95) = 96 | yes |
| p.29 | 0032 | 105 | 13 / 92 | 2 / 105 - 2 = 103 | 98.1% | ceil(99.75) = 100 | yes |
| **All** | | **993** | **147 / 847 (of 994, 85.21%)** | **22 / 971** | **97.78%** | **ceil(943.35) = 944** | **yes, 27 over** |

Arithmetic. Words 110 + 101 + 93 + 105 + 100 + 96 + 77 + 105 + 101 + 105 = 993 (the first-pass reading has 994; the `[?]` at 22.20 is a stop on the image, not a cipher word). Holes 1 + 1 + 2 + 1 + 3 + 5 + 1 + 3 + 3 + 2 = 22. Read 993 - 22 = 971; per page 109 + 100 + 91 + 104 + 97 + 91 + 76 + 102 + 98 + 103 = 971. 971 / 993 = 0.977845 = 97.78%. Need 0.95 x 993 = 943.35, ceil 944; 971 - 944 = 27 over. Nine pages pass; p.25 does not (91 of 96, need 92, 1 short). The lowest page is p.25, 91/96 = 94.8%. First pass on its own marks (an upper figure, doubt-marked signs not counted): 17 + 14 + 12 + 8 + 13 + 19 + 15 + 11 + 25 + 13 = 147 marked; 994 - 147 = 847; 847 / 994 = 85.21%. Gain 971 - 847 = 124 words. An independent recount (words from `ref/reading.md`, holes from the body) gives the same 993 / 22 / 971 / 944.

Count rule (strict, by cipher words, first-pass word breaks): a word is read only if the key_v3.1 decode of the second-pass transcription gives it. A word the hand writes in another form, a word standing on a sign undecided on the image, and a word with a letter the hand left out are holes. Counted by `scripts/make_reading_D.py` (the logic of `make_reading_G.py`, adapted to the D reading format: corrections in place, no superscripts) from `marked_D.tsv` and `manual_D.json`; the count was frozen and stamped before this note was written.

Manual entries (`manual_D.json`, each with its reason): 'dunne' 20.07 and 'zusamen' 24.24 read as the pass-2 decode gives them (first-pass no-sense words have no target for the auto rule); 'zu' 22.17 read (the auto rule's guard trips on 'du' in the next word); 'solches' 22.05 (unmarked in the first pass as 'solles'; the image shows CC PLUS); 22.20 `[?]` not a word; 'wirt' 28.14 forced to a hole (its first sign is undecided; R1 alone gives w).

Sensitivity:
- without the 1 word read on a moderate change ('halte' 28.01, a near-upright box with a hairline, read as the square a): 971 - 1 = 970 / 993 = 97.68%;
- without the 7 words that rest on the 4-shape calls (closed printed 4 = u: 'dunne', 'thue', 'mercurium' 24.18; open 4 = l: 'golt', 'christallen'; kite 4 = r: 'mercurium' 26.16, 'mercurius' 28.03): 971 - 7 = 964 / 993 = 97.08%;
- without the 38 words that rest on the z call (stem with crossbar and left triangle = z, written DQ, DQ? or VQ: 'zum' x6, 'zu' x13, 'setze' x8, 'zeuch' x2, 'abgezogne', 'schwartz', 'saltz', 'tzwer', 'uirtzigck', 'gesatzet', 'wortzu', 'etzlich', 'zusamen'; 6 + 13 + 8 + 2 + 9 = 38): 971 - 38 = 933 / 993 = 93.96%, under the bar (need 944, 11 short). The call is the one batch L made (ZH); the reader doubt-marked 18 of the 36 DQ, most with a note naming the bar ("DQ/VQ with bar", "down-triangle on the left of a stem with a bar"). It is the call the batch figure leans on;
- without the z and 4-shape words together: 971 - 45 = 926 / 993 = 93.25%;
- counting 22.20 as a word and a hole: 971 / 994 = 97.69%, need ceil(944.3) = 945, still passes;
- the 59 barred-rhombus words (QQ? to RH) need no sensitivity line: key_v3.1's R1 gives the same w from the raw QQ? labels.

Project check tool (`wt-gerlach/docs/_check_reading.py --file reading_D_pass2.md`): 223 sentences, 49 clean, clean share 0.22, hole rate 0.256 (first-pass `reading.md`: 0.167, 0.331). The word list does not know many period spellings and the file keeps line breaks and an English header, so by the checker the pages stay "decoded, not read", as for the first pass.

## What was done (RUN_RECORD.tsv has every step)

1. Fetch: scans 0023-0032 from `https://iiif.wellcomecollection.org/image/b19695561_00NN.jp2/full/full/0/default.jpg`, plain GET, one at a time, 1 s apart, no retries; all HTTP 200, 3099-3232 x 5250 px; sha256 and md5 in `FETCH_LOG.txt`. The scans were deleted after the pass; the hashes stay.
2. Line map (`scripts/linemap_D.py`): auto ink profile. G's lesson was checked on every scan: strip 1 against L01 tokens and the last strip against the last line (`crops/chk_first_last_*`, deleted; all 20 match). Here the frame merge hit the last line, not line 1: on 9 of 10 scans the last line merged with the bottom rule and was placed at last peak + median spacing; on 4 scans a page-number peak was dropped. Two tooling faults were found and fixed before any row was written for the pages concerned: word splitting by ink gaps failed (in-word gaps as wide as comma gaps), replaced by `scripts/sign_D.py` (x of a token by its share of the line's ink extent); on the 5 rectos the right "frame" picked first was the page edge, set to the inner frame rule (RUN_RECORD).
3. Image check (`IMAGE_CHECK_D.tsv`, one row per sign, 174 rows, with the crop each call rests on): all 89 doubt-marked signs and the 22 `=?` marks of the frozen `blind/p20-178/D/BLIND.tsv` (unchanged, md5 ce5a8847f264786a48db223f3198ee5c), every sign inside a judged slip (the 145 letters the first-pass judge marked E (130) or N (15, the three '!words'), tied to their signs by `scripts/doubts_slips_D.py`, which reads the D judge's `!word` markup; 59 of these signs are not doubt-marked), the 3 `#` end marks and the 1 blotted sign. 111 doubt rows: 83 changed + 2 changed (moderate) + 23 confirmed + 3 undecided = 111. 63 other rows: 32 changed + 1 changed (moderate) + 30 confirmed = 63. 141 token edits = 174 - 30 confirmed slips - 3 undecided. By change: QQ? to RH 59, `=?` to `=` 20, DQ to ZH 18, DQ? to ZH 18, `#` to `.` 3, VQ to ZH 2, 4R to 4U 2, HASH to H 2, `=?` to `.` 2, 4L to 4R 2, QQ? to SQ 2, and one each 4R to 4L, 4L to 4U, MM to THREE, 4R? to 4L, OL? to CC PLUS, H? to ST2, HASH? to H, `[...1]` to ST2; doubt marks removed on 4L?, 4U?, FL?.
4. `BLIND_D_pass2.tsv` frozen (md5 + sha256 + `date -u` in one command, `FREEZE_pass2_D.txt`) and stamped before decoding. The first-pass rows were decoded at setup (`D_v2.tsv`, `D_v31_firstpass_raw.tsv`) only to tie judged letters to signs (judge stream = v2 decode on 244/244 lines).
5. Decode with the frozen key_v3.1 (`decode_v3.py` checks its md5). R1 fires on 2 signs, both left undecided on the image (28 L14, 29 L21); otherwise the letters equal key_v2.
6. Reading and count; count frozen and stamped; then this note, the reading and the translation.

## Shape calls in this hand (from the check)

- z = a stem with a crossbar carrying a small triangle on its left, the stem running below ('zum' 20.01 and 20.03, 'setze' 20.18; written DQ 18 times, DQ? 18, VQ 2). The d (DQ) is a stem with a loop on the left and no crossbar ('dunne' 20.07); the q (VQ, 'quartir' 20.03) is a triangle centred on a stem. Labelled ZH, as batch L.
- w = a slanted box with a bar (barred rhombus, RH): 59 of the 63 QQ? (the reader's own note "QQ/RH"); 2 are upright plain boxes (SQ, a: 'halte' 28.01 moderate, 'sandt' 29.13); 2 undecided. 'weiten' 20.15 is a plain 3 (THREE), written MM, with a barred rhombus written above it.
- The three 4s: u = closed printed 4, the diagonal meets the stem top, straight blunt stem ('dunne', 'thue', 'mercurium' 24.18, 'heunder' 24.14); l = open 4, the diagonal apart from the stem top ('golt', 'christallen', 'hinderstellige'); r = kite 4, closed to a point below with a slanting tail ('durch' 20.02, 'oder' 20.03, 'mercurium' 26.16, 'mercurius' 28.03). The reader wrote 4R 290 times and 4L 208 times and never 4U unprompted.
- n = two posts with one bar (H), written HASH ('dunne', 'einem' 20.08, 'winnen' 28.17); the rt-like s (ST2) was written H? once ('zusamen' 24.24).
- 'solches' 22.05: a circle with a cross inside (CC) and a separate plus (PLUS), written OL? (first pass 'solles', judged S).
- `=?` (22): a tick or dot at or just past the frame rule after the last sign. 20 are the run-on mark (the word continues on the next line: 'ein-em', 'dara-uf', 'qu-intum', ...); 2 are stops after a finished word (21.20 'ist', 22.20 after 'ist'). The 3 `#` (26.03, 26.16, 26.21) are closing flourishes (a hook over dots), end marks with no letter. These 25 marks were 25 of the first pass's 41 N units and sat in 25 of its 147 marked words (21 of them marked for the mark alone).

## Holes (22) and what blocks each

The hand's own form, seen on the image (19). Blocker: not-attempted: no image can change these; a reviewer's ruling on the hand's spelling could read some of them, which the first-pass judge did not allow:
- a letter left out (11): 20.04 'allerhochsen' (t), 21.15 'hinderselige' (t, l), 24.01 'seiget' (t), 24.07 'nichs' (t), 24.14 'heunder' (r), 25.03 'uiuiciret' (fi), 25.05 'hasu' (t), 25.07 'durc' (h), 25.09 'heaus' (r), 26.04 'hindersellige' (t), 28.06 'subile' (t).
- a letter added (4): 22.15 'uenedischnem', 27.21 'due', 28.23 'gradb' (an up-triangle, b), 29.18 'gradas'.
- another letter (3): 22.17 'dal' (das; a 4 run into the next d, not an s sign), 25.13 'uorrumpiren' (PHI for c), 27.14 'nwturliche' (moderate: a barred box, more upright than the page's rhombi).
- no sense (1): 23.15 'uol' (PHI LEO 4L as written; 'vol' or 'wol').

On a sign undecided on the image (3):
- illegible at the IIIF ceiling (2; a higher-resolution capture could settle them): 27.16 'mercurio' (4L?: a small +-like 4 whose diagonal is a hairline; l or r), 29.21 'hast' (QQ?: a slanted box with no clear bar; a or w).
- needs-physical-access (1; a brown stain over the part of the sign that decides): 28.14 'wirt' (QQ?: an upright box, its upper left under the stain; a or w).
- too-short: none.

19 + 2 + 1 = 22.

## Pages under 95% that a higher-resolution capture would help

- p.25 (91/96, need 92): all 5 holes are the hand's forms ('uiuiciret', 'hasu', 'durc', 'heaus', 'uorrumpiren'); a capture would not help. A reviewer's ruling that a word missing a letter may stand would pass it.
- No other page is under 95%. The 2 capture-type undecided words are on p.27 and p.29, both of which pass. The Wellcome IIIF service does not serve MS.309 above its native size (batch K, `K/IIIF_CEILING_K.md`).

## Files (all in `/home/claude/gsp/D/`)

- `RUN_RECORD.tsv` (every step, failures included), `FETCH_LOG.txt` (sha256 and md5 of the 10 scans).
- `doubts_D.tsv` (111: 89 signs + 22 `=?`), `slips_D.tsv` (145 judged letters tied to signs), `CHECK_DRAFT.tsv` (working rows by token index), `IMAGE_CHECK_D.tsv` (174 rows, the IMAGE_CHECK_L/O/G format with a crop column).
- `BLIND_D_pass2.tsv`, `FREEZE_pass2_D.txt`, `freeze_pass2/` (frozen copies and `stamps/`).
- `D_pass2_v31.tsv` (decode), `D_pass2_v2.tsv` (key_v2), `marked_D.tsv`, `manual_D.json`, `count_D_pass2.md`, `reading_D_pass2_body.md`, `FREEZE_count_D.txt`, `freeze_count/` (frozen copies and `stamps/`).
- `reading_D_pass2.md` (German, holes marked), `translation_D_pass2.md` (English, 22 holes marked, the first pass's modern glosses taken out), this note.
- `CROPS_D.tsv` (each `crop_*.png` by sha256, bytes, scan and IIIF region; the image files were deleted).
- `scripts/` (`doubts_slips_D.py`, `apply_D.py`, `marked_D.py`, `make_reading_D.py`, `linemap_D.py`, `sign_D.py`, `view.py`, `cmp.py`, helpers from G), `linemap.json`, `ref/` (read-only copies of the first-pass files, md5 in `ref_md5.txt`), `key_v3_1/` (frozen copy, md5 equal to its freeze).

## Stamps

- `freeze_pass2/stamps/` (label D2_pass2_transcription): manifest sha256 92dcf9b96901fa9077b36adaca054c01416f2629ef3eb8152b544c6a5043b669, RFC 3161 Sectigo 2026-12-04 13:03:59 UTC and FreeTSA 13:04:00 UTC; OpenTimestamps submitted (pending).
- `freeze_count/stamps/` (label D2_count): manifest sha256 c4937e9b68abf07f4ea992edd04ee27637de3482f4b0adf5511b68aadb0d2add, RFC 3161 Sectigo 13:06:37 UTC; FreeTSA's first reply was a rejection (server: "Error during serial number generation"), retried once on the same query, 13:06:48 UTC (`MANIFEST.freetsa_retry1.tsr`, in STAMP_LOG); OpenTimestamps submitted (pending).

## Corrections to frozen notes

Two notes in the frozen `IMAGE_CHECK_D.tsv` guess the word wrongly; the sign calls are unaffected: 24 L21 'waser' / 'was-ser' is 'wasche' (24.21, 'wa-sche'), and 29 L05 'w-erden' is 'worden' (29.05).

## Not done

No blind recheck of the shape calls (the z call carries 38 words and is the one to recheck blind, as batch O's k call was); no person has checked any of it; the class of pp.20-29 stays "decoded, not read" until the maintainers record a reading_review. Unmarked first-pass words were compared with the pass-2 decode by script (one changed: 'solles' to 'solches'); unmarked words with a letter left out that the first-pass judge let stand were not searched for. Nothing was posted, pushed or emailed.
