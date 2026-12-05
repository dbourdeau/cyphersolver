# Second pass, batch J (pp.90-99; 4 Dec 2026): 1,142 of 1,206 words = 94.69%, does not pass (strict)

Malcolm McBratney (Brisbane), working with Claude (Anthropic). AI session only; no person has checked the signs, the German or the English. Second pass, same method as batches L and O (4 Dec 2026). The figures of record (first pass, `blind/p20-178/J/`) are unchanged, and the frozen first-pass `BLIND.tsv` is unchanged (md5 0eef7040bb5840cb5e9f0f32512d7bbc before and after). **The labels were known to the image reader, so the image check is not blind.**

p.93 and p.98 were two of the ten pages drawn for the key_v3 fresh-page test (`second_pass_2026-12-04/test/TEST_PAGES.tsv`). That test used the first-pass rows and the first-pass judges' verdicts. This pass re-reads both pages on the images and does not change the test or its figures. Because no key_v3.1 rule fires on batch J, the key's test result is not touched by anything here.

## Bottom line

- Strict count: **1,142 / 1,206 = 94.69%**. Need ceil(0.95 x 1,206) = ceil(1,145.7) = 1,146. **4 words short: does not pass.**
- 6 of 10 pages reach 95%. pp.91, 92, 96 and 98 do not.
- Without the strict rule (letters the hand left out cost nothing, as in the first pass): 1,142 + 10 = 1,152 / 1,206 = 95.52%. That would pass, but it is not the rule. The main figure is the strict one, as for batch L.
- 27 holes rest on signs still undecided on the full-size images. Only a better image or the volume can settle them, and that alone could close the 4-word gap.

## Steps (RUN_RECORD.tsv has each step, with failures)

1. **Fetch**: scans 0083-0092, Wellcome IIIF `full/full`, plain GET one at a time, 1 s apart, no retries, all HTTP 200. Sizes 3207-3360 x 5250 px (native; the IIIF ceiling, `K/IIIF_CEILING_K.md`). sha256 and md5 in `FETCH_LOG.txt`. Scans deleted after the pass; hashes kept.
2. **Image check** (`IMAGE_CHECK_J.tsv`, 292 rows, one per sign, each with its reason and crop). Covers every doubt-marked sign (210, `doubts_J.tsv`) and every sign inside a judged slip (128, `slips_J.tsv`: 90 E + 38 N letters tied to their signs). 46 signs are both, so 210 + 128 - 46 = 292.
3. **Freeze before decode**: `BLIND_J_pass2.tsv` (frozen BLIND.tsv with the check applied by `scripts/apply_J.py`). `FREEZE_pass2_J.txt` (md5 + sha256 + date -u in one command, 2026-12-04T12:42:23Z). Stamped as `stamp_J2_pass2/`.
4. **Decode**: key_v3.1, unchanged (`decode_v3.py` checks its own md5s). The result is `J_pass2_v31.tsv`. `--v2` gives identical letters (`J_pass2_v2.tsv`): no rule fires on J, before or after the check. Every QQ stands before a u sign, so R1 keeps it q.
5. **Reading and count**: `scripts/batch.py J reconcile` gives `reconcile_J.tsv` (101 first-pass marked words, 44 resolved by the new decode). `scripts/make_reading_J.py` is the `scripts2/make_reading.py` logic with four config additions:
   - `strict_holes`
   - `plain_sub` (display only)
   - `hole_show` (display only)
   - `hole_text` (display only)

   Inputs: `manual_J.json`. Outputs: `count_J_pass2.md` and `reading_J_pass2_body.md`. An independent recount from the body text gives the same totals. Frozen as `FREEZE_count_J.txt` (2026-12-04T12:45:39Z) and stamped as `stamp_J2_count/` before anything else was written.
6. **Written after the count freeze**: this file, `reading_J_pass2.md` (with one display fix, below), `translation_J_pass2.md` and `CROPS_J.tsv`.

## Image check result

**Rows by class** (292 in all):

| Class | Rows |
|---|---|
| doubt-confirmed | 164 |
| doubt-changed | 17 |
| doubt-changed-moderate | 10 |
| doubt-undecided | 19 |
| slip-confirmed | 40 |
| slip-changed | 25 |
| slip-changed-moderate | 8 |
| slip-undecided | 9 |

- **Doubt-marked signs**: 164 + 17 + 10 + 19 = 210.
- **Slip-only signs**: 40 + 25 + 8 + 9 = 82. 210 + 82 = 292.
- **Signs changed**: 17 + 10 + 25 + 8 = 60, of which 18 are moderate calls.
- **Signs undecided**: 19 + 9 = 28.

**Shape calls** (no key value changed; label changes only):

- **o with an arm rising to a point = k (OAR)**: 30 changes (OL to OAR 16, ARW to OAR 14). This is the call batch O's blind recheck confirmed (21/21). It clears the k/l and k/g slips the first-pass judge named as systematic ('leiner', 'lunst', 'belant', 'gommen', 'zuergennen', 'unglucl' ...).
- **4 with a loop at the top = x (4X)**, as identified in batch K: 5 changes from 4L. These give 'elixir' (90.20), 'luna fixa' (91.15; the first pass read 'fila'), 'ex' (92.17), 'fixation' (94.03) and 'rex' (94.15).
- **Small o with a tail rising steeply = d (SIG), then a separate 7 = e**, against the o joined by a level bar to a flat 7 = g (ARW). Changed in 'werde' (92.01), 'sondern' (96.15), 'hundert' (96.17) and 'der' (97.03, the first pass's no-sense 'ger').
- **H and #**: H to HASH 4 times ('zum', 'ruborem', 'mercke', 'oleum'). HASH to H once ('nam', 94.15: a pen stroke from the margin made the H look barred).
- **Others**:
  - a struck-through H read as deleted ('alas', 90.01);
  - the reader's ARW + SEVEN read as one ARW ('gewis', 90.19, the first pass's no-sense 'deewis');
  - a 7 counted twice ('komen' 91.08; 'regiment' 98.21);
  - an H written past the frame ('zuuorhuten' 95.11);
  - 'uase' (vessel, 98.20);
  - 'neben' (98.16);
  - 'huius' (98.24);
  - 'was' (99.19).
- **Confirmed as the hand wrote them** (the slip is the scribe's, not the reader's): 'multas', 'deuenidt', 'oe=eris', 'purnsimum', 'mb=nera', 'lbbros', 'rumpitp', 'sbdio', 'philosophas', 'eon', 'mei', 'ung', 'uleis', 'bewist', 'matel', 'ihar', 'mie', 'mbt', 'anpus', 'spargirum', and 'werg=ck' twice (95.02, 99.08).
- **Not blind**: the reader knew each label and the decoded word. 18 calls are moderate; see the sensitivity section.

## Count, per page (strict; first-pass word breaks; need = ceil(0.95 x words))

| Page | Words | First pass: marked / read | Second pass: holes / read | Need | 95% |
|---|---|---|---|---|---|
| p.90 | 87 | 9 / 87 - 9 = 78 (89.7%) | 4 / 87 - 4 = 83 (95.4%) | 83 | yes |
| p.91 | 135 | 12 / 135 - 12 = 123 (91.1%) | 10 / 135 - 10 = 125 (92.6%) | 129 | no, 4 short |
| p.92 | 126 | 15 / 126 - 15 = 111 (88.1%) | 9 / 126 - 9 = 117 (92.9%) | 120 | no, 3 short |
| p.93 | 88 | 4 / 88 - 4 = 84 (95.5%) | 4 / 88 - 4 = 84 (95.5%) | 84 | yes |
| p.94 | 102 | 8 / 102 - 8 = 94 (92.2%) | 5 / 102 - 5 = 97 (95.1%) | 97 | yes |
| p.95 | 132 | 7 / 132 - 7 = 125 (94.7%) | 4 / 132 - 4 = 128 (97.0%) | 126 | yes |
| p.96 | 141 | 16 / 141 - 16 = 125 (88.7%) | 11 / 141 - 11 = 130 (92.2%) | 134 | no, 4 short |
| p.97 | 149 | 10 / 149 - 10 = 139 (93.3%) | 6 / 149 - 6 = 143 (96.0%) | 142 | yes |
| p.98 | 159 | 12 / 159 - 12 = 147 (92.5%) | 8 / 159 - 8 = 151 (94.97%) | 152 | no, 1 short |
| p.99 | 87 | 5 / 87 - 5 = 82 (94.3%) | 3 / 87 - 3 = 84 (96.6%) | 83 | yes |
| All | 1,206 | 98 / 1,206 - 98 = 1,108 (91.87%) | 64 / 1,206 - 64 = 1,142 (94.69%) | 1,146 | **no, 4 short** |

**Totals.**

- Words: 87 + 135 + 126 + 88 + 102 + 132 + 141 + 149 + 159 + 87 = 1,206.
- Holes: 4 + 10 + 9 + 4 + 5 + 4 + 11 + 6 + 8 + 3 = 64.
- Read: 1,206 - 64 = 1,142. 1,142 / 1,206 = 0.94693 = 94.69%.
- Need: ceil(0.95 x 1,206) = ceil(1,145.7) = 1,146, so 4 short.

**Per-page needs**: 82.65 → 83; 128.25 → 129; 119.7 → 120; 83.6 → 84; 96.9 → 97; 125.4 → 126; 133.95 → 134; 141.55 → 142; 151.05 → 152; 82.65 → 83.

**First pass**: on its own marks, not strict (an upper figure). Marked words: 9 + 12 + 15 + 4 + 8 + 7 + 16 + 10 + 12 + 5 = 98. Read: 1,206 - 98 = 1,108 = 91.87%. The judge's letter figure for J was 6113/6242 = 97.9%; that is a letter count, not a word count.

**Word count rule**: as for batches K, L and O, words are the first-pass reading's words. A word broken at a line end counts once. Where the first-pass reading split one cipher group into two words, it counts as two: 'eisern drot' 98.01 and 'serung mag' 98.26-27. This follows `make_reading.py` as used for O.

**Sensitivity** (each count is a word that is read in the 1,142):

| Case | Arithmetic | Result |
|---|---|---|
| Without the 16 words resting on a moderate call | 1,142 - 16 = 1,126 / 1,206 | 93.37% |
| Without the 24 words resting on the o-with-hook = k call | 1,142 - 24 = 1,118 / 1,206 | 92.70% |
| Without both (37 words, since 3 are in both sets) | 1,142 - 37 = 1,105 / 1,206 | 91.63% |
| Not strict (the 10 strict-only holes read) | 1,142 + 10 = 1,152 / 1,206 | 95.52% (passes, need 1,146) |

- **Moderate-call words (16)**: alas, gewis, zum, ruborem, mercke, unuolkommene, diselbe, nam, bruchich, rechte, geschmeidigkeit, oben, uase, regiment, huius, bekant (99.14).
- **k-call words (24)**: keiner, uolkomlich, unuolkomen, kunst x2, kan, uberflusigkeiten, unreinigkeiten, keines (92.18), kochunge, unuolkommene, kunst (95.06), erkennet, kommen, zuerkennen, kraft, uolkommenheit, kein, bekant (97.05), geschmeidigkeit, kan (98.07), bekant (98.12), keines (99.09), bekant (99.14).
- **Not strict, per page**: p.98 passes (154/159, need 152). pp.91 (127/135, need 129), 92 and 96 still fail.

## Holes (64), with what blocks each

Blocker labels:

- **illegible at IIIF ceiling**: the sign is undecided on the full-size image.
- **needs-physical-access**: the sign is at or under the frame line, a blot or an overwrite, where a better image may not help.
- **not-attempted**: nothing tried beyond this pass.
- **too-short**: not used.
- **scribal form, checked**: the signs were confirmed on the image and the hand writes another form. None of the four blockers applies; it stays a hole under the rule.
- **strict**: the hand leaves out a letter, so the word is a hole under the strict rule. Signs confirmed or not in doubt.

**Undecided signs (27 holes, 28 signs):**

| Hole | Sign and reason | Blocker |
|---|---|---|
| 90.20 elixir | THE? faded, blotched circle; i wanted | illegible at IIIF ceiling |
| 91.13 derhalben | CC? circle filled with ink | illegible at IIIF ceiling |
| 92.04 uil | ARW? the arm runs into the frame line | needs-physical-access |
| 92.15 domit | H? faded; H or # | illegible at IIIF ceiling |
| 92.15 procediren | THE? blotted at the frame | needs-physical-access |
| 92.17 procedunt | CC? circle filled with ink | illegible at IIIF ceiling |
| 92.21 kanst | OL? faded; l or k | illegible at IIIF ceiling |
| 92.22 feur | LAM? lambda or f flag | illegible at IIIF ceiling |
| 92.27 cinabrium | H? standing on the lower frame line; a second bar would be hidden | needs-physical-access |
| 93.05 ampliorem | THREE? a 3 or an open 8 (cf. batch K's 3-like sign for i) | illegible at IIIF ceiling |
| 93.12 nitorem | H? faded, in a stain at the frame | needs-physical-access |
| 93.14 derhalben | THE? oval filled with ink | illegible at IIIF ceiling |
| 94.11 all | ARW? the arm turns into the frame | needs-physical-access |
| 94.14 occultiren | PLUS? a cross or an open 4 | illegible at IIIF ceiling |
| 95.11 ungluck | OL? a slanting stroke crosses the arm; l or k | illegible at IIIF ceiling |
| 96.03 alhir | EUR? two shapes written over each other at the frame | needs-physical-access |
| 96.10 [?] (lr) | OL? SIG + 7, OAR or OL; no sense either way yet | illegible at IIIF ceiling |
| 96.13 wedr | ARW? g, or d + e written close | illegible at IIIF ceiling |
| 96.21 schwimmen | THE? pale, perhaps rubbed out | needs-physical-access |
| 96.24 wenigck | ARW? flat 7 or rising k hook | illegible at IIIF ceiling |
| 97.13 werdn | ARW? g, or d + e written close | illegible at IIIF ceiling |
| 97.28 stund | SIG? SIG or ARW | illegible at IIIF ceiling |
| 97.28 hot | 4U? a cross under a blot | needs-physical-access |
| 98.02 greifen | H? blotted; H or 8 | needs-physical-access |
| 98.09 wieuill | H? H or an angular 8 | illegible at IIIF ceiling |
| 98.17 souil | H? written across the frame line; OL or H | needs-physical-access |
| 99.02 philosophica | SIX? a 6 crossed by the tail of the 9 above, or a theta | illegible at IIIF ceiling |

- 10 needs-physical-access + 17 illegible at IIIF ceiling = 27 holes.
- The 28th undecided sign, SEVEN? in 91.28 'corelra', is in a word that stays a hole anyway (the 4L for o is confirmed). That word is counted under scribal forms below.

**Scribal forms, signs checked on the image (27 holes):**

- 90.03 multos (*multas*)
- 90.06 deuenit (*deuenidt*)
- 90.07 operis (*oe=eris*, plain 7, no bar)
- 91.01 purisimum (*purnsimum*)
- 91.02 minera (*mb=nera*)
- 91.04 libros (*lbbros*)
- 91.04 rumpite (*rumpitp*)
- 91.06 subsidio (*sub=sbdio*)
- 91.14 philosophis (*philosophas*)
- 91.28 corpora (*corelra*; SEVEN? also undecided)
- 92.15 ein (*eon*)
- 92.22 mer (*mei*)
- 93.07 [?] (*ung*)
- 94.20 [?] (*iesunque*, all signs confirmed)
- 95.02 werck (*werg=ck*, an extra g)
- 95.19 fleis (*uleis*)
- 96.06 bewust (*bewist*)
- 96.06 mitel (*matel*)
- 96.14 noch (*nach*)
- 96.17 iar (*ihar*)
- 96.20 [?] (*mie*)
- 96.22 geheimnus (*gehn=imnus*)
- 97.10 mit (*mbt*)
- 98.03 anbos (*an=pus*)
- 98.15 spagirum (*spargirum*)
- 99.08 werck (*werg=ck*)
- 97.20 de[?]: the sign after *de* is under a blot at the frame. This one is needs-physical-access, not a scribal form.

26 scribal forms + 1 needs-physical-access = 27.

**Strict rule only (10 holes):**

- 91.11 gewicht (*gewich*)
- 91.28 einzugehen (*einzugehe*)
- 94.18 cera (*c=ra*)
- 94.19 penetrans (*penetran*)
- 95.02 uollendetem (*uollentem*)
- 97.15 unuolkomenen (*unulkomenen*; k settled on the image)
- 98.04 schlagen (*sclagen*)
- 98.19 fleisigste (*leisigste*)
- 98.25 domit (*dmit*)
- 99.11 ingressus (*ingres*)

**Total**: 27 + 27 + 10 = 64. By blocker:

| Blocker | Holes |
|---|---|
| illegible at IIIF ceiling | 17 |
| needs-physical-access | 10 + 1 = 11 |
| scribal form, checked | 26 |
| strict | 10 |
| not-attempted | 0 |
| too-short | 0 |

17 + 11 + 26 + 10 = 64.

## Undecided signs (28)

All 28 are listed in `IMAGE_CHECK_J.tsv` (classes doubt-undecided 19 and slip-undecided 9), each with its crop. 27 are in the table above; the 28th is SEVEN? in 91.28 'corelra'.

## Pages under 95% that a higher-resolution capture would help

| Page | Read / need | Short | Holes on undecided signs | Could a capture close it? |
|---|---|---|---|---|
| p.92 | 117/120 | 3 | 7 (3 of them at the frame or under a blot) | yes, in principle |
| p.96 | 130/134 | 4 | 5 (2 at the frame or rubbed) | only if 4 of the 5 come out for the sense |
| p.98 | 151/152 | 1 | 3 (2 at the frame or blotted, 1 an H/8) | yes |
| p.91 | 125/129 | 4 | 1 | no; it would still be 3 short (7 holes are scribal forms, 2 strict) |

For the batch: 4 short, with 27 holes on undecided signs. A capture above the 3,360 px IIIF ceiling (or the volume) is the only route left. Holes at the frame line, under blots and on overwrites (11, counting 97.20) may need the volume itself.

## Display fix after the freeze (v1.0a)

`reading_J_pass2.md` prints 92.01 as *werde*, the second-pass decode. The frozen `reading_J_pass2_body.md` prints the first pass's target *werd*. Both count as read, and no figure changes. Noted in `reading_J_pass2.md`.

## Freezes and stamps

| Freeze | File, hash and time | Stamp |
|---|---|---|
| Transcription | `FREEZE_pass2_J.txt`. BLIND_J_pass2.tsv: md5 5c0a4af30e60b7cff956aa42b5601478, sha256 e68d1538402b3ee69890889b517d17220e0f99691f906a3c96c7697f68a835c7. Frozen 2026-12-04T12:42:23Z | `stamp_J2_pass2/`: manifest sha256 cbbc291409fd4846bc0b03a1b9773f071bcfc1ef56484316427a4a5af88409dc (56 files). RFC 3161 Sectigo and FreeTSA 2026-12-04 12:42:28 UTC. OpenTimestamps submitted (pending) |
| Count | `FREEZE_count_J.txt`. count_J_pass2.md: sha256 ed84d21726932057ee72b3aac7d7121173b55f472592cdd6cf5aca6ced38832b. Frozen 2026-12-04T12:45:39Z | `stamp_J2_count/`: manifest sha256 f91a4b99c0ed36ae9aead7bb3ae4af356da5bb1dc4b9b3f63052d80581c48ddc (71 files). RFC 3161 Sectigo 12:45:39 and FreeTSA 12:45:40 UTC. OpenTimestamps submitted (pending) |

Each stamp is in its own folder; the first was renamed from `stamps/` before the second was made, so nothing was overwritten.

## Crops

- 94 files `crop_*.png` (41,068,951 bytes): 33 line strips at native size and 61 zoom sheets at 1x or 2x.
- Each is listed in `CROPS_J.tsv` by sha256, bytes, scan and IIIF region (302 region rows), with a rebuild URL of the form `https://iiif.wellcomecollection.org/image/b19695561_<scan>.jp2/<x,y,w,h>/full/0/default.jpg`.
- 14 quarter-scale previews used to set line centres are listed by sha256 at the end of the same file.
- All image files and the 10 scans were deleted after the pass. The scans were first re-hashed and matched `FETCH_LOG.txt`.

## Not done

- No blind recheck of the 60 changed signs. In particular, the 30 o-with-hook = k calls on these pages have not been rechecked blind; batch O's recheck covers the call, not these signs.
- No fresh judge of the German.
- No person has checked any of it.
- The class of pp.90-99 stays "decoded, not read" (first pass of record) until the maintainers record a reading_review.
