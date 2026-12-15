# Second pass, batch F (pp.40-49; 4 Dec 2026): 796 of 830 words = 95.90%, passes (strict)

Malcolm McBratney (Brisbane), working with Claude (Anthropic). AI session only; no person has checked the signs, the German or the English. Second pass, same method as batches G, J and E (4 Dec 2026). The figures of record (first pass, `blind/p20-178/F/`, judge strict letters 3937/4436 = 88.8%) are unchanged, and the frozen first-pass `BLIND.tsv` is unchanged (md5 4a8d4d29e363ce93cf60a77b11ac29ca before and after). **The labels were known to the image reader, so the image check is not blind.**

p.43 and p.47 were two of the ten pages drawn for the key_v3 fresh-page test (`second_pass_2026-12-04/test/TEST_PAGES.tsv`), and 41 of that test's 56 fixes were on these two pages (R3 and R4, one reader). The test used the first-pass rows and the first-pass judges' verdicts. This pass re-reads both pages on the images and does not change the test or its figures. key_v3.1 is not changed (R3: every F 4R = u; R4: every F MM = s), and both rules fire here as in the test.

## Bottom line

- Strict count: **796 / 830 = 95.90%**. Need ceil(0.95 x 830) = ceil(788.5) = 789. **7 words over: passes.**
- 7 of 10 pages reach 95%. p.44 (77/82), p.48 (83/88) and p.49 (41/44) are each 1 short.
- Not strict (the 4 strict-only holes read): 796 + 4 = 800 / 830 = 96.39%.
- The pass is narrow and rests on three shape calls made by a reader who knew the labels, none rechecked blind: the barred 3 = q (18 read words), the o with a rising pointed arm = k (21) and the curled 4 = x (10). Without any one of them the batch fails (see Sensitivity). It also rests on reading the hand's single-for-double consonants and its -gck endings as spelling (19 words).
- 8 holes rest on signs undecided on the full-size image. A better capture could settle them; on p.48 (1 short) three of its five holes are of this kind.

## Steps (RUN_RECORD.tsv has each step, with failures)

1. **Fetch**: scans 0043-0052, Wellcome IIIF `full/full`, plain GET one at a time, 1 s apart, no retries, all HTTP 200. Sizes 3138-3296 x 5250 px (native; the IIIF ceiling). sha256 and md5 in `FETCH_LOG.txt`. Scans deleted after the pass; hashes kept.
2. **Target list, built before any image was opened** (`targets_F.tsv` + `unknown_F.tsv`):
   - every doubt-marked sign: 145 (`doubts_F.tsv`);
   - every sign inside a judged slip: 495 (`slips_F.tsv`: 420 E + 75 N letters tied to their signs). F's `judge.tsv` writes a slip as `reading<decoded>` and a whole-N token as `[decoded:N]`, so E's `slips_E.py` could not be reused as it stood. `scripts/slips_F.py` aligns each line by Levenshtein (JUDGE_NOTES rule 2) against the key_v2 decode (`F_v2.tsv`); its E and N equal the judge's columns on every line;
   - 99 signs are both, so 145 + 495 - 99 = 541 signs;
   - every judged-N unit with no letter token: 4 (`unknown_F.tsv`, the `_` units of the decode, BLIND `[...1]`): 75 + 4 = 79 = the judge's N. Batch E missed these until after its freeze; here they were checked before it.
3. **Image check** (`IMAGE_CHECK_F.tsv`, 549 rows: the 541 targets + 8 signs changed outside the list; `IMAGE_CHECK_F_unknown.tsv`, 4 rows; calls in `overrides_F.tsv`, merged by `scripts/build_check_F.py`). Native-resolution line strips of every cipher line (4 lines a crop), and zooms where a strip did not settle a sign.
   - **Line 1 against L01, every scan**: line 1 merged with the top frame rule on pp.40, 42 and 45 and was inserted by hand; the last line merged with the lower frame on pp.40, 43 and 45. pp.44, 46, 47 and 49 (pictures: Sol, Leo, the flask) were mapped by hand. Strip 1 matched the L01 tokens on all ten scans.
4. **Freeze before decode**: `BLIND_F_pass2.tsv` (`scripts/apply_F.py`, extended for the unknown units): 167 token edits = 81 sign changes (4 deletions, 53 moderate) + 83 doubt marks removed + 3 unknown-unit edits. `FREEZE_pass2_F.txt` (md5 + sha256 + date -u in one command, 2026-12-04T13:19:03Z). Stamped as `stamp_F2_pass2/`.
5. **Decode**: key_v3.1, unchanged (`decode_v3.py` checks its own md5s), giving `F_pass2_v31.tsv`. `--v2` differs, as it should: R3 and R4 fire on F.
6. **Reading and count**:
   - `scripts/marked_F.py` (marked_E.py plus F's 36 "kept as decoded" words as marked words) gives `reconcile_F.tsv` (359 marked words, 294 auto-resolved) and `plaincheck_F.tsv`.
   - A stricter whole-word check found 4 loose auto-resolutions (the decode gives magck, geuolgett, dingck, gehorigck); these were settled by manual decision.
   - `scripts/make_reading_F.py` (make_reading_E.py with the strict_holes option and the additions in its docstring) with `manual_F.json` writes `count_F_pass2.md` and `reading_F_pass2_body.md`.
   - An independent recount from the body gives the same totals (830 words, 34 holes), and every read word is found in the pass-2 decode of its line and the next.
   - Frozen as `FREEZE_count_F.txt` (2026-12-04T13:22:28Z) and stamped as `stamp_F2_count/` before anything else was written.
7. **Written after the count freeze**: this file, `reading_F_pass2.md`, `translation_F_pass2.md` and `CROPS_F.tsv`.

## Image check result

**Rows by class** (549 in all):

| Class | Rows |
|---|---|
| doubt-confirmed | 82 |
| doubt-confirmed-moderate | 12 |
| doubt-changed | 28 |
| doubt-changed-moderate | 17 |
| doubt-undecided | 6 |
| slip-confirmed | 364 |
| slip-confirmed-moderate | 3 |
| slip-changed-moderate | 28 |
| slip-undecided | 1 |
| other-changed-moderate | 8 |

- **Doubt-marked signs**: 82 + 12 + 28 + 17 + 6 = 145.
- **Slip-only signs**: 364 + 3 + 28 + 1 = 396 = 495 - 99.
- **Outside the list**: 8, in judged slip words.
- 145 + 396 + 8 = 549.
- **Signs changed**: 28 + 17 + 28 + 8 = 81, of which 17 + 28 + 8 = 53 are moderate. 4 are deletions.
- **Signs undecided**: 6 + 1 = 7, plus 1 unknown unit (45.20) = 8.
- **Unknown units** (4):
  - 40.05: a struck-through circle, deleted;
  - 44.04: a paper stain, deleted;
  - 48.20: a # under a blot, giving 'mercurio' (moderate);
  - 45.20: undecided.

**How the 364 slip-confirmed rows were checked**: on the native-resolution strips, not one zoom each. 311 of them are the reader's 4R, the judge's r-for-u slip. On the strips they are the closed printed 4 with a flat foot (Kohn's u), which R3 already reads as u. The one kite 4 seen (48.03 'gereiniget') is kept as 4R, and R3 makes it a hole. The other 53 are the hand's own forms (o for e in vor-, t for d, a for i, and the like).

**Shape calls** (no key value changed; label changes only):

- **The barred 3 = Kohn's q (QQ)**: 26 changes from the reader's SEVENX? ("7 with two crossbars"). On the strips it is a 3 with a flat top bar, a middle bar and a stem curving below, against the 7 with one crossbar (p) of 'perpe' on the same line (41 L02, zoom). It clears the judge's p-for-q slip ('quandam', 'quoniam', 'aquam', 'quia', 'inquit', 'quod', 'qui', 'aqua', 'quartir', 'aquositet'). Each QQ stands before a u sign under R3, so R1 keeps it q.
- **The o with a rising pointed arm = k (OAR)**: 23 changes, from ARW, SIG or OL. This is batch O's k call (confirmed blind there) and batch J's. It clears the judge's d/g-for-k slips: 'kunnst', 'kunst', 'kommen', 'klerlich', 'komen', 'bekommen', 'kulen', 'keller', 'kein', 'unkosten', and ck in 'entdecken', 'stucken', 'bedencken' (twice), 'dencken'. It also gives the hand's -gck endings: 'magck', 'wegck', 'dingck', 'wergck', 'fleisigck', 'gehorigck'.
- **The curled 4 = Kohn's x (4X)**: 11 changes, from 4L or G. These give 'extraneum', 'extraneam', 'maximus', 'complexio', 'ex' (44.08, 45.25, 49.03), 'yximidrius' (40.24), 'fixe' (46.04, the first pass's no-sense 'file') and 'fixum' (49.10). 45.11 'rex' replaces the first pass's 'vel', and 49.10 'fixum volatile facere' replaces its 'filium'.
- **SIG + 7 close = de**: 'leiden' (40.04), 'der' (40.21, the first pass's 'gr'), 'oder' (41.19).
- **Others**:
  - '42.16 sehen': a stroke that is the tail of a pi deleted, and a 7 added before the H;
  - '43.04 schreiben': an 8, not a 3;
  - '44.01 wollestu': C + PLUS is one OL;
  - '46.12 menschlichen': an interlinear plus (h);
  - '42.19 umb' + 42.20 'schweif' = umbschweif (# for H);
  - '41.21 arbeit': a 6;
  - '43.12 sich': a pi;
  - '45.25', '47.02', '48.17': a plain 7, not a barred one.
- **Confirmed as the hand wrote them**: vor- for ver- (uorantwort, uormeide, uorstendigck, uorenderunge, zuuorendern, uorendert), t for d (aliquot, quot twice, quotque, illut, aliquit), a for i (pramam, omnas, reduca), 'parobolen', 'hott', 'gnuck', and the four letters left out (unnatu=lichen, doc, qualificr=ter, tintura).

## Count, per page (strict; first-pass word breaks; need = ceil(0.95 x words))

| Page | Words | First pass: marked / read | Second pass: holes / read | Need | 95% |
|---|---|---|---|---|---|
| p.40 | 101 | 39 / 101 - 39 = 62 (61.4%) | 5 / 101 - 5 = 96 (95.0%) | 96 | yes |
| p.41 | 105 | 51 / 105 - 51 = 54 (51.4%) | 4 / 105 - 4 = 101 (96.2%) | 100 | yes |
| p.42 | 97 | 42 / 97 - 42 = 55 (56.7%) | 3 / 97 - 3 = 94 (96.9%) | 93 | yes |
| p.43 | 100 | 40 / 100 - 40 = 60 (60.0%) | 2 / 100 - 2 = 98 (98.0%) | 95 | yes |
| p.44 | 82 | 34 / 82 - 34 = 48 (58.5%) | 5 / 82 - 5 = 77 (93.9%) | 78 | no, 1 short |
| p.45 | 99 | 44 / 99 - 44 = 55 (55.6%) | 3 / 99 - 3 = 96 (97.0%) | 95 | yes |
| p.46 | 86 | 42 / 86 - 42 = 44 (51.2%) | 4 / 86 - 4 = 82 (95.3%) | 82 | yes |
| p.47 | 28 | 8 / 28 - 8 = 20 (71.4%) | 0 / 28 - 0 = 28 (100.0%) | 27 | yes |
| p.48 | 88 | 40 / 88 - 40 = 48 (54.5%) | 5 / 88 - 5 = 83 (94.3%) | 84 | no, 1 short |
| p.49 | 44 | 19 / 44 - 19 = 25 (56.8%) | 3 / 44 - 3 = 41 (93.2%) | 42 | no, 1 short |
| All | 830 | 359 / 830 - 359 = 471 (56.75%) | 34 / 830 - 34 = 796 (95.90%) | 789 | **yes, 7 over** |

**Totals.**

- Words: 101 + 105 + 97 + 100 + 82 + 99 + 86 + 28 + 88 + 44 = 830.
- Holes: 5 + 4 + 3 + 2 + 5 + 3 + 4 + 0 + 5 + 3 = 34.
- Read: 830 - 34 = 796. 796 / 830 = 0.95904 = 95.90%.
- Need: ceil(0.95 x 830) = ceil(788.5) = 789, so 7 over.

**Per-page needs**: 95.95 → 96; 99.75 → 100; 92.15 → 93; 95.0 → 95; 77.9 → 78; 94.05 → 95; 81.7 → 82; 26.6 → 27; 83.6 → 84; 41.8 → 42.

**First pass**: on its own marks (every ⟨corrected⟩, [?] and kept-as-decoded word). Marked words: 39 + 51 + 42 + 40 + 34 + 44 + 42 + 8 + 40 + 19 = 359. Read: 830 - 359 = 471 = 56.75%. Gain 796 - 471 = 325 words, most of it from key_v3.1 R3/R4 (the r-for-u and f-for-s mergers) and the q, k and x calls. The judge's letter figure for F was 3937/4436 = 88.8%; that is a letter count, not a word count.

**Word count rule**:
- As for batches E, G, J, K, L and O, words are the first-pass reading's words; a word broken at a line end counts once.
- '⟨zu entdecken⟩' (40.06) and '⟨zu verendern⟩' (44.11) are one cipher word each (no divider).
- The line '(joined to 46.05)' carries no word.
- Clear-script {Practicam}, {Sol}, {Leo} are not counted.

**Spelling decisions** (each a word read, listed in `manual_F.json` with its reason):
- **Single for double consonants (14)**: lasen, kunnst, geuolgett, ese (x2), necesaria, wisen (x2), masa, subtilisima, clarisima, weisen, posunt, fleisigck. The hand writes single consonants throughout (mitel, komen, zusamen are read as written in all batches). key_v3's R4 evidence already records that F's MM stands for s or ss, "the reading's spelling choice".
- **-gck endings (6)**: magck, wegck, fleisigck, dingck, wergck, gehorigck. These are read as the hand's spelling, as batch J (bestendigck) and batch O (wegck).
- **New readings by manual decision**: zue (40.16), der (40.21), unkosten (41.20), umb (42.19), draus (44.21, the reader's MM? read s by R4; the first pass had 'drauf'), rex, fixe, fixum, ex (45.25), mercurio (48.20).

**Sensitivity** (each count is of words read in the 796):

| Case | Arithmetic | Result |
|---|---|---|
| Not strict (the 4 strict-only holes read) | 796 + 4 = 800 / 830 | 96.39% (passes) |
| Without the 52 words resting on a moderate call | 796 - 52 = 744 / 830 | 89.64% (fails, 45 short) |
| Without the 18 words resting on the barred 3 = q call | 796 - 18 = 778 / 830 | 93.73% (fails, 11 short) |
| Without the 21 words resting on the o-with-arm = k call | 796 - 21 = 775 / 830 | 93.37% (fails, 14 short) |
| Without the 10 words resting on the curled 4 = x call | 796 - 10 = 786 / 830 | 94.70% (fails, 3 short) |
| The 14 single/double-consonant spellings as holes | 796 - 14 = 782 / 830 | 94.22% (fails, 7 short) |
| The 6 -gck endings as holes | 796 - 6 = 790 / 830 | 95.18% (passes, 1 over) |
| Consonants and -gck together (14 + 6 - 1 overlap, fleisigck = 19) | 796 - 19 = 777 / 830 | 93.61% (fails) |
| All 8 undecided-sign holes read (upper bound for a better image) | 796 + 8 = 804 / 830 | 96.87% (passes) |

- **Moderate-call words (52)**:
  - p.40: bne, leiden, magck, entdecken, ein, kunnst, kunst, kommen, der, wegck (10);
  - p.41: extraneum, oder, stucken, unkosten, arbeit, consistit (6);
  - p.42: extraneam, bedencken, sehen, umb, fleisigck (5);
  - p.43: klerlich, schreiben, dingck, komen, sich, zutregt, wergck, bekommen, verstandenn (9);
  - p.44: wollestu, bedencken, generat, ex, reinigen (5);
  - p.45: dencken, maximus, rex, complexio, ex (5);
  - p.46: fixe, menschlichen, kein (3);
  - p.47: geburende, weise (2);
  - p.48: gehorigck, kulen, keller, mittel, mercurio (5);
  - p.49: ex, fixum (2).
  - Sum: 10 + 6 + 5 + 9 + 5 + 5 + 3 + 2 + 5 + 2 = 52. Words in holes are not counted.
- **q-call words (18 read, from 26 QQ rows)**:
  - p.41: quandam, coequantem, quoniam, aquam, quia (41.11), quia (41.22), inquit (7);
  - p.42: quo (1);
  - p.44: plusquam (1);
  - p.45: quod, qui, quadam, aqua (4);
  - p.46: quia (1);
  - p.48: quartir, aqua, aquositet (3);
  - p.49: quod (1).
  - Sum: 7 + 1 + 1 + 4 + 1 + 3 + 1 = 18. Rows: 18 + 8 in holes (aliquot, quot 42.04, quotque x2, aliquit, qualificr=ter, propinquan, quot 49.02) = 26.
- **k-call words (21, from 23 OAR rows)**:
  - p.40: magck, entdecken, kunnst, kunst, kommen, wegck (6);
  - p.41: stucken, unkosten (2);
  - p.42: bedencken, fleisigck (2);
  - p.43: klerlich, dingck, komen, wergck, bekommen (5);
  - p.44: bedencken (1);
  - p.45: dencken (1);
  - p.46: kein (1);
  - p.48: gehorigck, kulen, keller (3).
  - Sum: 6 + 2 + 2 + 5 + 1 + 1 + 1 + 3 = 21. The other 2 rows are in holes (uorstendigck, gnuck).
- **x-call words (10, from 11 rows)**: extraneum, extraneam, ex (44.08), maximus, rex, complexio, ex (45.25), fixe, ex (49.03), fixum. The 11th row (40.24, yximidrius) is in a hole.
- **Not strict, per page**: p.44 becomes 78/82 and passes (need 78); p.48 and p.49 stay 1 short.

## Holes (34), with what blocks each

Blocker labels: **illegible at IIIF ceiling** (sign undecided on the full-size image), **needs-physical-access**, **not-attempted**, **too-short**, **scribal form, checked** (signs confirmed on the image, the hand writes another form; it stays a hole under the rule), **strict** (the hand leaves out a letter), **key rule** (the sign is seen, but frozen key_v3.1 reads it otherwise).

**Strict rule only (4):**
- 41.18 unnaturlichen (*unnatu=lichen*)
- 44.13 doch (*doc*)
- 46.15 qualificirter (*qualificr=ter*)
- 46.25 tinctura (*tintura*)

**Scribal form, signs checked on the image (18):**
- 40.04 verantwort (*uoran=twort*)
- 40.07 parabolen (*parobolen*)
- 40.11 vermeide (*uormeide*)
- 41.08 aliquod (*aliquot*)
- 42.04 quod (*quot*)
- 42.18 verstendig (*uorstendigck*)
- 42.18 gnug (*gnuck*)
- 43.11 verenderunge (*uorende=runge*)
- 44.06 quodque (*quotque*)
- 44.07 illud (*illut*)
- 44.11 zu verendern (*zuuorendern*)
- 44.16 hat (*hott*)
- 45.23 aliquid (*aliquit*)
- 46.14 verendert (*uorendert*)
- 48.24 primam (*pramam*)
- 49.02 quod (*quot*)
- 49.02 omnis (*omnas*, moderate)
- 49.05 reduci (*reduca*)

**Illegible at IIIF ceiling, sign undecided (8):**
- 40.23 philosophorum (*phwlosophorum*, THREE?, a 3 with a closed lower bowl)
- 41.14 itzo (*itzr*, EUR? over the margin rule)
- 45.20 directa (*direbta*, THE?, a blotted circle)
- 45.20 caliditate (the sign over the blot)
- 46.22 substantialischer (*surstantialischer*, EUR?, a loop over a cross)
- 48.17 sublimation (*sublimataon*, SIX?, a 6 or an open 8)
- 48.18 glantzigen (*glantr=igen*, EUR or epsilon at the margin rule)
- 48.24 propinquam (*propinquan*, H or # blotted at the margin rule)

**Not attempted (3):**
- 40.24 a Turba speaker's name (*yximidrius*; the judge's 'iximidrus' is unverified)
- 41.03 *asm* after the full stop
- 43.01 *faust* ("der faust dich uben"), no sense found

**Key rule (1):**
- 48.03 gereiniget (*geueiniget*): the 4 is a kite 4 (r by shape), but frozen key_v3.1 R3 reads every F 4R as u.

| Blocker | Holes |
|---|---|
| illegible at IIIF ceiling | 8 |
| needs-physical-access | 0 |
| scribal form, checked | 18 |
| strict | 4 |
| not-attempted | 3 |
| key rule (R3) | 1 |
| too-short | 0 |

4 + 18 + 8 + 3 + 1 = 34.

## Pages a higher-resolution capture would help

- **p.48 (scan 0051), 1 short**: L17 'sublimation', L18 'glantzigen' and L24 'propinquam' stand on undecided signs (blots and the margin rule). Reading any one of them would pass the page.
- **p.45 (scan 0048)**: L20 'directa' and 'caliditate' (blotted circle; a sign over an ink blot).
- **p.46 (scan 0049)**: L22 'substantialischer'.
- **p.40 (scan 0043)**: L23 'philosophorum'.
- **p.41 (scan 0044)**: L14 'itzo', the sign over the margin rule.
- **Not image-limited**: p.44 (1 short; four scribal forms and a strict omission) and p.49 (1 short; three scribal forms). A capture above the 3,296 px IIIF ceiling would not change them.
- Several undecided signs were seen only on the native strip, not on a zoom: 40 L23, 41 L14, 45 L20, 46 L22. A zoom at the IIIF ceiling should be tried before a new capture is asked for.

## Freezes and stamps

| Freeze | File, hash and time | Stamp |
|---|---|---|
| Transcription | `FREEZE_pass2_F.txt`. BLIND_F_pass2.tsv (md5 and sha256 in the file). Frozen 2026-12-04T13:19:03Z | `stamp_F2_pass2/`: manifest sha256 f576a51d16c2869ef0e565890e4fc14e2c572f39a262452d2582c63338596fc1 (55 files). RFC 3161 Sectigo and FreeTSA 2026-12-04 13:19:03 UTC. OpenTimestamps submitted (pending) |
| Count | `FREEZE_count_F.txt`. count_F_pass2.md (md5 and sha256 in the file). Frozen 2026-12-04T13:22:28Z | `stamp_F2_count/`: manifest sha256 88b8ea86520fe9107275a98eb0ccf71cc8a5d7f5c24cac2f59e41a42c0706d51 (69 files). RFC 3161 Sectigo and FreeTSA 2026-12-04 13:22:28-29 UTC. OpenTimestamps submitted (pending) |

Each stamp is in its own folder. The first was renamed from `stamps/` before the second was made, so nothing was overwritten.

## Crops

- Each `crop_*.png` (62 files, 44,623,657 bytes) is listed in `CROPS_F.tsv` by sha256, bytes, scan and IIIF region (223 region rows), with a rebuild URL of the form `https://iiif.wellcomecollection.org/image/b19695561_<scan>.jp2/<x,y,w,h>/full/0/default.jpg`. The 3 overlay previews are listed there too.
- All image files and the 10 scans were deleted after the pass. The scans were first re-hashed against `FETCH_LOG.txt` (10 of 10 equal).

## Not done

- No blind recheck of the 81 changed signs. The q call (26 signs, 18 read words), the k call (23, 21), the x call (11, 10) and the consonant/-gck spelling decisions (19 words) each decide the pass, and none has been rechecked blind for batch F. Batch O's blind recheck covers the k shape there, not these signs.
- The 364 slip-confirmed signs (311 of them R3's 4R) were checked at strip scale, not one zoom each.
- No fresh judge of the German. No person has checked any of it.
- The class of pp.40-49 stays "decoded, not read" (first pass of record) until the maintainers record a reading_review.
