# Second pass, batch I (pp.80-89; 4 Dec 2026): 1073 of 1133 words = 94.70%, fails by 4 (strict)

Malcolm McBratney (Brisbane), working with Claude (Anthropic). AI session only; no person has checked the signs, the German or the English. Second pass, same method as batches D, E, F, G and J (4 Dec 2026). The figures of record (first pass, `blind/p20-178/I/`, judge strict letters 5643/5880 = 95.97%) are unchanged, and the frozen first-pass `BLIND.tsv` is unchanged (md5 bb8477ab53363e7ec478b58fdb10f047 before and after). **The labels were known to the image reader, so the image check is not blind.**

## Bottom line

- Strict count (corrected): **1073 / 1133 = 94.70%**. Need ceil(0.95 x 1133) = ceil(1076.35) = 1077. **4 short: fails.**
- The first frozen count said 1075 / 1133 = 94.88% (2 short). A check after that freeze found two read words that are not words (83.08 feistikuit, 89.20 elixbr: pass 1 had corrected one letter and left another as decoded, and the auto rule took them back). Both are holes in the corrected count, frozen and stamped separately. The first freeze is kept as made.
- 5 of 10 pages reach 95%: pp.81, 82, 85, 87, 88. p.89 is 1 short, p.86 3, p.83 4, pp.80 and 84 5.
- Not strict (the 8 strict-only holes read): 1073 + 8 = 1081 / 1133 = 95.41%, passes (4 over).
- The count rests heavily on one shape call: SIG + 7 for the reader's ARW ("de"). 77 read words rest on it; without it the batch falls to 87.91%. The k call (18 rows, 17 words) and the x call (10 rows, 7 words) each also decide it.
- 19 holes stand on signs undecided on the full-size image. Reading them would give 1092 / 1133 = 96.38%. On p.89 (1 short) any one of three would pass the page.
- Two holes (82.08 dicker, 82.15 silber) rest on frozen line-start calls that look wrong on a second look after the freeze. They are not image-limited: a fresh blind look at the same scan would settle them.

## Steps (RUN_RECORD.tsv has each step, with failures)

1. **Fetch**
   - Scans 0073-0082, Wellcome IIIF `full/full`, plain GET one at a time, 1 s apart, no retries, all HTTP 200.
   - Sizes 3163-3366 x 5250 px (native). sha256 and md5 in `FETCH_LOG.txt`.
   - Scans deleted after the pass, after re-hashing (10 of 10 equal).
2. **Target list, built before any image was opened** (`targets_I.tsv` + `unknown_I.tsv`):
   - **Judge format.** I's `judge.tsv` writes `[x]` = E, `*word` = whole word N, `_` / `#` = N unit. That is D's format (with `*` for D's `!`), not F's `reading<decoded>`. So `slips_F.py` was not reused; `scripts/slips_I.py` is `doubts_slips_D.py` with `*`. Its E and N equal the judge's columns on every line (E 186, N 46 letters + 5 units = 51).
   - Every doubt-marked sign: 61 (`doubts_I.tsv`).
   - Every sign inside a judged slip: 232 (186 E + 46 N letters, `slips_I.tsv`).
   - 23 signs are both, so 61 + 232 - 23 = 270 signs.
   - Kohn-sheet signs not yet checked on an image: the one UPA (89 L15, kind `rare`): 270 + 1 = 271 targets.
   - Every `#` / judged-N unit with no letter token: 4 tokens = 5 units (80 L03 `[...]`, 85 L14 `#`, 85 L15 `#`, 89 L01 `[...2]`): 46 + 5 = 51 = the judge's N.
   - `=?` marks: 0 in batch I.
3. **Image check** (`IMAGE_CHECK_I.tsv`, 271 rows; `IMAGE_CHECK_I_unknown.tsv`, 4 rows; calls in `overrides_I.tsv`, merged by `scripts/build_check_I.py`).
   - **Line map** (`scripts/linemap_I.py`): the frame-rule pixels are masked before the line profile, so L01 (just under the top rule) and the last line are kept apart from the rules. Pictures on pp.82, 86, 87 and 89 were mapped by hand (`scripts/linemap_fix_I.py`). On rectos the right rule near x = 2950 is the page edge; the text rule (about 2300) was used.
   - **Line 1 and the last line, every scan**: strips of L01 and the last line matched their BLIND rows on all 10 scans (20 of 20; `crop_I_chk_fl_1/2`). p.82 L21 merged with the lower rule and was set by hand.
   - **Sign level**: every target was seen on a sign-level crop at native resolution x 1.3, from `scripts/sign_I.py` (`sign_D.py` adapted: x by token share of the line's ink extent), in sheets by page. 64 targets were also zoomed at x 2.4-2.6. **None was checked at strip scale only.** Of the 136 changed signs, 33 were also zoomed; 103 were called on the x 1.3 sign crop. Of the 16 undecided, 12 were zoomed. The x estimate missed its sign 5 times; each was redone with a pixel shift.
4. **Freeze before decode**: `BLIND_I_pass2.tsv` (`scripts/apply_I.py`, `apply_F.py` with `#` units): 182 token edits = 136 sign changes (1 deletion, 57 moderate) + 41 doubt marks removed + 3 doubt marks added on undecided slip signs + 2 unknown-unit deletions (the brackets). `FREEZE_pass2_I.txt` (md5 + sha256 + date -u in one command, 2026-12-04T13:44:07Z), stamped as `stamp_I2_pass2/`.
5. **Decode**: key_v3.1, unchanged (`decode_v3.py` checks its own md5s), giving `I_pass2_v31.tsv`. `--v2` differs on one line: R1 reads the confirmed QQ of 80.02 qor-tauit as w.
6. **Reading and count**:
   - `scripts/marked_I.py` (`marked_G.py`, since I's reading uses G's superscript format, plus F's plaincheck and a whole-word check) gives `marked_I.tsv` (189 marked words, 125 auto-resolved, 1 loose) and `plaincheck_I.tsv` (2 plain words not found, both broken over a page end: read).
   - `scripts/make_reading_I.py` (`make_reading_G.py` logic with strict holes, keyed by note number) with `manual_I.json` gives `count_I_pass2.md`. That count was frozen as `FREEZE_count_I.txt` (13:47:35Z) and stamped as `stamp_I2_count/`. Its first run stopped on guessed note numbers; fixed.
   - **Correction after that freeze**: two non-words read (see Bottom line). `manual_I_corr.json` adds 2 scribal holes. `scripts/make_reading_I_corr.py` gives `count_I_pass2_corr.md` and `reading_I_pass2_body_corr.md`. These were frozen as `FREEZE_count_I_corr.txt` (13:48:29Z) and stamped as `stamp_I2_count_corr/`, before this file, the reading and the translation were written.
   - An independent recount from the body gives the same totals (1133 words, 58 holes in the first body). Every read word is found in the pass-2 decode of its line and the next.
7. **Written after the count freezes**: `sensitivity_I.tsv` (`scripts/sensitivity_I.py`), this file, `reading_I_pass2.md`, `translation_I_pass2.md` and `CROPS_I.tsv`.

## Project check tool

`wt-gerlach/docs/_check_reading.py --file reading_I_pass2.md`: sentences 276, clean 85, clean share 0.308, hole rate 0.297 (first-pass `reading.md`: 424, 244, 0.575, 0.177). Not comparable as it stands. The second-pass file lists every hole under each page (counted as text), and its line breaks split sentences. The first-pass file carries notes and Latin glosses. The tool's figure is not used for the count.

## Image check result

**Rows by class** (271 in all):

| Class | Rows |
|---|---|
| doubt-confirmed | 15 |
| doubt-confirmed-moderate | 26 |
| doubt-changed-moderate | 7 |
| doubt-undecided | 13 |
| slip-confirmed | 73 |
| slip-confirmed-moderate | 4 |
| slip-changed | 79 |
| slip-changed-moderate | 50 |
| slip-undecided | 3 |
| rare-confirmed (UPA) | 1 |

- **Doubt-marked signs**: 15 + 26 + 7 + 13 = 61.
- **Slip-only signs**: 73 + 4 + 79 + 50 + 3 = 209 = 232 - 23.
- **Total**: 61 + 209 + 1 = 271.
- **Signs changed**: 7 + 79 + 50 = 136, of which 7 + 50 = 57 are moderate. 1 is a deletion.
- **Signs undecided**: 13 + 3 = 16, plus the two unknown tokens left as unknown (80 L03 hook at the frame; 89 L01 two struck signs under blotted interlinear signs).
- **Unknown units**: the two `#` of p.85 are round brackets "(" and ")" (punctuation, removed). The first pass had printed them as two [?] words; they are left out of the count as not-words.

**Changes by kind** (136): ARW -> SIG SEVEN 82; ARW -> OAR 13; SIG -> ARW 10; 4L -> 4X 8; OL -> OAR 5; SIX -> SIG 4; H -> HASH 2; ARW -> ARW SEVEN 2; one each: SEVEN -> deleted (part of a 4X), HASH -> 4X, HASH -> H, SEVENX? -> SEVEN, ARW -> OL SEVEN, ARW -> SIG, ARW -> SIG NINE, THE -> CC, EUR -> EPS, QQ -> SEVENX.

Sum: 82 + 13 + 10 + 8 + 5 + 4 + 2 + 2 + 8 x 1 = 136.

**Shape calls** (no key value changed; labels only):
- **SIG + 7 = de** (82 rows). The reader wrote ARW for an o with a steep rising tail followed by a separate 7. This hand's ARW (g) is an o joined by a level bar to a flat-topped 7 ('steiget', 'geniti', 'gen' on p.80, zoom). The calls give den, der, dem, des, anders, werden, wider, sondern, deinde, debet, lapidem, demonstriret, destructionem, decoctionem, denigratam, gaude and others. They clear the judge's 104 "g for de" E letters, the key-level fault named in its notes. Where the reader's ARW was joined o + 7 and another 7 followed, it is ARW SEVEN (gemach, geburliche). In the coagul- family (10 rows) the reader's SIG is the joined ARW (g).
- **k (OAR)**, 18 rows. On a comparison sheet of this hand, OL (l) is a small symmetric cross on a level arm that runs on ('illum'). The k is an arm ending in a tall stroke, peaked above and running below the line ('werck'). This gives kunst, dicker, steckest, keine, kunde, kurtze, kompt, kopf, kommen, wirckt, gewircket, trucknem, erkleren, gnugcksam and kegen.
- **x (Jupiter-like 4X)**, 10 rows. A 2/7-like curve on a flat base crossed by a stem; the reader wrote 4L (or split it as SEVEN? + 4L?, or #). This gives artifex, fix, complexion, exteriora (x3), commixtio, elix- and ex (84.04, in a hole). Kohn's x had not been seen in the text before.
- **Others**: 89.11 apparere (QQ -> SEVENX, same shape as the p before it); 86.02 angezeiget (EUR -> EPS, z); 84.26 fac (THE -> CC); 82.13 oleum (ARW -> OL SEVEN); 87.14 continuando (ARW -> SIG NINE, on the frame rule); 81.05 quodlibet, 81.19 und, 80.15 der, 80.16 der (SIX -> SIG).
- **UPA (Kohn's y)**: 89 L15 'uary' is a clear upward arrow, confirmed on the image.
- **Confirmed as the hand wrote them**: qor-tauit (the barred 3, q, for p; R1 then reads w), iterunque, coctwon, nacht, geschwnnde, cirlels (o+ for k), coreoralisch, nihill, aliudt, ebnige, dar (x3), schwewell, occultire, emim, quot, bontemperata, qua, ned, grae, twnctura, wirme, wirm, feistikuit (4U for e), elixbr (THE for i), and the letters left out (g=horet, manif=estur, argnti, ign, frigidas, umbsch=wef, gl=b, ag=ns).

**After the freeze (recorded, not applied)**: two line-start calls were made with the judge line's '[g]r' in view and gave 'der' where the word continues the line above. 82 L09 sign 0 (dic|ker) looks on a second look like OAR + 7. 82 L16 sign 0 (sil|ber) looks like a blotted circle (THE?) + 7. Both words stay holes. A later pass should recheck them blind.

## Count, per page (strict, corrected; first-pass word breaks; need = ceil(0.95 x words))

| Page | Words | First pass: marked / read | Second pass: holes / read | Need | 95% |
|---|---|---|---|---|---|
| p.80 | 144 | 31 / 144 - 31 = 113 (78.5%) | 12 / 144 - 12 = 132 (91.7%) | 137 | no, 5 short |
| p.81 | 118 | 23 / 118 - 23 = 95 (80.5%) | 5 / 118 - 5 = 113 (95.8%) | 113 | yes |
| p.82 | 101 | 16 / 101 - 16 = 85 (84.2%) | 3 / 101 - 3 = 98 (97.0%) | 96 | yes |
| p.83 | 129 | 31 / 129 - 31 = 98 (76.0%) | 10 / 129 - 10 = 119 (92.2%) | 123 | no, 4 short |
| p.84 | 116 | 15 / 116 - 15 = 101 (87.1%) | 10 / 116 - 10 = 106 (91.4%) | 111 | no, 5 short |
| p.85 | 120 | 18 / 120 - 18 = 102 (85.0%) | 4 / 120 - 4 = 116 (96.7%) | 114 | yes |
| p.86 | 99 | 18 / 99 - 18 = 81 (81.8%) | 7 / 99 - 7 = 92 (92.9%) | 95 | no, 3 short |
| p.87 | 94 | 10 / 94 - 10 = 84 (89.4%) | 1 / 94 - 1 = 93 (98.9%) | 90 | yes |
| p.88 | 119 | 15 / 119 - 15 = 104 (87.4%) | 3 / 119 - 3 = 116 (97.5%) | 114 | yes |
| p.89 | 93 | 10 / 93 - 10 = 83 (89.2%) | 5 / 93 - 5 = 88 (94.6%) | 89 | no, 1 short |
| All | 1133 | 187 / 1133 - 187 = 946 (83.50%) | 60 / 1133 - 60 = 1073 (94.70%) | 1077 | **no, 4 short** |

**Totals.**
- Words: 144 + 118 + 101 + 129 + 116 + 120 + 99 + 94 + 119 + 93 = 1133. That is the first-pass reading's 1135 words less the 2 bracket not-words of p.85 (122 - 2 = 120).
- Holes: 12 + 5 + 3 + 10 + 10 + 4 + 7 + 1 + 3 + 5 = 60.
- Read: 1133 - 60 = 1073. 1073 / 1133 = 0.94704 = 94.70%.
- Need: ceil(0.95 x 1133) = ceil(1076.35) = 1077, so 4 short.

**Per-page needs**: 136.8 -> 137; 112.1 -> 113; 95.95 -> 96; 122.55 -> 123; 110.2 -> 111; 114.0 -> 114; 94.05 -> 95; 89.3 -> 90; 113.05 -> 114; 88.35 -> 89.

**First frozen count** (`count_I_pass2.md`): the same, except p.83 at 9 holes (120/129) and p.89 at 4 holes (89/93, passes). That gives 58 holes and 1075 / 1133 = 94.88%, 2 short.

**First pass**: on its own marks (every ⟨corrected⟩, [?] and printed-as-decoded word with a note), less the 2 bracket words. Marked words: 31 + 23 + 16 + 31 + 15 + 18 + 18 + 10 + 15 + 10 = 187. Read: 1133 - 187 = 946 = 83.50%. Gain: 1073 - 946 = 127 words. The judge's figure for I was 5643/5880 = 95.97%; that is a letter count, not a word count.

**Word-count rule**: as batches E, F, G, J, K, L, O. Words are the first-pass reading's words, and a word broken at a line end counts once. Clear script and `(word continued above)` are not words. The two brackets are left out (as batch D's full stop).

**Read by manual decision** (7, in `manual_I.json` with reasons): 80.28 artifex, 82.20 wergck (the hand's -gck, as batch F), 83.15 umbgangen (the decode's word; pass 1 supplied umbfangen), 86.11 sande, 87.10 de, 88.10 kegen (Early New High German form of gegen), 89.01 in.

## Sensitivity (each count is of words read in the 1073; `sensitivity_I.tsv` lists the words)

Method: the class's changed rows are set back to the first-pass labels, re-decoded, and the read words no longer found in the decode are counted. The baseline loses 0.

| Case | Arithmetic | Result |
|---|---|---|
| Not strict (the 8 strict-only holes read) | 1073 + 8 = 1081 / 1133 | 95.41% (passes, 4 over) |
| First frozen count, as frozen | 1075 / 1133 | 94.88% (fails, 2 short) |
| Without the 51 words resting on a moderate call (57 rows) | 1073 - 51 = 1022 / 1133 | 90.20% (fails, 55 short) |
| Without the 77 words resting on SIG + 7 = de (82 rows) | 1073 - 77 = 996 / 1133 | 87.91% (fails, 81 short) |
| Without the 17 words resting on the k call (18 rows) | 1073 - 17 = 1056 / 1133 | 93.20% (fails, 21 short) |
| Without the 7 words resting on the x call (10 rows) | 1073 - 7 = 1066 / 1133 | 94.09% (fails, 11 short) |
| Without the z call (1 row: angezeiget) | 1073 - 1 = 1072 / 1133 | 94.62% |
| Without the p call (1 row: apparere) | 1073 - 1 = 1072 / 1133 | 94.62% |
| q call | no read word rests on a QQ | - |
| The 2 spelling reads (wergck, kegen) as holes | 1073 - 2 = 1071 / 1133 | 94.53% |
| All 7 manual reads as holes | 1073 - 7 = 1066 / 1133 | 94.09% |
| The 2 frozen-call holes read (dicker, silber) | 1073 + 2 = 1075 / 1133 | 94.88% |
| Those 2 and not strict | 1073 + 2 + 8 = 1083 / 1133 | 95.59% (passes) |
| All 19 undecided-sign holes read (upper bound for a better image) | 1073 + 19 = 1092 / 1133 | 96.38% (passes) |

**Not strict, per page**: p.83 becomes 121/129 (need 123), p.84 108/116 (need 111), p.86 93/99 (need 95). All three still fail.

## Holes (60), with what blocks each

**Illegible at IIIF ceiling** (sign undecided on the full-size image) (19):
- 80.03 generatio: hook at the frame + SIG for a
- 80.13 dicker: under an ink blot
- 80.18 ob: last sign at the rule, THE or EIGHT
- 80.19 etwas: last sign on the rule
- 81.03 quam: on the rule, H or #
- 81.08 corporis: on the rule
- 82.11 zusamen: cut by the rule
- 83.02 uorscheidene: blotted, corrected
- 83.25 occultirt: blotted circle
- 83.28 herfur: under a blot at the rule
- 84.09 occulto: blotted circle with a bar
- 84.13 dicit: filled circle
- 84.13 manifestum: on the rule
- 86.05 schalen: half hidden by the rule
- 86.11 lichten: 8/theta open at the top
- 86.15 sonder: smeared
- 89.01: two struck signs under blotted interlinear signs (2 holes)
- 89.13 terram: closed 4 with an extra stroke

**Scribal form, checked** (signs confirmed on the image; the hand writes another form) (28):
- portauit (qortauit; R1 then reads w)
- iterumque
- coction
- wegen
- nicht
- geschwinde
- cirkels
- corporalisch
- nihil
- aliud
- einige
- der (x3)
- schwefell
- philosophorum (ex=ilosophorum, moderate)
- feistikeit
- occultare
- enim
- quod
- contemperata
- que
- nec
- grau
- tinctura
- werme
- werm
- elixir

**Strict** (the hand leaves out a letter) (8):
- 83.09 gehoret
- 83.26 manifestatur
- 84.05 argenti
- 84.25 igne
- 85.04 frigiditas
- 85.20 umbschweif
- 86.10 gelb
- 88.16 agens

**Frozen sign call in question** (2):
- 82.08 dicker
- 82.15 silber

**Not attempted** (no sense found) (3):
- 86.01 describir
- 86.06 alleintzlich
- 89.01 treu=gs

| Blocker | Holes |
|---|---|
| illegible at IIIF ceiling | 19 |
| needs-physical-access | 0 |
| scribal form, checked | 28 |
| strict | 8 |
| frozen sign call in question | 2 |
| not-attempted | 3 |
| key rule | 0 (R1 also fires on 80.02, already a scribal-form hole) |
| too-short | 0 |

19 + 28 + 8 + 2 + 3 = 60.

## Pages a higher-resolution capture would help

- **p.89 (scan 0082), 1 short**: L01 the two struck signs and the blotted interlinear signs above them; L13 'terram' (sign 17). Any one read passes the page.
- **p.86 (scan 0079), 3 short**: L05 'schalen' (last sign under the right rule), L11 'lichten' (sign 2), L15 'sonder' (sign 22, smeared). All three are needed.
- **p.83 (scan 0076), 4 short**: L02 'uorscheidene' (sign 9), L25 'occultirt' (sign 14), L28 'herfur' (sign 21). Not enough alone; with the two strict holes read it would be 124/129, which passes.
- **p.80 (scan 0073), 5 short**: L03/L04 'generatio' (hook at the frame), L13 'dicker' (blot), L18 'ob' and L19 'etwas' (at the rule). Not enough alone (4).
- **p.84 (scan 0077), 5 short**: L09 'occulto', L13 'dicit' and 'manifestum'. Not enough alone (3).
- **Passing pages with image-limited holes**: p.81 (scan 0074) L03 'quam', L08 'corporis'; p.82 (scan 0075) L11 'zusamen'.
- **Not image-limited**: p.82 L09 sign 0 and L16 sign 0 need only a fresh blind look at the existing scan. The scribal and strict holes would not change with a better capture.
- Four undecided signs were not zoomed beyond the x 1.3 sign crop: 80 L19, 81 L03, 81 L08 and 83 L28, all at the right frame rule. A zoom at the IIIF ceiling should be tried before a new capture is asked for.

## Freezes and stamps

| Freeze | File, hash and time | Stamp |
|---|---|---|
| Transcription | `FREEZE_pass2_I.txt`: BLIND_I_pass2.tsv (md5 and sha256 in the file), 2026-12-04T13:44:07Z | `stamp_I2_pass2/`: manifest sha256 e869bf2f7bd5c1d1da263f164f9e74b77a87976e66064ea7ade2b33794769735 (57 files). RFC 3161 Sectigo 13:44:07 and FreeTSA 13:44:08 UTC. OpenTimestamps submitted (pending) |
| Count (first) | `FREEZE_count_I.txt`: count_I_pass2.md, 2026-12-04T13:47:35Z | `stamp_I2_count/`: manifest sha256 1aeef6c19680b2023fcd0f5560f14d2c8a4a1c4260124006d95770ac31673f53 (73 files). RFC 3161 Sectigo and FreeTSA 13:47:35 UTC. OpenTimestamps submitted |
| Count (corrected) | `FREEZE_count_I_corr.txt`: count_I_pass2_corr.md, 2026-12-04T13:48:29Z | `stamp_I2_count_corr/`: manifest sha256 42636c0f9236314f7f5c02b3ce8bb487ba033576f31119201d85d4affe2d806c (87 files). RFC 3161 Sectigo 13:48:29 and FreeTSA 13:48:30 UTC. OpenTimestamps submitted |

Each stamp is in its own folder. Each was renamed from `stamps/` before the next was made, so nothing was overwritten.

## Crops

- 479 image files (88,945,393 bytes) are listed in `CROPS_I.tsv` by sha256 and bytes, with scan and IIIF region (637 region rows) and a rebuild URL of the form `https://iiif.wellcomecollection.org/image/b19695561_<scan>.jp2/<x,y,w,h>/full/0/default.jpg`.
- Of those, 472 are in crops/: sign crops, sign sheets (composites of the listed sign crops), line strips, first/last checks and one post-freeze composite. 7 are overview previews.
- All image files and the 10 scans were deleted after the pass. `crops/regions.tsv` is kept.

## Not done

- No blind recheck of the 136 changed signs. The SIG + 7 call (82 rows, 77 words), the k call (18, 17) and the x call (10, 7) each decide the count.
- 103 of the 136 changed signs were called on the x 1.3 sign crop, not a separate zoom.
- The two post-freeze doubts (82 L09, 82 L16) are not applied.
- No fresh judge of the German. No person has checked any of it.
- The class of pp.80-89 stays "decoded, not read" (first pass of record) until the maintainers record a reading_review.
