# Second pass, batch E (pp.30-39; 4 Dec 2026): 724 of 747 words = 96.92%, passes (strict)

Malcolm McBratney (Brisbane), working with Claude (Anthropic). AI session only; no person has checked the signs, the German or the English. Second pass, same method as batches L, O, G and J (4 Dec 2026). The figures of record (first pass, `blind/p20-178/E/`, judge strict letters 3646/3750 = 97.23%) are unchanged, and the frozen first-pass `BLIND.tsv` is unchanged (md5 2445e8bbdab900cf6e22babeb9af2ddc before and after). **The labels were known to the image reader, so the image check is not blind.**

p.30 and p.32 were two of the ten pages drawn for the key_v3 fresh-page test (`second_pass_2026-12-04/test/TEST_PAGES.tsv`). That test used the first-pass rows and the first-pass judges' verdicts. This pass re-reads both pages on the images and does not change the test or its figures. No key_v3.1 rule fires on batch E (no QQ; R3-R5 name other batches), so the key's test result is not touched by anything here.

## Bottom line

- Strict count: **724 / 747 = 96.92%**. Need ceil(0.95 x 747) = ceil(709.65) = 710. **14 words over: passes.**
- 7 of 9 cipher pages reach 95%. p.32 (90/95, 1 short) and p.37 (62/68, 3 short) do not. p.39 has no cipher.
- Not strict (the 7 strict-only holes read): 724 + 7 = 731 / 747 = 97.86%.
- No hole rests on a sign undecided on the image. Every hole is the hand's own form, a letter the hand left out, or an unread word whose signs were confirmed. A better image would not change the count.
- The pass rests on two new shape calls, neither rechecked blind: the "dagger" 4R? = Kohn's z (36 read words) and the batch's "HASH" = Kohn's y (5 read words). Without the z call the batch is 92.10% (fails); see Sensitivity.

## Steps (RUN_RECORD.tsv has each step, with failures)

1. **Fetch**: scans 0033-0042, Wellcome IIIF `full/full`, plain GET one at a time, 1 s apart, no retries, all HTTP 200. Sizes 3107-3241 x 5250 px (native; the IIIF ceiling). sha256 and md5 in `FETCH_LOG.txt`. Scans deleted after the pass; hashes kept.
2. **Image check** (`IMAGE_CHECK_E.tsv`, 112 rows, one per sign, each with its reason and crop). It covers every doubt-marked sign (72, `doubts_E.tsv`) and every sign inside a judged slip (97, `slips_E.tsv`: 76 E + 21 N letters tied to their signs). 57 signs are both, so 72 + 97 - 57 = 112 (`targets_E.tsv`).
   - Line 1 was checked against the L01 tokens on every scan: the auto map was right on all nine cipher scans.
   - p.31 lost its L24 peak to the lower frame (not needed).
   - p.36 (larger heading hand) gave 22 of 23 lines; L16-L23 were set by hand.
3. **Freeze before decode**: `BLIND_E_pass2.tsv` (frozen BLIND.tsv with the check applied by `scripts/apply_E.py`; 86 token edits = 66 sign changes, 9 of them deletions, + 20 doubt marks removed on confirmation). `FREEZE_pass2_E.txt` (md5 + sha256 + date -u in one command, 2026-12-04T13:00:11Z). Stamped as `stamp_E2_pass2/`.
4. **Decode**: key_v3.1, unchanged (`decode_v3.py` checks its own md5s), giving `E_pass2_v31.tsv`. `--v2` gives a byte-identical file: no rule fires.
5. **Late check of the seven `#` signs** (logged as a gap): these are the judged-N units with no lettered token, so `targets_E.py` missed them. They were viewed on the images after the decode (`IMAGE_CHECK_E_hash.tsv`). Six are section-end flourishes; 34 L21 is an ampersand. No token was changed. The check only decides whether a `#` counts as a word.
6. **Reading and count**: `scripts/marked_E.py` gives `reconcile_E.tsv` (83 marked words of the first-pass reading, 47 auto-resolved) and `plaincheck_E.tsv` (every plain word is still given by the pass-2 decode). `scripts/make_reading_E.py` is the make_reading_J.py logic adapted to E's reading format, with `manual_E.json`. It writes `count_E_pass2.md` and `reading_E_pass2_body.md`. An independent recount from the body gives the same totals (747 words, 23 holes). Frozen as `FREEZE_count_E.txt` (2026-12-04T13:02:23Z) and stamped as `stamp_E2_count/` before anything else was written.
7. **Written after the count freeze**: this file, `reading_E_pass2.md`, `translation_E_pass2.md` and `CROPS_E.tsv`.

## Image check result

**Rows by class** (112 in all):

| Class | Rows |
|---|---|
| doubt-changed | 46 |
| doubt-changed-moderate | 6 |
| doubt-confirmed | 12 |
| doubt-confirmed-moderate | 8 |
| slip-changed | 14 |
| slip-confirmed | 25 |
| slip-confirmed-moderate | 1 |
| undecided | 0 |

- **Doubt-marked signs**: 46 + 6 + 12 + 8 = 72.
- **Slip-only signs**: 14 + 25 + 1 = 40. 72 + 40 = 112.
- **Signs changed**: 46 + 6 + 14 = 66, of which 6 are moderate.
- **Signs undecided**: 0.

**Shape calls** (no key value changed; label changes only):

- **The "dagger form" 4R? = Kohn's z (ZH)**: 43 changes, every dagger-form 4R? of the reader. The sign is an upright cross with the stem rising above the bar, a filled triangle under the bar on the left, and a pointed foot. The slanted kite 4R (r) of 'braun' (30 L01, zoomed beside it) and 'gerne' (35 L17) is a different shape. This is the "stem with crossbar and pointed foot" that batch L read as ZH (z). It clears the judge's recurring r-for-z slip (45 of 47 r-E's): zu, zehen, tzwen, setzen, gantze, uirzigck, untziam, erznei and the rest.
- **The batch's "HASH" = Kohn's y (Roman II, II)**: 8 changes. The sign is two level bars with two short posts between them, the posts not crossing the bars. It stands where the Latin wants y or i: 'chariophyllati', 'charyophillorum', 'leucoy', 'cheyri', 'ocymi', 'myrxhe'. It also gives the unread drug names 'amoraty' and 'tarnabady'. The heading II? (36 L17) is the same sign, so the heading reads 'eyixir'.
- **Signs not on the page** (the first-pass reader doubled them): 'momore' is 'more' (38 L04) and 'flelegmate' is 'flegmate' (38 L05). The 4R? after 'welt' (38 L13) is the faded half of the TRI (moderate).
- **Others**:
  - RH? to TRI: 'hettest' (35 L14) and 'tingiret' (36 L12).
  - 4R? to TRI: 'mutter' (38 L10).
  - RH? to SQ: 'multiplication' (33 L22, moderate).
  - HASH? to SQ: 'miteinander' (33 L09, moderate).
  - 4L to 4U: 'multipliciren' (33 L14).
  - 4R to STAR: 'ausgenomen' (38 L13).
  - A kite 4 scored through, deleted: 'mercurium' (34 L06, moderate).
  - The tilde-like LAM? before 'gelbe' (36 L20) and 'auri' (37 L21) is a gloss mark, not t (moderate, deleted).
- **Confirmed as the hand wrote them** (the slip is the scribe's): 'darfsu', 'udel' (moderate), 'philosophisce', 'uorglichen', 'gebracchen', 'merccrium' (moderate), 'gebrauhen', 'dan', 'nac', 'borros', 'augmemt', 'eyixir', 'muscwte' (moderate), 'myrxhe', 'ophirizi', 'margaritarm', 'posteo', and the lone m of 38.09.

## Count, per page (strict; first-pass word breaks; need = ceil(0.95 x words))

| Page | Words | First pass: marked / read | Second pass: holes / read | Need | 95% |
|---|---|---|---|---|---|
| p.30 | 101 | 4 / 101 - 4 = 97 (96.0%) | 2 / 101 - 2 = 99 (98.0%) | 96 | yes |
| p.31 | 99 | 4 / 99 - 4 = 95 (96.0%) | 2 / 99 - 2 = 97 (98.0%) | 95 | yes |
| p.32 | 95 | 12 / 95 - 12 = 83 (87.4%) | 5 / 95 - 5 = 90 (94.7%) | 91 | no, 1 short |
| p.33 | 85 | 10 / 85 - 10 = 75 (88.2%) | 0 / 85 - 0 = 85 (100.0%) | 81 | yes |
| p.34 | 88 | 7 / 88 - 7 = 81 (92.0%) | 2 / 88 - 2 = 86 (97.7%) | 84 | yes |
| p.35 | 93 | 9 / 93 - 9 = 84 (90.3%) | 2 / 93 - 2 = 91 (97.8%) | 89 | yes |
| p.36 | 71 | 11 / 71 - 11 = 60 (84.5%) | 2 / 71 - 2 = 69 (97.2%) | 68 | yes |
| p.37 | 68 | 12 / 68 - 12 = 56 (82.4%) | 6 / 68 - 6 = 62 (91.2%) | 65 | no, 3 short |
| p.38 | 47 | 8 / 47 - 8 = 39 (83.0%) | 2 / 47 - 2 = 45 (95.7%) | 45 | yes |
| p.39 | 0 | no cipher | no cipher | - | - |
| All | 747 | 77 / 747 - 77 = 670 (89.69%) | 23 / 747 - 23 = 724 (96.92%) | 710 | **yes, 14 over** |

**Totals.**

- Words: 101 + 99 + 95 + 85 + 88 + 93 + 71 + 68 + 47 = 747.
- Holes: 2 + 2 + 5 + 0 + 2 + 2 + 2 + 6 + 2 = 23.
- Read: 747 - 23 = 724. 724 / 747 = 0.96921 = 96.92%.
- Need: ceil(0.95 x 747) = ceil(709.65) = 710, so 14 over.

**Per-page needs**: 95.95 → 96; 94.05 → 95; 90.25 → 91; 80.75 → 81; 83.6 → 84; 88.35 → 89; 67.45 → 68; 64.6 → 65; 44.65 → 45.

**First pass**: on its own marks, not strict (an upper figure). Marked words: 4 + 4 + 12 + 10 + 7 + 9 + 11 + 12 + 8 = 77. Read: 747 - 77 = 670 = 89.69%. Gain 724 - 670 = 54 words. The judge's letter figure for E was 3646/3750 = 97.23%; that is a letter count, not a word count.

**Word count rule**:
- As for batches G, J, K, L and O, words are the first-pass reading's words; a word broken at a line end counts once.
- The six section-end flourishes (`#` at 31.08, 32.06, 32.15, 33.23, 36.09, 36.16) are not counted as words. The first-pass reading printed them as `[?]`; on the image each is a hooked "?" with dots after the last word, and carries no letter.
- The ampersand at 34.21 is counted, as a hole.
- p.39 has no cipher and adds nothing.

**Sensitivity** (each count is of words read in the 724):

| Case | Arithmetic | Result |
|---|---|---|
| Without the 11 words resting on a moderate call (miteinander, solis, multiplication, mercurium 34.06, mercurii, gerne, widerumb, gelbe, ana 36.22, auri, welt) | 724 - 11 = 713 / 747 | 95.45% (passes, need 710) |
| Without the 5 words resting on the Roman II = y call (chariophyllati, charyophillorum, leucoy, cheyri, ocymi) | 724 - 5 = 719 / 747 | 96.25% (passes) |
| Without both (no overlap) | 724 - 16 = 708 / 747 | 94.78% (fails, 2 short) |
| Without the 36 words resting on the dagger = z call | 724 - 36 = 688 / 747 | 92.10% (fails, 22 short) |
| The 4 y-spellings read by manual decision (leucoy, cheyri, ocymi, charyophillorum) as holes | 724 - 4 = 720 / 747 | 96.39% (passes) |
| The six end marks counted as words and holes | 724 / 753; need ceil(715.35) = 716 | 96.15% (passes) |
| Not strict (the 7 strict-only holes read) | 724 + 7 = 731 / 747 | 97.86% (passes) |

- **z-call words (36, from 43 ZH rows)**:
  - p.30: tzwen, zehen (2);
  - p.31: oberzeltem, zu (2);
  - p.32: zehen, zu, zum, zu, setze, zu, zehen (7);
  - p.33: zehen, zu, zugleich, uirzigck, zehen, setz, zugesetzet (7, 'zugesetzet' from 2 rows);
  - p.34: zufolgen, zu, uirtzigck, zum (4);
  - p.35: gantze, zusetzen, zusetzest, schmeltzen, setze, zu (6, two words from 2 rows each);
  - p.36: uirzigck, zu, erznei, zugebrauchen (4);
  - p.37: untziam x2, unziam (3);
  - p.38: unziam (1).
  - Sum: 2 + 2 + 7 + 7 + 4 + 6 + 4 + 3 + 1 = 36. Row check: 36 words + 1 extra row each for zugesetzet, zusetzen and zusetzest (3) + 4 rows in holes (spizen 1, tzwenzick 2, ophirizi 1) = 43.
- The z call is the one that matters: it is the first-pass judge's own correction (r for z, 45 of 47 r-E's), now seen as a distinct sign on the image. Even so, it was made by a reader who knew the labels.
- **Not strict, per page**: p.32 becomes 92/95, which passes (need 91); p.37 stays at 63/68 and still fails (need 65).

## Holes (23), with what blocks each

Blocker labels: **illegible at IIIF ceiling** (sign undecided on the full-size image), **needs-physical-access** (frame, blot, overwrite), **not-attempted**, **too-short**, **scribal form, checked** (signs confirmed on the image, the hand writes another form; no blocker applies, it stays a hole under the rule), **strict** (the hand leaves out a letter).

**Strict rule only (7):**
- 30.03 spitzen (*spizen*)
- 30.24 tzwentzick (*tzwenzick*)
- 31.02 darfstu (*darfsu*)
- 32.03 philosophische (*philosophisce*)
- 32.17 gebrauchen (*gebrauhen*)
- 35.11 nach (*nac*)
- 37.22 margaritarum (*margaritarm*)

**Scribal form, signs checked on the image (14):**
- 31.22 ubel (*udel*, moderate)
- 32.05 verglichen (*uorglichen*)
- 32.09 gebrauchen (*gebracchen*)
- 32.12 mercurium (*merccrium*, moderate)
- 34.08 den (*dan*)
- 34.21 [?] (an ampersand, a sign not in Kohn's key)
- 35.16 borras (*borros*)
- 36.04 augment (*augmemt*)
- 36.17 elixir (*eyixir*, heading)
- 37.07 muscate (*muscwte*, moderate)
- 37.13 myrrhe (*myrxhe*)
- 37.21 ophirici (*ophirizi*)
- 38.04 postea (*posteo*)
- 38.09 [?] (a lone m between commas)

**Not attempted, signs confirmed (2):**
- 37.02 [?] (*amoraty*)
- 37.04 [?] (*tarnabady*)

Two drug names; no identification attempted beyond the first pass's guess (amaraci).

| Blocker | Holes |
|---|---|
| illegible at IIIF ceiling | 0 |
| needs-physical-access | 0 |
| scribal form, checked | 14 |
| strict | 7 |
| not-attempted | 2 |
| too-short | 0 |

7 + 14 + 2 = 23.

## Pages a higher-resolution capture would help

- **None for the count.** No hole rests on an undecided sign.
- p.32 (1 short) fails on 3 scribal forms and 2 strict omissions. p.37 (3 short) fails on 4 scribal forms, 2 unread drug names and 1 strict omission. A capture above the 3,241 px IIIF ceiling would not change any of them.
- A capture (or the volume) would firm up the moderate calls in faded or blotted ink:
  - 33 L16 (filled circle);
  - 34 L06 (scored-through 4);
  - 35 L17 (blotted 4);
  - 37 L13 (faded brown ink);
  - 38 L13 ('welt', 'ausgenomen', faded).

## Freezes and stamps

| Freeze | File, hash and time | Stamp |
|---|---|---|
| Transcription | `FREEZE_pass2_E.txt`. BLIND_E_pass2.tsv: md5 73f30469809f2c57b32e54cc7f1ca1d0, sha256 823452af3e91c6033c6a7782e7692f33e8c436a391d1385d96220a55988dc615. Frozen 2026-12-04T13:00:11Z | `stamp_E2_pass2/`: manifest sha256 d4d0d59696b5132e762b99388924c4726a41b4d8baa9217180ed32ab782a9a1a (62 files). RFC 3161 Sectigo and FreeTSA 2026-12-04 13:00:12 UTC. OpenTimestamps submitted (pending) |
| Count | `FREEZE_count_E.txt`. count_E_pass2.md: md5 0aae4a8d1d879294e781df3aae41a6b4, sha256 56a80327af242866d8d479a5fb06c90e0744c859ba7697f384520e793c2041f9. Frozen 2026-12-04T13:02:23Z | `stamp_E2_count/`: manifest sha256 d236f39d1a7eb1cb4b97931524078ae342fb4f2e92fffd179325d132bd72dc6b (79 files). RFC 3161 Sectigo and FreeTSA 2026-12-04 13:02:24 UTC. OpenTimestamps submitted (pending) |

Each stamp is in its own folder. The first was renamed from `stamps/` before the second was made, so nothing was overwritten.

## Crops

- Each `crop_*.png` is listed in `CROPS_E.tsv` by sha256, bytes, scan and IIIF region, with a rebuild URL of the form `https://iiif.wellcomecollection.org/image/b19695561_<scan>.jp2/<x,y,w,h>/full/0/default.jpg`. The previews are listed there too.
- All image files and the 10 scans were deleted after the pass. The scans were first re-hashed against `FETCH_LOG.txt`.

## Not done

- No blind recheck of the 66 changed signs. In particular, the dagger = z call (43 signs, 36 read words) and the Roman II = y call (8 signs, 5 read words) have not been rechecked blind. Batch L's ZH call covers the shape in L, not these signs.
- The `#` signs were checked after the decode, not before.
- No fresh judge of the German.
- No person has checked any of it.
- The class of pp.30-39 stays "decoded, not read" (first pass of record) until the maintainers record a reading_review.
