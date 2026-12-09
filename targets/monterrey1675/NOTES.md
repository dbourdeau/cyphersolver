# monterrey1675: the Count of Monterrey to the Duke of Villahermosa, Madrid 1675 (BNE Mss/2408 and Mss/2410, lead 3982)

Status: in progress. Read in part: the key was recovered from the translations of the time in the same volumes ("key recovered based on adjacent plaintext") and passed two frozen held-out tests on letters it was not built from. One letter with no translation, 14 Aug 1675, was read with it in draft: 214 of 340 words read strictly (0.629), counting every emended, supplied or disputed word and every unread stretch as a hole.

**Follow-up of 6 Dec 2026.** The bare letters of 11 Sep and 9 Oct 1675 (Mss/2410 ff. 127r-128r, 233r-234r) were transcribed by two blind readers, settled on the image, frozen, and decoded with key v2 unchanged (601 of 652 and 443 of 494 groups in the key; a decode share, not a held-out test). Read with every departure marked: **177 of 246 words strictly (0.720) and 179 of 237 (0.755)**, with English translations. Together with 14 Aug, the three bare letters read 570 of 823 words strictly (0.693). Key v3 (key v2's alignment plus the 20 Nov letter) was built and frozen with the protocol of two tests on lead 3982's marginal clear of 8 May 1675 (Mss/2408 f. 139v), before the page was fetched: **key v2 passed (M3, char 0.7990 against a best control of 0.2990) and key v3 passed (M4, 0.8445 against 0.2984)**.

AI agents did all of this work on 3 Dec 2026, from about 00:45 to about 03:00 Eastern time (05:45-08:00 UTC). Stamp and test times are given in UTC. No person has checked any of it: not the transcriptions, the key, the tests or the reading.
- A lead agent (Claude Opus 5.5) settled the training letter, built the keys, wrote the protocols, ran the tests, read the bare letter and wrote this folder.
- Two helper agents (Claude Opus 5.5), RA and RB, transcribed every cipher text and every translation, each blind to the key and to the other's files.
- A third helper agent (Claude Opus 5.5) settled the disputes of the second held-out letter on the images, blind to every key, decode and reading.
- A cold check by a further agent of ours is recorded under `## Checks`.
- **6 Dec 2026, about 02:00-03:00 UTC:** a lead agent (Claude Opus 5.5) settled the bare letters and f. 139v, built key v3, wrote protocol M3/M4, ran the tests, decoded and read the letters of 11 Sep and 9 Oct 1675, wrote their English translations and the additions here; two blind helper agents (Claude Opus 5.5), readers C and D, transcribed the 11 Sep, 9 Oct and 8 May texts. The readings of 11 Sep and 9 Oct and their translations rest on the lead agent alone. A further agent of ours cold-checked the additions (`## Checks`).

## The letters

- **Holder and shelfmarks.** Biblioteca Nacional de España (BNE), Madrid, Mss/2408 (volume 1) and Mss/2410 (volume 3) of the letters to the Duke of Villahermosa. Catalogue: Inventario general de manuscritos de la Biblioteca Nacional, vol. VII (Mss/2408-2415).
- **Images.** BNE Digital record https://bnedigital.bne.es/bd/card?oid=0000010219, licence given there as CC BY 4.0. Viewer: `https://bnedigital.bne.es/bd/es/viewer?id=<volume>&page=N`, volume 1 = `c8c4fef0-4231-43f0-9270-c8a6f84a4215`, volume 3 = `bfbd5a5a-eabd-48d4-8a19-702b9371b46c`. Image numbers below are the viewer's page numbers; each is a double page. In volume 1 image N shows f. (N-5)v left and f. (N-4)r right; in volume 3 image N right is f. N recto. No image is in this folder.
- **The system.** Monterrey's letters from Madrid in 1675, signed "El Conde de Monterrey". A different cipher from his Brussels letters of 1674 (`targets/monterrey1674`): decoded with that key, 40-47% of these groups are not in it and the rest is nonsense.

| Letter | Folios (images) | Translation of the time | Used for |
|---|---|---|---|
| 24 Apr 1675 | Mss/2408 f. 149r-v (vol. 1 images 153 R, 154 L) | f. 150r-v (images 154 R, 155 L), the whole letter | training key v1 and v2 |
| 25 Sep 1675 | Mss/2410 ff. 163r-v and 166r (vol. 3 images 163 R, 164 L, 166 R) | f. 164r-v (images 164 R, 165 L), bound between the letter's leaves | held-out M1; then training key v2 |
| 20 Nov 1675 | Mss/2410 ff. 239r-240v (images 239 R to 241 L) | ff. 241r-242v (images 241 R to 243 L), dated 20 Nov 1675 | held-out M2 |
| 14 Aug 1675 (date from the Inventario; the month on f. 147r is under the library stamp, its visible start, A with a superscript, fits "Ag.to") | Mss/2408 ff. 147r-148r (vol. 1 images 151 R, 152) | none seen | read with key v2 |

## The cipher

- A syllabic nomenclator: 165 codes in key v2, a few of them nulls. Numbers of one to three digits stand for syllables or letters (3 n, 17 r, 18 s, 46 de, 51 re, 60 la, 63 lo, 68 no, 76 es, 88 yo, 194 V.E.).
- Syllables written out in clear letters stand for OTHER syllables: `sa` ma, `te` en, `em` se, `on` co, `in` ci. A barred z is que; a cross, capitals M and N and an opening compound sign also occur.
- Several codes give the same syllable (30, 18 and 13 for s). Everything here is inferred from the alignments; no key sheet of the time was found.

## Method

1. **Upstream check** (3 Dec, before any work): no target, claim or pull request on Monterrey's 1675 letters; lead 2253 (Brice Dudout, 4 Nov 2026, issue #254) covered them, and the maintainers re-issued this system as lead 3982 the same day.
2. **Transcription.** Two blind AI readers per text under one set of conventions (shapes only). The training letter was settled with reader A as pivot; the lead agent decided one dispute on the image (`transcription/0424_settle_decisions.tsv`).
3. **Key v1** (131 codes, `verification/key_v1.tsv`): monotone EM alignment (`scripts/em_align2.py`, the monterrey1674 `em_align.py` with an adjustable null prior) of the two cipher stretches of 24 Apr to the translation, seeded with 20 values taken from an unseeded run (`key_build/seed.json`); each code's value is its majority Viterbi segment.
4. **Held-out test M1.** Protocol (choosing the 25 Sep letter) stamped by FreeTSA at 06:18:01 UTC, before key v1 was frozen (it was written before the key was built; the stamps show only that it preceded the freeze); key v1 stamped 06:25:33 UTC; manifest of the held-out stamped 06:35:58 UTC; scored once.
5. **Key v2** (165 codes; `key.tsv` = `verification/key_v2.tsv`): the same alignment on 24 Apr plus 25 Sep. Protocol v2 (choosing the 20 Nov letter) stamped together with key v2, 06:45:08 UTC.
6. **Held-out test M2.** Two blind readers, given the folio extent so that they cropped only the cipher pages before locking their files; 164 disputes settled on the image by a third agent blind to the key (`verification/heldout_decisions_v2.tsv`, `verification/settler_notes.md`); manifest stamped 07:17:54 UTC; scored once.
7. **Bare letter** (14 Aug): key v2 applied unchanged to reader A's transcription (`decryption/0814.txt`) and to both readings group by group (`reading/0814_aligned_keyv2.tsv`), then read as sentences with every departure marked (`reading/0814_reading.md`).
8. **Bare letters of 11 Sep and 9 Oct 1675** (6 Dec): two blind AI readers, C and D (Claude Opus 5.5), transcribed both letters (`transcription/raw/0911_cipher_RC.tsv`, `_RD.tsv`, `1009_...`; agreement 0.90 and 0.91); their files were frozen and stamped (FreeTSA 2026-12-06 02:12:14 UTC, `verification/bare_freeze/`). The lead agent (who later built key v3; no blind settler) decided 9 disputes on image crops (`transcription/0911_settle_decisions.tsv`, `1009_settle_decisions.tsv`); elsewhere the pivot (C) stands, which also fixes the naming (`~z` for the barred z that reader D wrote `Z`; a partly lost group at the gutter as the visible group followed by `[lost]`). The settled texts, decisions and dispute lists and key v2 were frozen and stamped (02:15:09 UTC) before the first decode. Key v2 applied unchanged (`decryption/0911.txt`, `1009.txt`; `reading/*_aligned_keyv2.tsv`), read as sentences with every departure marked (`reading/0911_reading.md`, `1009_reading.md`) and translated (`translation/0911.md`, `1009.md`).
9. **Key v3** (219 codes, `verification/key_v3.tsv`, `scripts/build_key_v3.sh`): the key v2 alignment run on 24 Apr, 25 Sep and 20 Nov 1675; 12 values changed from v2 and 54 codes added. Three of the changes (80 on, 67 ni, 23 u) fit emendations the 11 Sep reading had already marked by sense before key v3 was built; for 80 = on the likelier cause is the writer's t and 8, which look alike, so that `to` (= on) was read as `80` in the training transcription, rather than a separate code. Frozen and stamped with protocol M3/M4 (2026-12-06 02:28:10 UTC). `key.tsv` stays key v2, and the readings use key v2.
10. **Held-out tests M3 and M4** (6 Dec): image 144 of volume 1 fetched after the freeze; its left page, f. 139v, ends Monterrey's letter of 8 May 1675 with two cipher stretches (main column lines 1-8 and 18-24, 234 groups), each with its clear written in the margin. Two blind readers (C, D) transcribed the main column, saved it, and only then the margin; one place settled (a stray token in reader C's file, by C's own note); reader C's margin text is the reference (D's differences not settled). Manifest stamped 02:49:35 UTC; each test measured once. Decodes `decryption/0508.txt` (key v2), `0508_keyv3.txt`; English translation of the marginal clear `translation/0508.md`. f. 139r, the start of the letter, was not fetched.
12. **Contemporary clear copies of the 11 Sep and 9 Oct letters** (reported 6 Dec 2026 by the contributor in a comment on PR #1331, after the readings above were frozen; the contributor transcribed both copies in PR #1380, `witnesses/`, with the group alignments in `witnesses/README.md`; the copy pages were not opened here, only the cipher side was checked against our settled transcriptions). 11 Sep: Mss/2408 ff. 115r-116r gives the letter in clear, with the docket 'Lo decifrado' on f. 116v; the signed original is Mss/2410 ff. 127r-128r. 9 Oct: Mss/2410 ff. 221r-222r, docket naming Monterrey. The copies supply words in the cipher stretches (the contributor quotes three stretches of the September letter and two of the October letter, with spelling normalised). Consequences recorded here: the decodes with key v2 and key v3 were made without them and stay what they are (a decode share, with the contributor's counts of 177/246 and 179/237 strict words); these two letters are not 'bare', and the strict shares record what the frozen key recovered before the copies were known. Two corrections originally recorded here have since been applied in `reading/` and `translation/`: September 'en que Dios nos castiga por nuestras propias manos' (the key reading has 'castigan nuestras propias manos'), and October 'en cualquier empeno en que V.E. y el Principe de Orange se pongan los ha de ir a buscar' (our draft translation reversed who seeks whom). Farah Laporte discussed the Prince's character in the September letter and cited Mss/2408 (2006-07, printed p. 101, n. 103; the printed page was not opened here). Round 18 (7 Dec 2026): the 'Reading from the contemporary copy' sections of `reading/0911_reading.md` and `reading/1009_reading.md` and the revised translation sections are read from the existing decipherment (not from the key); the key-based tables and counts are kept as scored. The contributor asks that the September decipherer, the unnamed October copyist and Laporte be credited; they are in `outcome.credits`.
11. **Statistical validation** (`docs/_validate.py`, `validation.tsv`): key v2 on the M2 held-out (1,265 read tokens, 131 types): -2.086 per letter on es-golden-age-nospace, against -3.553 for random keys (z 11.6) and -2.491 at best for keys annealed onto shuffled ciphertext (z 58.6): pass.

## Held-out tests

Upstream `tools/holdout/` (identical to origin/main at e2e561057c and ea8775f5dc), metric `char`, 200 shuffled-key controls, bar 0.70 with a margin of 0.30 over the best control, as in monterrey1674; the reason (a new letter brings unseen codes) is in the protocols. The manifests were first committed in a local repository; those commits are not in this history, so the order rests on the RFC 3161 stamps (`.tsr`).

| Test | Key | Held-out | Groups | Char score | Best of 200 controls | Result |
|---|---|---|---|---|---|---|
| M1 | v1 (24 Apr) | 25 Sep 1675 | 505 legible (515 in RESULT_v1, 10 illegible; 461 in key) | 0.7405 | 0.2321 (mean 0.1317, z 16.42) | pass |
| M2 | v2 (24 Apr + 25 Sep) | 20 Nov 1675 | 1,353 legible (1,361 in RESULT_v2, 8 illegible; 1,265 in key) | 0.7438 | 0.1794 (mean 0.1086, z 21.64) | pass |
| M3 | v2 (24 Apr + 25 Sep) | marginal clear of 8 May 1675, f. 139v | 234 (212 in key) | 0.7990 | 0.2990 (mean 0.1715, z 13.29) | pass |
| M4 | v3 (24 Apr + 25 Sep + 20 Nov) | the same | 234 (218 in key) | 0.8445 | 0.2984 (mean 0.1821, z 14.05) | pass |

Both are below the README example's 0.85.
- The freezes were not posted to the freeze registry (#1023), so under CONTRIBUTING they count as notices; the FreeTSA stamps give the times. A pass shows the code-to-value assignment is far from random on a letter the key never saw; it does not show that every value is right.

## Departures from the protocols

- **M3/M4 (6 Dec).** The protocol says "written about 02:30 UTC"; it was written about 02:27 UTC (stamp 02:28:10). The protocol named image "about 144"; the clear and both cipher stretches are on image 144 left, and nothing else was substituted. The held-out keeps the two struck groups at the start of line 1 (`~St ~ga`) and reader C's `e` and `à` at line ends (not seen by D) as the pivot has them. The lead agent who built key v3 settled the one dispute (a stray token). The freezes are FreeTSA notices, not posted to #1023.

1. **M1 blindness.** To find where the 25 Sep cipher runs, both readers opened low-resolution views of image 164, whose right page is the translation. Both say they read nothing of it before locking their cipher files. For M2 the extents were given and only cipher pages were cropped.
2. **M1 settling.** The lead agent, who built the key, looked at two strips; the image did not decide them and the pivot stands everywhere. For M2 the settling was done by an agent blind to the key.
3. **Translation settling.** The two readers' translations were not settled on the image in either test. They differ mostly in spelling; three M2 words where reader A marked doubt or loss were taken from reader B (`verification/reference_source_v2.txt`).
4. **M2 extent.** Two cancelled blocks (f. 240r lines 24-28, struck with wavy lines inside the stretch; f. 240v lines 24-29, scribbled out after it) were left out of the held-out before measuring.
5. **Times.** The M1 addendum says "about 07:05 UTC"; it was written about 06:35 UTC (stamp 06:35:58). Protocol v2 says "about 07:00 UTC"; it was written about 06:44 UTC (corrected in the v2 addendum). The protocol stamps cover a `.sha256` file holding the protocol's hash.

- **Frozen files and working paths.** The frozen protocols name the working folders (`reader_A`, `reader_B`, `output/monterrey1674_2026-12-02/scripts/em_align.py`). The alignment actually run is `scripts/em_align2.py` with its default null prior 0.2, which computes exactly what `em_align.py` does (the only change is that the prior can be set). The raw readings are in `transcription/raw/` and `verification/heldout*_readings/` here.

- **Names unified by the key's builder.** Before measuring, the lead agent (who built the key) unified sign names that the two readers wrote differently for the same shape: M1 `z` = `~z`, `#neq` = `+` (v1 addendum item 3); M2 the same, applied by `apply_settler.py` after the blind settler's decisions.
- **Extent cuts by hand.** `verification/heldout_settled_raw_v1.txt` and `_v2.txt` were cut from the settled files by hand: v2 keeps image 239 R lines 5-27, 240 L, 240 R (lines 24-28 replaced by a break), 241 L lines 1-9.

## Who read what

- **Lead.** Brice Dudout found lead 2253 (4 Nov 2026, issue #254); this system is lead 3982.
- **Translators of the time.** The translations made for the Duke of Villahermosa of 24 Apr, 25 Sep and 20 Nov 1675. Every word of those three letters rests on them, not on our key.
- **The 14 Aug letter.** No translation seen; its words rest on key v2 alone.
- **The 8 May 1675 letter (f. 139v).** Deciphered at the time in the margin (presumably by the Duke of Villahermosa's secretariat); lead 3982 (the maintainers' re-issue of Brice Dudout's lead 2253) pointed to it. Our readers transcribed cipher and clear on 6 Dec 2026 for M3/M4.
- **The 11 Sep and 9 Oct 1675 letters.** No translation seen; their words rest on key v2 alone. Transcribed by readers C and D, read by the lead agent (6 Dec 2026).

## Escalation

- Siblings: lead 3982's marginal clear of 8 May 1675 (Mss/2408 f. 139v) used as held-out M3/M4 (6 Dec). The volumes hold more translated Monterrey letters (Mss/2410 no. 73 was used as M2; Mss/2411-2414 hold others, by the Inventario): not yet aligned (not attempted). The start of the 8 May letter, f. 139r, not fetched.
- Clear pages: the 14 Aug letter has none on the pages held.
- Known keys: none found; the 1674 Monterrey key does not fit (40-47% of groups outside it).
- Print: no edition of this correspondence found (lead 2253 prior-art search, 6 Nov 2026; not repeated).
- Key rebuild: key v2 from two letters; a key v3 with the 20 Nov letter is the next step, tested on a further translated letter.
- Retry: the bare letters of 11 Sep and 9 Oct 1675 read with key v2 (6 Dec). Key v3 now exists (frozen 6 Dec); with it 640 of the 14 Aug letter's 671 groups have a value (key v2: 621), 614 of 652 for 11 Sep (601) and 458 of 494 for 9 Oct (443). The readings have not been redone with key v3 (not attempted).

## Remaining gaps

- The binding still obscures words in the two contemporary copies. The complete line-by-line transcriptions and comparisons are in [witnesses](witnesses/README.md). The Spanish readings and English translations now give the wording from both copies, alongside the reconstructions originally scored with key v2. Individual group values beyond the selected comparisons still require alignment.
- Codes not in key v2: 33 groups of the 14 Aug letter, 51 of 11 Sep, 51 of 9 Oct, and 54 codes in the M2 held-out (open-codes). The translated Monterrey letters of Mss/2411-2414 have not been aligned (not attempted). Readings with key v3 not redone (not attempted). The start of the 8 May letter, f. 139r (image 143 or 144 by the double folio stamps), not fetched or seen (not attempted).
- Unread stretches: 43 in the 14 Aug reading, 43 in 11 Sep, 35 in 9 Oct (open-codes).
- Groups lost in the gutter: the last group of 21 lines of f. 127v (image 128 left) and about 15 lines of f. 233v (image 234 left) (needs-physical-access: a gutter-safe image or the volume).
- The two cancelled blocks of 20 Nov 1675 (illegible in part: cancelled by the writer, some groups still legible; left out of M2).

## Maintainer review, round 5 (3 Dec 2026, PR #1217)
Integrated from PR #1217 (Andrew Beling) by Claude (AI agent) for Daniel Bourdeau, maintainer review (round 5):

- **Checked.** `sh scripts/check_all.sh` reproduces every derived file; `tools/holdout/check.py`: valid (two results,
  manifests match, stamps before the results); the 14 Aug count (214 strict words of 340, 0.629) recomputed with
  `scripts/count_reading.py`; `_check_profile.py`: valid.
- **English translations** written in review (`translation/0424.md`, `0925.md`, `1120.md` from the translations of the
  time; `translation/0814.md` from the draft reading).
- **Reading reviews**, by Claude (AI agent) for Daniel Bourdeau: **A** for 24 Apr, 25 Sep and 20 Nov (texts of the
  time); **B** for the 14 Aug draft reading, which builds sentences in places (Don Manuel de Lira and the consultation,
  "no tengo consuelo", "la experiencia del año passado") but not throughout (152L l6-9 and l17-24 do not build). Each
  unread stretch counts as one hole word, so the strict share is if anything high.
- **Credit.** Brice Dudout keeps the `new cipher` credit as finder of lead 2253 (issue #254), re-issued as lead 3982.
- **Write-up held** (Status: in progress): the marginal clear of 8 May 1675, the translated letters of Mss/2411-2414 and
  the bare letters of 11 Sep and 9 Oct 1675 are untried and have no outside blocker.

## Transcription doubts

- f. 139v (M3/M4): the struck `St ga` opening line 1 (reader D: a barred S or z); line-end `e` (l1) and `à` (l7, reader D `#caret 1`) seen by reader C only; l23 `so` / `10`, l24 `17` / `12`, `19 #endsign` / `12? #pflourish` (checked: image, undecided; pivot C).

- 11 Sep and 9 Oct 1675: the writer's t and 8 look alike (`to` / `80`, `te` / `8e`); readers C and D differ at 233R l15 and 234L l21 and in the reading two groups settled as 80 read as `to` (= on) by sense (128L l17, l22), marked as emendations; key v3 gives 80 the value on (checked: image, decode). 50 / so and 20 / 90 as in the earlier letters. 127R l25 `ro` / `70` and 233R l21 `90` / `go` are undecided on the image; the reading follows reader D (`70` al, `go` cho) by sense, marked.

- Monterrey's 5 and s look alike before o (50 / so); the image settler told them apart by shape in M2 (12 to reader A, 9 to reader B); in the training letter they stand as reader A read them.
- 12 / 13 and 2 / 3 in this hand are often not decided at this image resolution.
- Groups lost in the gutter of f. 149v and f. 239v-240v are marked `??`.

## Checks

- Follow-up of 6 Dec 2026: `sh scripts/check_all.sh` step 8 rebuilds key v3 (identical), the settled bare letters, decodes, aligned tables, the M3/M4 held-out and reference files and decodes, verifies the v3 manifests and recounts the readings; `tools/holdout/check.py`: M3 and M4 ok (order shown by the local commits and the FreeTSA stamps); `_check_profile.py`: valid; `_check_writeup.py --gate`: 0 new violations. **Cold check of the 6 Dec additions:** an AI agent of ours (Claude Opus 5.5) that built none of it, on 6 Dec 2026 about 02:58-03:15 UTC, reran every script twice on copies (check_all.sh, build_key_v3.sh, measure.py as a dry run on M3 and M4; all identical to what is shipped), verified every FreeTSA stamp against its manifest with the CA chain, recounted every figure, and checked about 300 groups on the images (no settled group found wrong; the differences are the shape ambiguities listed under `## Transcription doubts`). Verdict: ready with fixes; the fixes (settler disclosure, wording) are applied in this version. No page exists yet, so `_check_terms.py` has nothing to check.

- `sh scripts/check_all.sh`: every derived file reproduces from the raw readings (settled texts, disputes, decode, aligned table, held-out and reference files, pairs, manifests, key.tsv = key v2, reading counts).
- `sh scripts/build_key.sh`: rebuilds key v1 and key v2; every code and value is the same (131 and 165 codes, 0 differences).
- **Cold check.** An AI agent of ours (Claude Opus 5.5) that did none of the work checked both folders from the commits alone on 3 Dec 2026, about 07:20-07:50 UTC: it reran `check_all.sh` and `build_key.sh` twice, the four checkers and `_validate.py`; recomputed the four held-out scores with measure.py's own functions (all agree to 4 decimals), the stamp order and imprints, and the counts; and checked five places on the images (four agree; one bare-letter line favours reader B at two groups already marked as disputed or unread). Verdict: ready after fixes. Its 20 points (times, stamp wording, missing Escalation and registry lines, the miss not first in the Constable folder, counts, an over-sure "Oran") are fixed in this version.
- Checkers on main at ea8775f5dc plus this commit: `tools/holdout/check.py`: valid; `_check_profile.py`: valid (5 unknown fields); `_check_terms.py`: 0 hits; `_check_writeup.py --gate`: 0 new violations.

## Files

- Follow-up of 6 Dec 2026, M3/M4: `verification/heldout3_readings/` (the two readings of f. 139v, cipher and margin), `heldout_disputes_v3.tsv`, `heldout_decisions_v3.tsv`, `heldout_settled_v3.tsv`, `holdout_v3.txt`, `reference_source_v3.txt`, `reference_v3.txt`, `MANIFEST_v3.sha256` and stamp, `RESULT_v3.json`, `RESULT_v4.json`; `decryption/0508.txt`, `0508_keyv3.txt`; `translation/0508.md`.
- Follow-up of 6 Dec 2026: `transcription/raw/0911_cipher_RC.tsv`, `_RD.tsv`, `1009_cipher_RC.tsv`, `_RD.tsv`; `transcription/0911_*`, `1009_*` (disputes, image decisions, settled texts); `verification/bare_freeze/` (the two freezes and stamps); `decryption/0911.txt`, `1009.txt`; `reading/0911_reading.md`, `1009_reading.md`, `*_aligned_keyv2.tsv`; `translation/0911.md`, `1009.md`; key v3 (`verification/key_v3.tsv`, `key_v3_table.tsv`, `key_build/pairs_v3.json`, `scripts/build_key_v3.sh`, `scripts/build_pairs_v3.py`, `verification/MANIFEST_key_v3.sha256` and stamp); protocol M3/M4 (`verification/PROTOCOL_v3.md`, `PROTOCOL_v3.json`, `PROTOCOL_v4.json`).

- `transcription/raw/`: the two blind readings of the training letter (cipher and translation) and of the 14 Aug letter. The held-out readings are in `verification/heldout_readings/` (M1) and `verification/heldout2_readings/` (M2).
- `transcription/`: settled training cipher, disputes and image decisions, translation of the cipher parts; settled 14 Aug cipher and disputes.
- `key.tsv`, `key_build/` (pairs and seeds), `verification/` (protocols, keys, manifests, stamps, results, settling files).
- `decryption/0814.txt`, `reading/0814_reading.md`, `reading/0814_aligned_keyv2.tsv`, `validation.tsv`.
- `scripts/`: `check_all.sh`, `build_key.sh`, `build_pairs.py`, `em_align2.py`, `key_from_viterbi.py`, `settle.py`, `apply_settler.py`, `compare.py`, `decode.py`, `aligned.py`, `count_reading.py`, and the settling scripts of the held-out tests.
