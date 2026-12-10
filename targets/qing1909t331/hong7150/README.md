# A second key to the 洪 (Hong) book, from catalogue 7150 and its print, and the tests of the two keys against each other

Andrew Beling, with AI agents (Claude Opus 5.5), 9-10 Dec 2026. This folder sits inside `targets/qing1909t331/`
because it is the same code book: one key, one target. Nothing in the files above this folder is changed except a
short section of `../NOTES.md`, solution steps and one credit in `../profile.json`. Where the two keys differ, both
values are listed here for the maintainers' decision; `../key.tsv` is not edited.

## What missed first
- **Test 3 missed.** The upstream codes that this key lacks (41 C and 23 P values), added to it, raise the decoded share
  of 7144, 7145 and 7148 by 7-8 points, but the new adjacent pairs are not real Chinese more often than chance (1 hit in
  19 pairs; shuffled additions 0.2 on average, 99th percentile 2). The three telegrams stay *decoded, not read*.
- **This key had alignment slips.** Tests 2 and 4 show that the round-2 alignment of 7150 with its print slipped by
  one group in four stretches, and the cold check of 10 Dec 2026 found four more (04/46 r10; 05/2 r3, r5-r6, r7-r8).
  `data/corrections_after_test.tsv` lists 44 values corrected, added, withdrawn or left open after the tests (22 rows by
  the building agent, 22 by the cold check); none is tested. One of the five values on which the two keys disagree is ours by mistake (0144: upstream 允 is
  right), and one is withdrawn (0240).
- **The first freeze of this key was stamped after its run** (below). The tests of 9-10 Dec were stamped before.

## The key (`key_hong7150.tsv`, written by `scripts/build_key_hong7150.py`)
- **Source.** Catalogue 7150: Sheng Xuanhuai to the Grand Council and ministries, Shanghai, Xuantong 1/1/6
  (27-28 Jan 1909), 晚清國際會議檔案 vol. 7 item 108, telegram no. 81, PDF part 04 pp. 44-46 and part 05 pp. 1-2
  (printed pp. 3743-3747). Its clear text is printed in Sheng's collected papers, 愚齋存稿 (思補樓, 1939), 卷23 附 電奏補遺,
  請於禁煙開會時提議加收紙煙稅電奏 (Peking University Library copy on the Internet Archive, item 02106510.cn, image pp.
  87-89). The cipher has no book marker after its address; it shares its codes with the four telegrams marked 洪.
- **H1**, frozen 9 Dec 2026 (`frozen/H1_hong_key.tsv`, 218 values): the 7150 groups aligned one for one with the print
  (`data/H_align_7150.tsv`, `scripts/nwalign.py`), the majority code per character. Grade A = two or more consistent
  places, B = one. **H1r**: four one-digit misreadings corrected on the settled transcription (土 1721, 決 2328, 政 2876,
  第 5833; `scripts/build_H1r.py`). **After the tests**: 44 rows (`data/corrections_after_test.tsv`), each with its place,
  the print and the code order; 22 of them were found by the cold check of 10 Dec 2026.
- Every row of `key_hong7150.tsv` gives the 7150 places, the printed character there, the transcription check, the
  upstream value and grade, and whether the code order flags it.

## Transcriptions
- Two blind AI readers (B, round 1; D, round 3) for 7144, 7145, 7148, 7150 and 7153 (`transcription_B/`,
  `transcription_D/`); disputes of 7150 settled on the image by a third agent (A); `data/settled_<cat>.tsv`.
- A further blind AI reader (a helper agent, Claude Opus, 10 Dec 2026) read 174 cells of 7150 and the whole of 7153
  from the images, with no key and no earlier reading (`tests_2026-12-09/helper/`). It agrees with the settled reading of
  154 of the 174 cells of 7150; the 20 others are one-digit doubts listed in `tests_2026-12-09/results/t4_helper_7150.tsv`.
- For the cold check of 10 Dec 2026 a second blind helper (Claude Opus) read 18 rows of 7150 and 7153, the print and the
  item 139 column from crops, with no expected values; its readings are quoted below where they differ.
- The print of 7150 was read by three AI readers, who agree on all 436 characters but one (會/曾 at 至他國□詢; the
  print has 會).
- No person has checked the images. No images are in this folder (vol. 7 is on Wikimedia Commons as
  `SSID-12447211_晚清國際會議檔案_7_part_04.pdf`, `_part_05.pdf`, `_part_07.pdf`).

## Tests of 9-10 Dec 2026 (`tests_2026-12-09/`)
Plan, scripts and inputs hashed in `plan/MANIFEST.sha256` (sha256 e095a785...08ad07) and stamped by DigiCert's
RFC 3161 service at **10 Dec 2026 04:09:29 GMT** (`plan/MANIFEST.sha256.tsr`; `openssl ts -verify` passes with the
certificates in the reply). Tests 1-3 ran at 04:09:38-39 GMT by local file times only (the stamp proves that the plan,
scripts and inputs existed at 04:09:29, not when the run was), once, and gave identical output on a second run from a
clean copy and on two more runs in the cold check. About a quarter of an hour before the plan was stamped (22:53-22:55
EST on 9 Dec, by file times) the code-level comparison of the two keys had already been made (35 shared codes, 28
identical, 2 variant characters, 5 disagreements), and the building agent had looked at the alignment around the five
disputed codes; `plan/PLAN.md` says so. `plan/PLAN.md` also names two folders of our own work area that are not in this
repository: `output/qing_hong_compare_2026-12-09/` held that comparison (its result is quoted in the plan), and
`sources/raw/qing_opium1909_2026-12-09/tables/` the Unihan download that `fetch_unihan.py` rebuilds. The plan is left
byte for byte as stamped. It was written by the agent that built this folder (Claude Opus 5.5).

| Test | Question | Mark set in advance | Result |
|---|---|---|---|
| 1 | Does H1 (from 7150 only) give the upstream reading of 7153? | C groups H1 covers: agreement >= 0.90 and above 1,000 shuffled keys | **mark met, but not blind** (below): 28 of 29 C groups (25 same, 3 variant characters; 21 of 22 distinct codes); shuffled keys at most 4 |
| 2 | Is H1 ordered by radical, with strokes rising inside a radical? | A and B above 10,000 shuffles, B >= 0.75 | **pass**: A 0.401 (shuffles at most 0.055), B 0.780 (at most 0.644) |
| 3 | Do the upstream codes H1 lacks make 7144, 7145, 7148 read? | new-pair hits above the shuffled 99th percentile and >= 3 | **miss**: 1 hit in 19 new pairs (99th percentile 2) |
| 4 | The five disagreements, at the source | rule in `plan/PLAN.md` | three ours, one upstream, one open (below) |

- **Test 1 is a measurement, not a blind test.** Its mark was written after the code-level comparison had shown the
  one C disagreement (0144), so it could not fail by surprise. What makes the agreement independent evidence is the key's
  own freeze: H1 is in `frozen/MANIFEST.sha256`, time-stamped by DigiCert at 9 Dec 2026 10:18:27 GMT, and this target was
  first committed upstream at 23:34 GMT that day (commit 1b30cc7075). H1 was made before the upstream key existed.
- **Test 1, P and U groups.** Of the 38 probable groups, H1 covers 14: 10 agree (之 0044, 到 0299, 以 0392, 助 0610,
  次 2772, 美 4833, 等 5878, 見 6611, 請 6853), 4 differ (4152, 1026, 5893, 0240). H1 has none of the 5 open codes (1424,
  6981, 2133, 3720, 4749).
- **Test 1, transcriptions of 7153.** Ours and upstream: 100 of 118 groups identical, 7 unsettled in ours, 11 different
  (`results/t1_reproduce.json`; three readings each in `results/t4_helper_7153.tsv`). Where 7150 bears on them:
  2228 決: our two readers and both helpers read 2328 here, but 7150 does not settle it: its one 決 group is read 2324,
  2824, 28?4 and 2324 (2328 only as an alternative), so H1 has 2324 and H1r 2328, and both are left open
  (`data/corrections_after_test.tsv`); 6422 贊: all three read 6421, H1 has
  贊 = 6421 from 7150; 1215 大: ours and the helper read 1211, H1 has 大 = 1211 (grade A, many places); 6611 見: our readers
  and the helper read 4611, but H1 has 見 = 6611 from 7150, which supports the upstream reading. 0004 for upstream 0007
  (group 27): our two readers and the first helper read 0004, the cold check's helper 0007; 三 is 0004 at three places
  in 7150 and at group 51 here, so 0004 is likely, but the image alone does not settle it.
- **Test 2.** Secondary: H1 from code 0100 up A 0.405, B 0.775; the upstream C values alone A 0.274, B 0.893 (shuffles
  at most 0.097 and 0.857, 28 pairs); the two together A 0.442, B 0.806. Twelve H1 entries are out of place; three of
  them are among the 12 marked doubtful in the cold check of 9 Dec 2026, and most of the others sit in slipped stretches
  (所 2420 and 總 1358 in two found by the cold check of 10 Dec). The cold check reran the statistic with other radical
  and stroke systems from the same Unihan release (second kRSUnicode values, total strokes, Adobe-Japan1, Kangxi
  dictionary order): A 0.32-0.40 and B 0.76-0.78, each above its own shuffles, so the pass does not hang on the system,
  though B is close to its mark of 0.75 under two of them. The test shows only that the values follow the order: a key
  filled in from code position would pass as well, and H1 means something here because its values come from the print. On plants (20 synthetic books with 10% of entries displaced) the tool passed 20 of 20, and 0 of 20 shuffles.
- **Test 3.** Decoded share with H1 / with the upstream C additions / with C and P: 7144 51.1 / 53.3 / 57.8%; 7145
  43.6 / 47.3 / 50.9%; 7148 38.6 / 41.7 / 46.5%. The new characters add closing formulas (回堂, 示, 玉[麟]等 at the ends of
  7144 and 7148) and short fragments (准入會 in 7145; 英員意見只可 in 7148), not sentences. Under the strict count (P values
  as holes) none of the three reaches 60%. They stay *decoded, not read*.

## The five disagreements (test 4)
Checked on the images: the 7150 groups at every place (readers B and D, the helper, and the building agent's own look at
0144, 0240 and 0441) and the item 139 decode at 均經□□. The printed characters come from the three readings of the print. The rest is
inferred from the alignment and the code order. The cold check of 10 Dec 2026 looked again at every 7150 place of the
five codes, the print at each, and item 139, itself and through a second blind helper: the digits 0144 (both places),
1026 (both), 4152 and 5893 read the same (5893's last figure looks like a 3, once taken as a possible 2); 0240 is read
0440 by the checker and 0140 or 0240 by its helper; the print reads as quoted; after 均經 item 139 has 先.

| Code | H1 | Upstream | Verdict | Basis |
|---|---|---|---|---|
| 0144 | 遽 | 允 (C) | **upstream** | In 7150, 0144 stands next to 允 at both places (德法亦允行; 未必遽允然). Re-aligned one for one, both are 允; 遽 is 6728. Order: 儿.2 before 先 0148 and 充 0150. The blind helper reads 允從 in the docket summary. In item 139 the character after 均經 looks like 先 on the facsimile (also to the blind helper); 0148 = 先 elsewhere, so this does not change the value. |
| 1026 | 將 | 多 (P) | **ours** | Two places in 7150, one for one with the print (進項將何抵還; 公理將來紙煙). Order: 寸.8 before 對 1031 (寸.11). 7153 then reads 現將到京 ("is now about to reach Peking"); item 143 says the British and American delegates left for Peking by Hankou on the 8th. |
| 4152 | 現 | 甚 (P) | **ours** | One place in 7150 (現行新政禁煙, the first body group). Order: 玉.7 next to 理 4154 (玉.7) and after 玉 4121 (upstream). |
| 5893 | 答 | 表 (P) | **ours** | One place in 7150 (宣懷答以禁煙), between 懷 3744 and 以 0392 (both keys have 以 0392). Order: 竹.6 next to 等 5878 (竹.6) and before 簡 5952 (竹.12). Item 143 has the same phrase in the same request: 會晤時尚望慰勞一切，以答協助美意. |
| 0240 | 優 | 其 (P) | **ours withdrawn; open** | 優 is 0589: the 7150 stretch 熱心優厚 is 3906 3501 0589 and a group read 0240 by reader B, 0440 by reader D and the helper (the building agent reads the writer's open 4, so 0440; the cold check's helper 0140 or 0240). If it is 0440, 厚 = 0440 and upstream 其 (P) stands untouched; if 0240, 7153 reads 以答厚意. |

With these, the passage of 7153 reads 盡力贊助，現將到京，接見時請慰勞，以答其(?)意.

The four stretches found by the cold check bear on three more upstream codes (not tested; `data/corrections_after_test.tsv`):
7150 re-aligned gives 及 = 0183 and 代 = 0388 (read 0384 by one reader), as upstream has them (C and P), and 電 = 6981,
one of the five open codes: 7153 would read 稟承堂憲電示 where upstream has 稟承堂憲[…]示 (訓 guessed, not counted).

## Earlier test of H1 (round 2, 9 Dec 2026)
`frozen/PREREG_H1.md`, `scripts/heldout_hong.py`, `data/heldout_H1_stdout.txt`: H1 on reader B's transcriptions of 7144,
7145, 7148 and 7153, share of decoded neighbouring pairs found in independent clear texts against 1,000 permuted keys:
pass on 7144 (0.296 against at most 0.148), 7148 (0.273 / 0.182) and 7153 (0.182 / 0.136), 7145 undecided (14 pairs).
**The order of freeze and run rests on local file times**: the key and plan were hashed at 04:50-04:51 EST and the run
was at 04:51:14 EST; FreeTSA failed, and DigiCert's stamp of the manifest (`frozen/MANIFEST_digicert.tsr`) is of 10:18:27
GMT, after the run. Keys that keep each character's frequency band reach the same scores at their maximum
(`scripts/control_common_hong.py`). `frozen/MANIFEST_round3.sha256` names files by their working paths (`hong/data/...`;
the same files are in `data/`).

## Prior readers and credits
- The Foreign Ministry's clerks decoded these telegrams in 1909; no decrypts of 7144, 7145, 7148 or 7150 are filed in the
  volume (index vol. 1 part 02 pp. 29-34; items 110, 111, 113, 116, 117, 139, 140, 143 opened).
- Sheng Xuanhuai's telegram (7150) was printed by the editors of 愚齋存稿 in 1939; that print is the source of this key.
- The First Historical Archives of China edited the facsimiles, dockets and captions (2008).
- Daniel Bourdeau catalogued the group (7-8 Dec 2026), noted the printed witness of item 108 (7150) in his sweep, and
  recovered the upstream key and reading of 7153 from items 139, 143 and the docket (this target). His description of
  the book's order is what test 2 tests.
- Wang Dong (王东), 新闻与传播研究 2025 no. 3: the 洪 book was issued by the Foreign Ministry in 1902; no table printed.

## Remaining gaps
- 7144, 7145, 7148: 42-54% of body groups undecoded with H1 and the upstream additions - blocker: open-codes
- The 44 after-test rows and 0441 (德 or 法 in 7150; upstream 德 = 1441) - blocker: open-codes; not tested
- 0240/0440 at 7150 part 04 p. 46 row 12 - blocker: illegible on the facsimile
- Upstream's other 洪 telegrams of the delegation (items 109, 120, 122 of vol. 7) were not opened here

## Reproduce (from this folder; Python 3.12)
- `python3 scripts/build_key_hong7150.py` writes `key_hong7150.tsv`.
- Tests of 9-10 Dec: `cd tests_2026-12-09; python3 fetch_unihan.py` (rebuilds the 2.5 MB Unihan extract, not committed,
  and checks its hash); `shasum -a 256 -c plan/MANIFEST.sha256`; then `python3 scripts/t1_reproduce.py`,
  `t2_order.py`, `t3_extend.py` (outputs must equal `results/`); `python3 scripts/t2_order.py plants` for the tool check;
  `python3 scripts/t4_helper_compare.py` (written after the stamp) for the three-way transcription tables.
- Round 2 and 3: `python3 scripts/heldout_hong.py`; `python3 scripts/compare_BD.py <cat>` then `scripts/settle_A.py`;
  `scripts/build_H1r.py`; `scripts/hong_readings.py`; `scripts/control_common_hong.py`; `scripts/selfcheck_7150.py`.
