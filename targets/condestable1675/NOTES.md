# condestable1675: the Constable of Castile to the Duke of Villahermosa, Madrid 1673-1675 (BNE Mss/2408-2410, lead 3981)

Status: in progress. Registered results, the miss first: key v2, built from the two 1675 letters, **missed** its frozen held-out test on the 25 Oct 1673 letter: char 0.6134 against the 0.70 bar set in advance (the margin of 0.30 over the best control, 0.1888, was met). Key v1, built from the 11 Sep 1675 letter, **passed** its frozen held-out test on the 9 Oct 1675 letter (char 0.7599 against a best control of 0.1965). So the key is "key recovered based on adjacent plaintext", tested on 1675; whether the 1673 letters use exactly the same key is open. One letter with no translation, 13 Sep 1673, was read with key v2 in draft: 70 of 147 words read strictly (0.476), every departure and unread stretch counted as a hole; for 1673 that key missed its test (C2).

**Follow-up of 6 Dec 2026.** The code-by-code comparison asked for in review shows that the 1673 letter uses the same key, as far as this alignment shows: with the reference cut where the cipher ends, 82% of its keyed groups align to their key-v2 value, as on a 1675 letter (uncut, 0.605) (`reading/compare_1673_1675.md`). C2 missed mainly because its reference, the translation of 25 Oct 1673, runs on 331 letters past the end of the held-out cipher: they render a postscript on f. 119r (the "separate undated cipher page" listed below), which was not transcribed for C2 (post hoc score with the reference cut there: 0.8147; the registered miss stands). **Key v3**, built with the 1673 letter as well, **passed** a frozen held-out test on that postscript (C3: char 0.8671 against a best control of 0.2931, z 13.72; also above the README's 0.85). A re-read of the 13 Sep 1673 letter with key v3 is proposed in `## Follow-up of 6 Dec 2026`; the maintainers' class for it (decoded, not read, 3 Dec) is unchanged.

AI agents did all of this work on 3 Dec 2026, from about 00:45 to about 03:00 Eastern time (05:45-08:00 UTC). No person has checked any of it.
- A lead agent (Claude Opus 5.5) settled the training letter, built the keys, wrote the protocols, ran the tests, read the bare letter and wrote this folder.
- Two helper agents (Claude Opus 5.5), RA and RB, transcribed every cipher text and translation, each blind to the key and to the other's files.
- A third helper agent (Claude Opus 5.5) settled the disputes of the second held-out letter on the images, blind to every key, decode and reading.
- A cold check by a further agent of ours is recorded under `## Checks`.
- **6 Dec 2026, about 02:00-03:00 UTC:** a lead agent (Claude Opus 5.5) compared the 1673 alignment with the 1675 key, built key v3, wrote protocol C3, settled the f. 119r disputes, ran C3, decoded and re-read the 13 Sep 1673 letter and wrote the additions here; two blind helper agents (Claude Opus 5.5), readers C and D, transcribed f. 119r. A further agent of ours cold-checked the additions (`## Checks`).

## The letters

- **Holder and shelfmarks.** Biblioteca Nacional de España (BNE), Madrid, Mss/2408 (vol. 1), Mss/2409 (vol. 2) and Mss/2410 (vol. 3) of the letters to the Duke of Villahermosa. Catalogue: Inventario general de manuscritos de la Biblioteca Nacional, vol. VII.
- **Images.** BNE Digital record https://bnedigital.bne.es/bd/card?oid=0000010219, licence given there as CC BY 4.0. Viewer `https://bnedigital.bne.es/bd/es/viewer?id=<volume>&page=N`: vol. 1 `c8c4fef0-4231-43f0-9270-c8a6f84a4215` (image N right = f. N-4 recto), vol. 2 `b24aab54-49de-4e16-b3f0-ee2107c099f9` (image N right = f. N-4 recto, read from the folio numbers of images 112-122 and 240-243), vol. 3 `bfbd5a5a-eabd-48d4-8a19-702b9371b46c` (image N right = f. N recto). No image is in this folder.
- **The system.** The Constable's letters (subscribed "El Condestable"). Not Monterrey's 1674 system (`targets/monterrey1674`; 53-63% of these groups are not in that key) and not Monterrey's 1675 system (`targets/monterrey1675`, sent in a separate pull request).

| Letter | Folios (images) | Translation of the time | Used for |
|---|---|---|---|
| 11 Sep 1675 | Mss/2408 f. 117r-v (vol. 1 images 121 R, 122 L) | f. 118r (image 122 R), the cipher part | training key v1 and v2 |
| 9 Oct 1675 | Mss/2410 ff. 217r-219r (vol. 3 images 217 R to 219 R) | ff. 215r-216r (images 215 R, 216), dated 9 Oct 1675 | held-out C1; then training key v2 |
| 25 Oct 1673 | Mss/2409 f. 117r-v (vol. 2 images 121 R, 122 L) | f. 118r-v (images 122 R, 123 L), undated | held-out C2 |
| 13 Sep 1673 | Mss/2408 f. 50r-v (vol. 1 images 54 R, 55 L) | none seen | read with key v2 |

The date of 25 Oct 1673 is the Inventario's (Mss/2409 no. 77); neither the cipher leaf nor the translation carries it. The letter's clear opening answers a letter of Villahermosa "de 4 de Otubre" and refers to the Constable's own "Carta de 13 del passado", which fits October 1673 and points to the 13 Sep 1673 letter (f. 50) read here.

## The cipher

- A syllabic nomenclator: 139 codes in key v2. Numbers of one or two digits (rarely three) stand for syllables or letters (9 r, 10 s, 36 de, 17 a, 5 n, 38 do, 120 V.E.).
- Vowel-consonant letter pairs stand for other syllables (`en` re, `et` es, `or` lo, `ol` no, `ep` me); single letters too (`y` s, `v` y, `f` que). Barred signs (`#sbar`, `#cbar`) are mostly nulls or separators. The word "tres", written out, is a code word (it aligns to "-sejo" in training; read as "Consejo" by sense in the 1673 reading).
- Everything here is inferred from the alignments; no key sheet of the time was found.

## Method

1. **Upstream check** (3 Dec): no target, claim or pull request on the Constable's letters; lead 2253 (Brice Dudout, 4 Nov 2026, issue #254) covered them; the maintainers re-issued the system as lead 3981 the same day.
2. **Transcription.** Two blind AI readers per text, shapes only. Training letter settled with reader A as pivot; the lead agent decided 12 disputes on image strips before building the key (`transcription/0911_settle_decisions.tsv`).
3. **Key v1** (85 codes, `verification/key_v1.tsv`): an unseeded EM alignment collapsed into many nulls with four-letter segments; seeded with 12 values read off the first line against the translation (`key_build/seed.json`), the monotone EM alignment (`scripts/em_align2.py`) gave a coherent segmentation; each code's value is its majority Viterbi segment.
4. **Held-out test C1.** Protocol stamped 06:18:04 UTC, before key v1 was frozen (it was written before the key was built; the stamps show only that it preceded the freeze); key v1 stamped 06:25:29 UTC; held-out manifest stamped 06:39:00 UTC; scored once.
5. **Key v2** (139 codes; `key.tsv` = `verification/key_v2.tsv`): the same alignment on 11 Sep plus 9 Oct 1675. Protocol v2 stamped together with key v2, 06:45:12 UTC.
6. **Held-out test C2.** Two blind readers given the folio extent; 75 disputes settled on the image by a third agent blind to the key; manifest stamped 07:18:28 UTC; scored once.
7. **Bare letter** (13 Sep 1673): key v2 applied unchanged (`decryption/0913.txt`, `reading/0913_aligned_keyv2.tsv`), read as sentences with every departure marked (`reading/0913_reading.md`).
8. **1673 comparison** (6 Dec): `scripts/compare_1673.sh` aligns the 25 Oct 1673 groups to their translation, anchored on key v1 or v2 (`scripts/anchored_align.py`: each group is pulled towards its key value with probability 0.6, free otherwise), and lists per code whether its aligned segments agree with the key; the same is run on 9 Oct 1675 with key v1 (control) and with three shuffled keys (null). Findings and limits in `reading/compare_1673_1675.md`; `scripts/c2_posthoc.py` gives the post hoc C2 score with the reference cut.
9. **Key v3** (157 codes, `verification/key_v3.tsv`, `scripts/build_key_v3.sh`): the key v2 alignment run on 11 Sep 1675, 9 Oct 1675 and 25 Oct 1673 (reference cut after "no puedo conformarme"); 6 values changed from v2 (55 a, 46 ge, ~z r, 12 u, im pi, 24 u), 18 codes added (ax la among them). Frozen with protocol C3 and stamped (FreeTSA 2026-12-06 02:28:12 UTC) before the held-out page was transcribed. `key.tsv` stays key v2.
10. **Held-out test C3.** Two blind AI readers (C and D, Claude Opus 5.5; 6 Dec) transcribed f. 119r; the lead agent settled 6 places on the image before any decode (`verification/heldout_decisions_v3.tsv`: four `ox` named `ax` as both 1673 readers named that sign in C2, one `uy`, one colon made a point); manifest stamped 02:31:51 UTC; scored once with `tools/holdout/measure.py`.
11. **13 Sep 1673 again**: key v3 applied unchanged (`decryption/0913_keyv3.txt`, `reading/0913_aligned_keyv3.tsv`) and read with departures marked (`reading/0913_reading_keyv3.md`, translation `translation/0913_keyv3.md`). The postscript decodes with key v3 at 181 of 184 groups (`decryption/1025ps_keyv3.txt`); its words rest on the translation of the time.
12. **Statistical validation** (`docs/_validate.py`, `validation.tsv`): key v1 on the C1 held-out (1,014 read tokens, 77 types): -2.146 per letter, against -3.375 for random keys (z 7.2) and -2.368 at best for keys annealed onto shuffled ciphertext (z 9.2): pass.

## Follow-up of 6 Dec 2026: the 13 Sep 1673 letter with key v3 (a proposal)

Key v3 (which passed C3 on a 1673 text) applied unchanged gives values to 272 of the letter's 282 groups (key v2: 257). Read with every departure marked, it gives **84 of 126 words strictly (0.667)**, against 70 of 147 (0.476) with key v2 (`reading/0913_reading_keyv3.md`, `decryption/0913_keyv3.txt`, `reading/0913_aligned_keyv3.tsv`; English `translation/0913_keyv3.md`). It builds sentences through most of the letter (Don Manuel de Lira and the conclusion of the treaty of union and rupture; "dentro de [...] dias entraremos en una guerra que conoce V.E. es voluntaria y no de necesidad", partly doubtful; dispatches seen in the Council; how badly the orders were received). This is offered for the maintainers to judge: `profile.json` still records the 3 Dec class (decoded, not read) and `fraction_read` 0.476 as they set them.

## Held-out tests

Upstream `tools/holdout/`, metric `char`, 200 shuffled-key controls, bar 0.70 and a margin of 0.30, as in monterrey1674. The order rests on the RFC 3161 stamps; the manifests were first committed in a local repository.

| Test | Key | Held-out | Groups | Char score | Best of 200 controls | Result |
|---|---|---|---|---|---|---|
| C1 | v1 (11 Sep 1675) | 9 Oct 1675 | 1,185 legible (1,187 in RESULT_v1, 2 illegible; 1,014 in key) | 0.7599 | 0.1965 (mean 0.1119, z 20.67) | pass |
| C2 | v2 (11 Sep + 9 Oct 1675) | 25 Oct 1673 | 560 legible (562 in RESULT_v2, 2 illegible; 524 in key) | **0.6134** | 0.1888 (mean 0.1061, z 16.12) | **missed** (below 0.70; margin met) |
| C3 | v3 (v2 + 25 Oct 1673) | postscript of 25 Oct 1673, f. 119r | 184 | 0.8671 | 0.2931 (mean 0.1826, z 13.72) | pass |

The freezes were not posted to the freeze registry (#1023), so under CONTRIBUTING they count as notices; the FreeTSA stamps give the times.

The C2 miss does not rule the key out for 1673: the score is far above every control, and 524 of 560 groups have a code in the key. Examined on 6 Dec (`reading/compare_1673_1675.md`): the reference runs on past the cipher into the postscript's translation; with it cut, the alignment agrees with key v2 as well as a 1675 letter does; the remaining differences are few (55 ha/a, 12 ue/u, a frequent code ax = la not in key v2). The C3 freeze is a FreeTSA notice like C1 and C2 (not posted to #1023). The translation was not settled on the image (36 word-level differences between the readers, some substantive).

## Departures from the protocols

- **C3 (6 Dec): no blind settler.** The agent that built key v3 also settled the six disputes of f. 119r, and it had read the C3 reference translation (part of the C2 reference) before f. 119r was transcribed; the two readers had not. With reader C's own naming kept at the four `ox` places, C3 scores 0.855 against a best control of 0.290 (computed in the cold check; still a pass). On 3 Dec reader A had looked at f. 119r and noted its opening groups in its working notes (not transcribed or used); key v3 uses no f. 119r text.
- **C3 (6 Dec).** Protocol C3 says "written about 02:30 UTC"; it was written about 02:27 UTC (stamp 02:28:12). The lead agent who built key v3 settled the six disputes (not a blind settler); four of them only name a sign (`ox` written `ax`, as both C2 readers named it), one reads `uy` for `y?`, one makes a colon a point. The lead agent had read the reference (it was part of the C2 reference) before the cipher page was transcribed; the readers had not.

1. **C1 settling.** None of the C1 disputes was settled on the image (the pivot stands); C2 was settled by an agent blind to the key.
2. **Translation settling** was not done on the image in either test.
3. **Times.** Protocol v2 says "about 07:00 UTC"; it was written about 06:44 UTC (corrected in the v2 addendum). The protocol stamps cover a `.sha256` file holding the protocol's hash.

- **Frozen files and working paths.** The frozen protocols name the working folders (`reader_A`, `reader_B`, `output/monterrey1674_2026-12-02/scripts/em_align.py`). The alignment actually run is `scripts/em_align2.py` with its default null prior 0.2, which computes exactly what `em_align.py` does (the only change is that the prior can be set). The raw readings are in `transcription/raw/` and `verification/heldout*_readings/` here.

- **Names unified by the key's builder.** Before measuring, the lead agent (who built the key) unified sign names that the two readers wrote differently for the same shape: C1 51 positions (`verification/heldout_naming_v1.tsv`), C2 by `apply_settler.py` after the blind settler's decisions (j = f, #obar = #theta, brackets as points).
- **Extent cuts by hand.** `verification/heldout_settled_raw_v2.txt` was cut from the settled file by hand: image 121 R lines 8-22 and image 122 L lines 1-20 (a stray group "2" after the clear "de V.E." on 121 R line 5, reader A only, left out).

## Who read what

- **Lead.** Brice Dudout found lead 2253 (4 Nov 2026, issue #254); this system is lead 3981.
- **Translators of the time.** The translations made for the Duke of Villahermosa of 11 Sep 1675, 9 Oct 1675 and 25 Oct 1673. Every word of those letters rests on them, not on our key.
- **The 13 Sep 1673 letter.** No translation seen; its words rest on our keys alone: key v2 (3 Dec draft), then key v3 (6 Dec), which passed its 1673 test (C3).
- **The postscript of 25 Oct 1673 (f. 119r).** Read by the translator of the time (end of f. 118r-v); our two blind readers transcribed the cipher on 6 Dec 2026 for C3.

## Escalation

- Siblings: the Constable's translated letters Mss/2409 f. 113 (9 May 1674); Mss/2411 ff. 73, 81; Mss/2412 f. 156; Mss/2413 f. 57; Mss/2414 ff. 181, 495; and the cipher letters with no clear named in lead 3981 (Mss/2409 ff. 66, 79, 100-101, 107 and two long runs). Not yet aligned or transcribed (not attempted).
- The 1673 question: done 6 Dec (`reading/compare_1673_1675.md`); same key, key v3 tested on the 1673 postscript (C3 pass).
- Known keys and print: none found (lead 2253 prior-art search, 6 Nov 2026; not repeated).
- Retry: done 6 Dec with key v3 (`reading/0913_reading_keyv3.md`, 84 of 126 words strictly), offered as a proposal (`## Follow-up of 6 Dec 2026`).

## Remaining gaps

- Codes not in key v3: 10 groups of the 13 Sep 1673 letter (ld 4, ec 2, 69, 87, the opening sign, #4bar) (open-codes). The Constable's other translated letters (Mss/2409 f. 113; Mss/2411 ff. 73, 81; Mss/2412 f. 156; Mss/2413 f. 57; Mss/2414 ff. 181, 495) have not been aligned (not attempted).
- 10 unread stretches and 32 words with a departure in the 13 Sep reading with key v3 (open-codes).
- The cipher letters with no clear named in lead 3981 (Mss/2409 ff. 66, 79, 100-101, 107 and two long runs) and bare 1675 letters Mss/2410 ff. 77, 169, 304: not transcribed (not attempted).

## Maintainer review, round 5 (3 Dec 2026, PR #1218)
Integrated from PR #1218 (Andrew Beling), after PR #1217, by Claude (AI agent) for Daniel Bourdeau, maintainer review
(round 5):

- **Checked.** `sh scripts/check_all.sh` reproduces every derived file; `tools/holdout/check.py`: valid (C1 passed,
  C2 missed, the miss stated first above); the 13 Sep 1673 count (70 strict words of 147, 0.476) recomputed with
  `scripts/count_reading.py`; `_check_profile.py`: valid.
- **English translations** written in review (`translation/0911.md`, `1009.md`, `1025.md` from the translations of the
  time; `translation/0913.md` from the draft reading).
- **Reading reviews**, by Claude (AI agent) for Daniel Bourdeau: **A** for 11 Sep 1675, 9 Oct 1675 and 25 Oct 1673
  (texts of the time). The 13 Sep 1673 draft reading is **decoded, not read** (decided 3 Dec 2026, maintainer's delegation): its
  second half builds in part ("se vieron en el consejo [los] despachos tocantes a este punto ... pues se opone tan enteramente
  a ..."), its first half does not, 70 of 147 words read strictly (0.476), and it rests on key v2, which missed its 1673 test. It
  gets no reading review and is not counted as a reading.
- **Credit.** Brice Dudout keeps the `new cipher` credit as finder of lead 2253 (issue #254), re-issued as lead 3981.
- **Write-up held** (Status: in progress): the 1673 code comparison, the Constable's other translated letters and the
  bare letters are untried and have no outside blocker.

## Transcription doubts

- f. 119r (C3): `ax` / `ox`: reader C wrote `ox`, reader D `ax?` in four places; at this resolution the first letter is not decided; named `ax` as in C2 (checked: image). Line 5 "37 6" / "376" and line 12's closing signs (#dbar, #abar, #cbar, a flourish) as reader C read them (checked: image, undecided).

- Reader A writes marks above i-groups (`ip^`, `id^`); the C2 settler found them to be the ordinary i-dot. Marks above are dropped throughout.
- `or` / `er`: the readers often differ; in training the lead agent read `or` on the image in four places.
- The barred c (€-like) is `#cbar` in reader A's names and `e` in reader B's; unified to `#cbar` where they align.

## Checks

- Follow-up of 6 Dec 2026: `sh scripts/check_all.sh` step 8 rebuilds key v3 (identical), the settled f. 119r text, holdout and reference files, the v3 decodes and aligned table, verifies both v3 manifests and recounts the key v3 reading; `tools/holdout/check.py`: C3 ok (order shown by the local commits and the FreeTSA stamp); `_check_profile.py`: valid; `_check_writeup.py --gate`: 0 new violations. **Cold check of the 6 Dec additions:** an AI agent of ours (Claude Opus 5.5) that built none of it, on 6 Dec 2026 about 02:58-03:15 UTC, reran every script twice on copies (check_all.sh, build_key_v3.sh, compare_1673.sh, c2_posthoc.py, measure.py as a dry run on C3; all identical to what is shipped), verified every FreeTSA stamp against its manifest with the CA chain, recounted every figure, and checked about 300 groups on the images (no settled group found wrong; the differences are the shape ambiguities listed under `## Transcription doubts`). Verdict: ready with fixes; the fixes (this proposal kept apart from the recorded class, the settler disclosure, wording) are applied in this version. No page exists yet, so `_check_terms.py` has nothing to check.

- `sh scripts/check_all.sh`: every derived file reproduces from the raw readings.
- `sh scripts/build_key.sh`: rebuilds key v1 and key v2 with every code and value the same (85 and 139 codes, 0 differences).
- **Cold check.** An AI agent of ours (Claude Opus 5.5) that did none of the work checked both folders from the commits alone on 3 Dec 2026, about 07:20-07:50 UTC: it reran `check_all.sh` and `build_key.sh` twice, the four checkers and `_validate.py`; recomputed the four held-out scores with measure.py's own functions (all agree to 4 decimals), the stamp order and imprints, and the counts; and checked five places on the images (four agree; one bare-letter line favours reader B at two groups already marked as disputed or unread). Verdict: ready after fixes. Its 20 points (times, stamp wording, missing Escalation and registry lines, the miss not first in the Constable folder, counts, an over-sure "Oran") are fixed in this version.
- Checkers on main at ea8775f5dc plus this commit: `tools/holdout/check.py`: valid; `_check_profile.py`: valid (5 unknown fields); `_check_terms.py`: 0 hits; `_check_writeup.py --gate`: 0 new violations.

## Files

- Follow-up of 6 Dec 2026: `reading/compare_1673_1675.md`, `key_build/compare_1673/` (alignment tables, from `scripts/compare_1673.sh`), `scripts/anchored_align.py`, `scripts/c2_posthoc.py`, `scripts/build_key_v3.sh`, `scripts/build_pairs_v3.py`, `key_build/pairs_v3.json`, `verification/` v3 files (protocol, key v3 and its table, manifests and stamps, the two readings of f. 119r in `heldout3_readings/`, disputes, decisions, settled text, holdout and reference, RESULT_v3.json), `decryption/0913_keyv3.txt`, `decryption/1025ps_keyv3.txt`, `reading/0913_reading_keyv3.md`, `reading/0913_aligned_keyv3.tsv`, `translation/0913_keyv3.md`.

- `transcription/raw/`: two blind readings of the training letter (cipher and translation) and of the 13 Sep 1673 letter. Held-out readings in `verification/heldout_readings/` (C1) and `verification/heldout2_readings/` (C2).
- `transcription/`: settled training cipher, disputes and image decisions, translation of the cipher part; settled 13 Sep cipher and disputes.
- `key.tsv`, `key_build/`, `verification/`, `decryption/0913.txt`, `reading/`, `validation.tsv`, `scripts/` (as in `targets/monterrey1675`, sent in a separate pull request).
