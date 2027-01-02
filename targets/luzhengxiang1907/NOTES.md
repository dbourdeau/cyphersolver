# Lu Zhengxiang (陸徵祥) at The Hague, Hong (洪) book: 8567, 8569 and 8572 read; 8568, 8570 and 8574 read in part; 8571 and 8573 decoded, not read

Status: read in part, open avenues

## Source
晚清國際會議檔案 (First Historical Archives of China; Guangling shushe, 2008), vol. 3, items 272-278, PDF on Wikimedia Commons:
https://upload.wikimedia.org/wikipedia/commons/5/57/SSID-12447207_%E6%99%9A%E6%B8%85%E5%9C%8B%E9%9A%9B%E6%9C%83%E8%AD%B0%E6%AA%94%E6%A1%88_3_part_14.pdf
(PDF pages 37 = docket of item 274, 38 = telegraph form of 8572). SHA-256 of the file 9505933e…a87e473, as in
`research/sweep_2026-12-12_qing_lu/README.md`. Other facsimiles: vol. 2 part 04 https://upload.wikimedia.org/wikipedia/commons/e/ef/SSID-12447206_%E6%99%9A%E6%B8%85%E5%9C%8B%E9%9A%9B%E6%9C%83%E8%AD%B0%E6%AA%94%E6%A1%88_2_part_04.pdf
and vol. 3 part 15 https://upload.wikimedia.org/wikipedia/commons/4/40/SSID-12447207_%E6%99%9A%E6%B8%85%E5%9C%8B%E9%9A%9B%E6%9C%83%E8%AD%B0%E6%AA%94%E6%A1%88_3_part_15.pdf
(SHA-256 d96e6efa…7480 and 2f0bc715…83d2, as in the sweep README). No image is in the folder.

## Parallel clear texts (issue #2596, Luxia, 17 Dec 2026)
Luxia (GitHub eighthball888) found six items in the same edition that keep both the receiving clear copy (電文) and the
telegraph form (電碼) of one Hong telegram. The form is cut into four-figure codes from the first figure, as for Lu's own
telegrams, and code i is character i of the clear copy (`parallels.py`, output `parallels.tsv`). Each pair was checked on the
Commons facsimile on 17 Dec 2026 (clear copy, every group of the form, the word count in the header):

| pair | item | facsimile, PDF pages | sender, year | characters | groups / words on the form | slips left out |
|---|---|---|---|---|---|---|
| V2-074 | vol. 2 item 74 | vol. 2 part 03 (https://upload.wikimedia.org/wikipedia/commons/b/bb/SSID-12447206_%E6%99%9A%E6%B8%85%E5%9C%8B%E9%9A%9B%E6%9C%83%E8%AD%B0%E6%AA%94%E6%A1%88_2_part_03.pdf), pp. 4, 6 | Liang Cheng, Washington, 1907 | 36 | 29 / 31 | 7447 (處, two figures swapped), 6763 (茲) |
| V2-106 | vol. 2 item 106 | vol. 2 part 08 (https://upload.wikimedia.org/wikipedia/commons/7/7f/SSID-12447206_%E6%99%9A%E6%B8%85%E5%9C%8B%E9%9A%9B%E6%9C%83%E8%AD%B0%E6%AA%94%E6%A1%88_2_part_08.pdf), pp. 1, 3 | Lu, The Hague, 1907 | 25 | 20 / 22 | none; 5167 紹 was probable (row 3 group 4: 43516 or 43576) until 27 Dec 2026 |
| V2-119 | vol. 2 item 119 | vol. 2 part 08, pp. 22, 24 | Lu, The Hague, 1907 | 40 | 32 | none |
| V2-120 | vol. 2 item 120 | vol. 2 part 08, pp. 25, 27 | Lu and Qian Xun (駐和錢 in the clear copy's heading), The Hague, 1907 | 50 | 40 | 0711 (group written with four figures) |
| V2-137 | vol. 2 item 137 | vol. 2 part 09 (https://upload.wikimedia.org/wikipedia/commons/3/33/SSID-12447206_%E6%99%9A%E6%B8%85%E5%9C%8B%E9%9A%9B%E6%9C%83%E8%AD%B0%E6%AA%94%E6%A1%88_2_part_09.pdf), pp. 18, 20 | Lu and Qian Xun, The Hague, 1907 | 23 | 19 / 21 (faded) | none |
| V5-021 | vol. 5 item 21 | vol. 5 part 10 (https://upload.wikimedia.org/wikipedia/commons/2/28/SSID-12447209_%E6%99%9A%E6%B8%85%E5%9C%8B%E9%9A%9B%E6%9C%83%E8%AD%B0%E6%AA%94%E6%A1%88_5_part_10.pdf), pp. 20, 22, 23 | Lu, 1907 | 28 | 23 / 25 | 0704 (同); row 6 regrouped 62170 92894 as the Telegraph Bureau note on p. 23 says |

SHA-256 of vol. 2 part 08: 90902425…d8ddd4 (checked by the maintainers' review). The other three files were read as page
renders from Commons (1920 px); their SHA-256 values in the issue (14beef2b…, 2ee6abd0…, 0adb7385…) were not checked here.
Together: 202 positions, 198 with a value, 133 codes. 42 of them were already in the settled tables (strict table, t331 C, 2199, Paris 7157, the 8572 docket) and agree.
Disagreements with tables in the repository: 1402 (H1-B frozen 律; 川 four times here, in three of the pairs; 律 is 1422, grade C in t331 and in
V2-119, so the H1-B value is a slip); 6981 (訓 in t331, grade U; 電 here twice); 0144, 4814, 7620 (old H1-B values, already
corrected in `hong7150/data/corrections_after_test.tsv`). "0 conflicts" in the issue holds only after its script takes 12
codes out of the strict table (`skip7150`); those are the cases above and the probable values below.
Two other values come with the issue: 0181 = 又 (the strict table has 卮, grade C, from one 7150 place; no pair contains
0181; 又 rests on the re-aligned 7150 stretch, the radical order 又 before 及 0183 and 取 0186, and the 8568 docket 又預會):
entered as probable, 卮 struck. 1333 = 宗 / 1353 = 寄 (Paris 7157 and Sa Yintu 2199): 1353 = 寄 (Beling's 2199 parallel)
replaces 宗 in `key.tsv`; 1333 does not occur in these telegrams. The 37 context values of the issue (戰, 第, 紛, 爭, 解 ..., and the day 軫) and the
Yao #2182 values are kept apart in `proposals.tsv` and are never counted as read.

### Eight more pairs (issue #4387, Vincent Johansson with Google Gemini, 27 Dec 2026)
Three more items of the same edition keep both the clear copy and the form; for five telegrams of Lu the clear text is printed in
清代軍機處電報檔匯編, vol. 31 (Commons SSID-13737666). The contributor read all forms and clear texts again without correcting anything;
every slip or doubtful figure is an exclusion in `parallels.py`.

| pair | form | clear text | sender, year | characters | left out |
|---|---|---|---|---|---|
| V6-081 | vol. 6 part 04, p. 33 | same file, p. 32 | Qian Xun, Rome, 1909 | 10 | 6970 |
| V5-025 | vol. 5 part 16, p. 19 | same file, p. 17 | Huang Gao, 1907 | 26 | 4832 (underlined slip) |
| V9-005 | vol. 9 part 11, pp. 7-8 | same file, p. 6 | Wu Tingfang, Washington, 1909 | 76 | 0757 (position 18), 2010, 3817, 6784, 7636 |
| V2-178 | vol. 2 part 11, p. 23 | vol. 31 no. 339, p. 156 | Lu, The Hague, 1907 | 36 | 0367, 0633, 4552, 4625, 7454 |
| V2-182 | vol. 2 part 11, p. 29 | vol. 31 no. 367, p. 169 | Lu, The Hague, 1907 | 41 | 0694, 4276, 5167 |
| V2-199 | vol. 2 part 16, p. 2 | vol. 31 no. 584, p. 247 | Lu, Naples, 1908 | 13 | 0523 |
| V3-204 | vol. 3 part 01, p. 6 | vol. 31 no. 613, p. 265 | Lu, Cairo, 1908 | 19 | none |
| V3-206 | vol. 3 part 01, p. 9 | vol. 31 no. 639, p. 277 | Lu, 1908 | 22 | 0393, 2315, 2419 |

Together 243 positions, 224 with a value, 166 codes, no conflict with the first six pairs; all fourteen pairs give 243 codes.
14 codes of the eight telegrams become sure: 假 0523, 向 0760, 期 2852, 轉 6308, 酌 6564, 遵 6718, 誥 6845, 難 7063, 陽 7196 (new) and
即 0347, 代 0388, 奏 1227, 未 2974, 紹 5167 (probable before). 5167: the form of V2-182 has the groups 43516 71629, as V2-106, and is
clear; the print of V2-182 has 昭 there, a slip for 紹, so V2-182 itself is not counted as a witness.
Checked on the Commons images by the maintainers' review: V5-025 and V2-182 with their clear texts (first round), and the forms of
V6-081, V9-005, V2-178, V2-199 and V3-206 (second round, 1920 px): the groups that carry these values agree. The third
group of V9-005 row 4 is partly covered by a gloss and can be 51403 or 57403; it is left out since 27 Dec 2026, on the contributor's second look at the large scan. 各 0751 stands clear in row 8, so no value is lost. V3-204 and the clear texts
of the second round were not opened. Brice Dudout's agent read six of the pairs separately from small images; the differences
were settled by the contributor on larger ones.
Test: vol. 2 item 180 (catalogue 11402, printed clear text in vol. 31 no. 360) was kept out of the pairs. Without it the fourteen
pairs and the key give 19 of its 25 characters, all right, and no wrong one; six codes have no value.

### 8567, 8568 and 8569 are printed in clear (PR #4461, Brice Dudout, 27 Dec 2026)
清代軍機處電報檔匯編, vol. 30 (Commons SSID-13737664), prints the clear text of three of the eight telegrams: 8567 = no. 838, p. 410
(PDF p. 482); 8568 = no. 847 and 8569 = no. 848, p. 413 (PDF p. 485). The review opened both pages (27 Dec 2026): the three texts are
there as copied in `dudout/clears-2712/clears.txt`, with 15, 31 and 33 characters for 15, 31 and 33 codes. So the content of 8569 was
known before; the reading here was made without the print. The print confirms all 31 sure characters of 8569 and the two proposed ones
(令 0391, 軫 6272). It has 駐 for 6845 at the start of 8568: a slip for 7845, as supposed. The counts in this file are still those of
`key.tsv` without the new values. `dudout/clears-2712/` has seven more pairs and 138 further values (100 with one witness), not yet taken
into `key.tsv`; with them 8570 has 125 of 163, 8571 55 of 80, 8573 17 of 26 and 8574 18 of 21: no state changes for these four.

### Fuller reading of five telegrams (issue #4586, cclodty with Claude, 28 Dec 2026)
`cclodty/five-2812/` has new copies, decryptions, readings and translations of 8567, 8568, 8570, 8571 and 8573, with their own `key.tsv` and `decode.py`. They use `key.tsv` of this folder
(grade C) and the merged values of PR #4461; values from context stay holes. The files of 17 to 27 Dec 2026 in this folder are kept as they were. Counts by the README read bar:

| no. | received | characters | sure | probable | doubtful figure | by place and sense | doubtful | unread | sure share | state |
|---|---|---|---|---|---|---|---|---|---|---|
| 8567 | 21 May 1907 | 15 | 14 | 0 | 0 | 1 | 0 | 0 | 93.3 % | read (short-text floor) |
| 8568 | 23 May 1907 | 31 | 25 | 0 | 2 | 4 | 0 | 0 | 80.6 % | read in part |
| 8570 | 20 Oct 1909 | 163 | 133 | 3 | 0 | 25 | 2 | 0 | 81.6 % | read in part |
| 8571 | 23 Oct 1909 | 80 | 54 | 0 | 4 | 14 | 6 | 2 | 67.5 % | decoded, not read |
| 8573 | 6 Jan 1910 | 26 | 15 | 0 | 4 | 3 | 3 | 1 | 57.7 % | decoded, not read |

Counted texts (read or read in part), with 8572, 8569 and 8574: 229 of 273 words (83.9 %). 8567 (by the short-text floor) and 8568 (in part) are also printed in clear (PR #4461). For 8570 the maintainers
may prefer another state: it is over 80 %, but many clauses still have a character known by place and sense only. The table further down has the counts of 27 Dec 2026.

## Book
The Hong book of the Waiwubu (1902), rebuilt in `targets/qing1909t331` (Daniel Bourdeau) and `targets/qing1909t331/hong7150`
(Andrew Beling, with AI agents). The receiving dockets of items 272 and 276 note 洪 in red by hand. The figure stream of
Lu's telegrams is cut into four-figure codes from the first figure (as in PR #1873, Craig Vander Galien); on the forms of 8570
and 8572 the clerk put a dot at a nearly fixed place in each group (column 1 after figure 4, column 2 after 3, column 3 after 2,
column 4 after 1), which marks the same boundaries; on 8572 the dots of 68228 and 94499 sit one figure off. The six parallel
pairs above follow the same cut.

## Key (17 Dec 2026, extended 27 Dec 2026)
`key.tsv`: 135 values that occur in the eight telegrams. Grade C (120): the fourteen parallel pairs (89 of their codes occur here),
the docket of 8572, Sa Yintu 2199 (Beling, #2254), the Paris 7157 quotation (Vander Galien, #1873, as in `targets/qingsa1909`),
and the PR #1873 strict table (the key tested in T1). Grade P (14): 0181 又, the day 江, and values outside the strict
table (t331 grade P, 7150 after test). One marker (3163 洪). `key_k0plus.tsv` is the key of 14 Dec 2026, kept as it was; the
decode of that date is in the git history. Values from parallels that changed a grade: 祥 4499, 部 6500, 法 2379, 者 4814,
飭 7620, 電 6981 (P → C); 外 1672 (P → C, Paris 7157). `proposals.tsv`: 46 values (12 from Yao #2182, 34 context values of #2596); eight
of the 54 of 17 Dec 2026 were confirmed by the pairs of #4387 and moved to the key.

## Test of the book on Lu's telegrams (pre-registered, before any decoding)
Plan, keys and script hashed and time-stamped (RFC 3161, DigiCert, 14 Dec 2026 11:00:28 GMT). Key = the stricter table of
PR #1873 (218 values from t331 C and 7150 H1, no value from Lu's telegrams). Score: share of adjacent decoded pairs attested as
bigrams in 清史稿, pooled over the 8 telegrams (8567-8574): 23/30 = 0.767 against a 99th percentile of 0.633 in 1,000 shuffled
keys (max 0.733), p = 0.001. The 午 book gives no pair. Most of the signal comes from 8570.

A second test (T2) of an extended key (29 probable values drawn from 8570, 8572, 8573 by code place and context, stamped
14 Dec 2026 11:55:05 GMT) on the held-out telegram 8571 FAILED: 5/9 pairs against a 99th percentile of 0.78, p = 0.30.
None of those 29 values is used here as such. 批 and 件 rest on the docket of 8572. The day code was 沁 in that key; the date
(below) gives 江. 8571 also lacked a whole group (below), which T2 could not know.

## Holdout check of the parallel key (issue #2596)
Luxia scored the key without any value from the Lu telegrams (the strict values and the parallel values, 批/件 removed) on the
streams of vol. 2 items 178, 180, 182 as transcribed by the 7 Dec 2026 sweep (`research/sweep_2026-12-07_500_qing_hague/telecode_trials.json`,
untouched): docket characters found 12 of 34 (p = 0.0001, 10,000 shuffled keys), bigrams attested in four repo clear texts 2 of 18
(p = 0.005); the parallel values alone: dockets 4 of 34, bigrams 0 of 5 (p = 1.0). With every tier (proposals included) 17 of 34.
On 8571 with the added group: 39 of 80 codes in that key (5 of 79 before). The issue's script reproduced every number on main
8f5713e6930 (maintainers' review, 17 Dec 2026). It is a holdout check, not a double-blind test: the streams are untouched, but
the dockets used to score are the submitter's reading, the score is a set intersection of docket characters with decoded
characters, and the hashes given in the issue carry no timestamp. The bigram result is weak.

## Transcription
Two blind passes by separate Claude Opus 5.5 agents from the scan, merged by a fixed rule (figure kept where both agree);
no disagreement on 8572; a hostile review re-read the 9 groups on the image. The first figure of 31631 has a closed lower
loop that looks like 8; it is read 3 (the 洪 marker that opens 8570, 8571, 8573). Two human shape sheets answered by Brice
Dudout (LZ1: 18 figures; LZ2: 14 figures; 2 controls right on each) set or confirmed figures in 8570, 8573, 8574 (listed under
Transcription doubts). On 17 Dec 2026 the nine figure changes proposed in #2596 and its missing group were checked on the
images: seven changes and the group were applied; two (8568 group 20, 8571 row 2 col. 3) cannot be decided on the image and
were left as they were.

## Date and day code
Form: "Haag", 2.25 p.m., "1/15" (or "11/15") under Nr. Docket: received 宣統元年十月初四日. Anchor in the same volume (item 277):
宣統元年十一月初三日 = 15 December 1909. New moon computed (Meeus) 13 Nov 1909, 10.20 Peking time, so 十月初一 = 13 Nov and
初三 = 15 Nov 1909: sent 15 Nov at 2.25 p.m. (about 9.45 p.m. Peking), received on 初四. Day 3 = 江 in the 韻目 day codes.
2311 lies in the 水 zone of the book (法 2379, 洋 2397 in 7150), but 決 2228 is graded C in t331 at 水+4, before a 水+3
character at 2311: an upstream conflict, so 江 stays probable.
8574 ends with 有 (2842, grade C), day 25; the form is dated the 6th, and 6 March 1910 is 宣統二年正月二十五 (conversion made
here, not checked against a printed table), the day before the receiving date 二十六 on the docket.
The docket of 8573 is dated 宣統元年十一月二十五日: about 6 January 1910 (conversion made here, assuming 十月 has 30 days; not checked against a printed table; the catalogue entry gives 1910-01-06).

## The eight telegrams
This section is the state of 27 Dec 2026. For 8567, 8568, 8570, 8571 and 8573 the counts and states of "Fuller reading of five telegrams" above replace it.

Files: `transcription-<cat>.txt`, `decryption-<cat>.txt` (`python3 decode.py transcription-<cat>.txt key.tsv`), `reading-<cat>.md`
(marked text, grades, counts) and `translation-<cat>.md` (8569, 8570 fragments, 8574; 8572 in `translation.md`).
Counts (one code = one character = one word; sure = grade C; probable, proposed and valueless codes are holes; padding not counted):

| cat. | item | codes | sure | probable | proposed | no value | sure share | state |
|---|---|---|---|---|---|---|---|---|
| 8572 | 274 (vol. 3) | 10 | 9 | 1 | 0 | 0 | 90 % | read (short-text floor: 1 hole) |
| 8569 | 96 (vol. 2) | 33 | 31 | 0 | 2 | 0 | 93.9 % | read (short-text floor: 2 holes) |
| 8574 | 278 (vol. 3) | 21 | 17 | 1 | 3 | 0 | 81.0 % | read in part |
| 8567 | 91 (vol. 2) | 15 | 11 | 1 | 2 | 1 | 73.3 % | decoded, not read |
| 8568 | 94 (vol. 2) | 31 | 19 | 3 | 4 | 5 | 61.3 % | decoded, not read |
| 8570 | 272 (vol. 3) | 163 | 113 | 12 | 34 | 4 | 69.3 % | decoded, not read |
| 8571 | 273 (vol. 3) | 80 | 45 | 5 | 16 | 14 | 56.3 % | decoded, not read (burned for tests) |
| 8573 | 276 (vol. 3) | 26 | 16 | 1 | 1 | 8 | 61.5 % | decoded, not read |

Counted texts (read or read in part): 8572, 8569, 8574, 57 of 64 words read (89.1 %). Over all eight: 261 of 379 codes sure
(54 of 64 and 238 of 379 before the pairs of #4387). 8569 is read under the short-text floor (2 holes). 8574 is under it (4 holes):
read in part. Both build one sentence from end to end:
- 8569: 和會需員，可否由大部向法部商調員外施紹常，飭[令]遵陸速來參贊會務，至盼。祥。[軫] "The Conference needs staff: could the
  Ministry ask the Ministry of Justice to transfer the under-secretary Shi Shaochang, and [order] him to come quickly by land
  to assist the Conference?" The docket (item 96) has the same request (請調法部員外郎施紹常參贊會務).
- 8574: [補][送]會約，除[第]十二約外，{餘}十三件均批准存儲。祥。有 "… the Conference conventions: apart from [No.] twelve, the {other}
  thirteen are all ratified and deposited." Docket (item 278): 爲補送會約事.
8570 has 69 % sure codes, but its 34 proposed values (the convention titles, 條 ...) sit in almost every clause: decoded,
not read. 8571 is under 60 %; 8567, 8568 and 8573 are between 60 and 75 %, under the 80 % of a partial reading.
- **8574 alignment.** The code stream starts after the whole first group 31630 (marker 3163 + one figure), because the clear word
  "haiti" follows that group on the form.
- **8571** stays burned for tests (held out for T2). With the added group and the pairs of #4387 the decode has 45 sure codes of 80.
- **Dockets of 8567-8569** (vol. 2 items 91, 94, 96, read on the facsimile): 銷假回和乞代奏由 (8567); 駐使事已遵陽電接洽，又預会應有
  敕諭由 (8568, cursive, our reading); 和会需員，請向法部員外郎施紹常參贊… (8569, cursive, our reading). They were aligned after
  decoding; no value is taken from them. 会 is kept as written on the dockets.
- **One-digit neighbours.** 0318 (8567, 續 5318), 6845 (its own value 誥, from V5-025, gives no sense here) and 0279 (8568, 駐 7845, 到 0299), 7756 (8570, 辦 6756), 3473 and 2421
  (8571, 會 3493, 時 3421) are each one figure from a sure value that the sense wants. The key is rebuilt, not the period book,
  so the one-digit rule (README Conventions, 14 Nov 2026) does not apply: they stay holes. (In the copy of 28 Dec 2026 the figure at 3473 and at 2421 can be read either way, [32]493 and [32]421. 會 and 時 are still counted as holes.)

## Remaining gaps
- 8569: [令] 0391 and the day [軫] 6272 (proposed) - blocker: workable; a parallel clear text with these codes in the same edition (vols. 2-9)
- 8574: [補] 4888, [送] 6653, [第] 5873 (proposed) and 餘 7636 (probable) - blocker: workable; a parallel clear text with these codes; 4888 and 6653 are also in 8570
- 8572: the day 江 2311 (probable) - blocker: workable; a parallel with 2311, or a settled order of the 水 zone
- 8567: 續 (first figure not legible) - blocker: illegible; the printed clear text has 續
- 8568: 駐 (sent as 6845), 洽 (2419), 到 (second figure unclear), 預 (7462, last figure faint), 敕 (sent as 2774, probably the code of 欲) and 畢 (last figure 3 or 8) - blocker: workable; the printed clear text has them; a second telegram with 2419 = 洽 or 7462 = 預 would settle that code
- 8570: 30 characters: 必, 地, 預 (probable), 25 by place and sense, 本 and 辦 (slips) - blocker: workable; more parallel clear texts; the convention titles need a clear copy of a Hong telegram that names them
- 8571: 26 characters; 會, 約, 此 and 時 have a doubtful figure, 3543 (or 3573) and 0759 after 和外部 have no value, and the sense of codes 59-62 is open - blocker: workable; the Waiwubu files (保和會) at the Institute of Modern History, Academia Sinica, may have the clear text
- 8573: 11 characters; codes 3, 5 and 8 have figures under brush strokes, 遵, 未, 文 and 副 a doubtful figure - blocker: illegible; the Waiwubu files may have the clear text
- 8573 group 9 (three figures under tick marks) - blocker: illegible; two human shape sheets (LZ1, LZ2) applied, this group left open; the copy of 28 Dec 2026 has [0?]7141
- 8571 row 3 col. 1 (the faded group) and 8571 g26 c1 - blocker: illegible; faded on the facsimile; the copy of 28 Dec 2026 has _745[27] and [32]3167, both still counted as holes

## Escalation
- [x] siblings: dockets 272-278 of vol. 3 and of vol. 2 items 91, 94, 96 read; six clear/numeric pairs in vols. 2 and 5 (issue #2596) checked on the images and used as key evidence; eight more pairs, five of them with the clear text printed in 清代軍機處電報檔匯編 vol. 31 (issue #4387, 27 Dec 2026)
- [x] clear-pages: the clear telegram of item 277 and the docket summaries checked; only docket 274 is a summary of a decoded text (8572)
- [x] known-keys: t331 (Bourdeau), hong7150 (Beling), PR #1873 strict table, Sa Yintu 2199 and the Paris 7157 quotation, Yao #2182 (kept as proposals), and the 午 book (qingwu1909: no decoded pair) tried
- [x] print: Wikisource period texts of two 1907 conventions (clauses 批准 / 入約 / 咨明和政府) and Tang 2005 (does not transcribe these telegrams) checked
- [x] key-rebuild: 29 values by radical place and context (K1), pre-registered and tested on held-out 8571: failed (p = 0.30), not used; the 37 context values of #2596 kept as proposals
- [x] retry: all eight decoded again with the key of 17 Dec 2026 after the image checks; 8569 and 8574 read in part, 8572 read; again with the key of 27 Dec 2026: 8569 read

## Transcription doubts
- 8573 g9 (?71??) - read: three figures unread; checked: image, decode, transcription; masked by tick marks, left open
- 8573 g4 c1, g6 c4 - read: 8, 5 (were ?); checked: image, decode, transcription, shape sheet LZ2 (10 options); codes 6718 and 5031 have no value in the key
- 8573 g14 c4, g17 c4, g18 c5, g20 c2 - read: 1, 1, 3, 6 (were 7, 1, 8, 1); checked: image, decode, transcription, shape sheet LZ2
- 8574 g2 c2-c4, g15 c1, g16 c4 - read: 8, 8, 8 (48886, was 48586), 6 (66409, was 16409), 5; checked: image, decode, transcription, shape sheet LZ2
- 8574 last group (38430) - read: 28420 (17 Dec 2026, proposed in #2596); checked: image, decode, transcription; figures 1 and 4 are open strokes that fit 2 or 3; 2842 有 is the day 25, which the form's date (the 6th) and the docket fit
- 8570 g77 c5, g56 c2, g129 c1 - read: 6 (51346, was 51344), 3, 7 (both confirmed); checked: image, decode, transcription, shape sheet LZ2; ‹3972› and ‹7756› stay without a value
- 8567 g11 c3 (82149) - read: 4 (82449; 17 Dec 2026, proposed in #2596); checked: image, decode, transcription; same open-top 4 as in 90446 beside it; gives 祥 4499 before the day code
- 8568 g20 c5 (30300) - read: 0 (kept); checked: image, decode, transcription; #2596 reads 5 (30305, code 0305, proposed 前) from a heavy stroke at the top right; not decided on the image, and the code stays a hole either way
- 8569 g15 (67621) - read: 67162 (17 Dec 2026, proposed in #2596); checked: image, decode, transcription; the last stroke is the upward tail of a 2, as in 16722 on the same form; gives 紹 5167 and 常 1629
- 8569 g21 (71466) - read: 74667 (17 Dec 2026, proposed in #2596); checked: image, decode, transcription; the 4 is written with an open top and the closing stroke is a 7; gives 陸 7174 and 速 6673
- 8571 row 3 col. 1 (missing group) - read: ????? (added 17 Dec 2026, found in #2596); checked: image, decode, transcription; a faded, underlined group before 01816; with it the form has 65 groups, as its header (Words 6?/65) says
- 8571 row 2 col. 2 (20794) - read: 70794 (17 Dec 2026); checked: image, decode, transcription; the first figure is a 7 with a dash under it
- 8571 row 2 col. 3 (34730) - read: 34730 (kept); checked: image, decode, transcription; the last figure lies under the g of "peking"; 34735 (proposed in #2596) cannot be told from the image
- 8571 row 4 col. 1 (35730) - read: 35430 (17 Dec 2026, proposed in #2596); checked: image, decode, transcription; crossed 4
- 8571 row 4 col. 4 (12033) - read: 12933 (17 Dec 2026, proposed in #2596); checked: image, decode, transcription; the long stroke is the tail of a 9; gives 此 2933
- 8571 g26 c1 (?3167) - read: ? (unread); checked: image, decode, transcription; left open
- V2-106 row 3 group 4 (parallel form, 43516) - read: 43516 as in #2596; checked: image, decode; the third figure may be 7 (43576); the clear form of V2-182 has 43516 for the same name (27 Dec 2026), so 5167 紹 is sure
- 8567 g9 (76360) - read: 7636?; checked: image, decode, transcription (the printed clear text); the last figure is not legible (28 Dec 2026, issue #4586)
- 8568 g7 (02211) - read: 02241; checked: image, decode, transcription (the printed clear text); gives 2419, which stands for 洽 in V3-206 too; the print has 洽 (28 Dec 2026, issue #4586)
- 8568 g11 (67349) - read: 6[23]349; checked: image, decode, transcription (the printed clear text); the second figure is faint: 2 by three of four AI readers who had only the scan, X by the fourth, 7 by none (cclodty/five-2812/plate.tsv); gives 7462 預, before 頒 7463 in stroke order, still counted as a hole; the print has 預 (28 Dec 2026, issue #4586)
- 8568 g16 (47468) - read: 47463; checked: image, decode, transcription (the printed clear text); four AI readers who had only the scan read 3 (cclodty/five-2812/plate.tsv); gives 7463 頒; the print has 頒 (28 Dec 2026, issue #4586)
- 8568 g20 (30300) - read: [38]0305; checked: image, decode, transcription (the printed clear text); gives 0305 前; the print has 前 (28 Dec 2026, issue #4586)
- 8568 g22 (27900) - read: 2[79]900; checked: image, decode, transcription (the printed clear text); the print has 到 (0299) (28 Dec 2026, issue #4586)
- 8571 g5 (34730) - read: [32]493[50]; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8571 row 3 col. 1 (?????) - read: _745[27]; checked: image, decode, transcription; four figures only, underlined by the clerk; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8571 g13 (35430) - read: 35[47]30; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8571 g27 (?3167) - read: [32]3167; checked: image, decode, transcription; gives 此; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8571 g36 (42421) - read: 4[32]421; checked: image, decode, transcription; gives 時; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8573 g2 (89415) - read: 894[21]5; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8573 g3 (57671) - read: [85]7671; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8573 g4 (87134) - read: [85]7[21]34; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8573 g6 (35350) - read: 353[53][90]; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8573 g7 (31698) - read: [32][17]698; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8573 g9 (?71??) - read: [0?]7141; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8573 g10 (67165) - read: 67265; checked: image, decode, transcription; two copies made apart agree (28 Dec 2026, issue #4586)
- 8573 g12 (46611) - read: [49]6611; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8573 g13 (13290) - read: 13[32]90; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8573 g16 (42298) - read: [43]229[18]; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)
- 8573 g18 (67403) - read: 6740[38]; checked: image, decode, transcription; [ab] = both figures possible, the first is used (28 Dec 2026, issue #4586)

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Lu Zhengxiang, Chinese minister at The Hague, to Ministry of Foreign Affairs, 1909](https://www.ww1ciphers.com/m/4201). 50% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Lu Zhengxiang, Chinese minister at The Hague, to Ministry of Foreign Affairs, 1910](https://www.ww1ciphers.com/m/4202). 50% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
