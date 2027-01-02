# qingwu1909: the Qing Foreign Ministry 午 (Wu) code book, partly recovered, and five Shanghai Opium Commission telegrams (catalogue 7142, 7146, 7147, 7151, 7152)

Status: in progress (not written up: 7142 is read in part, 232 of 247 body groups (93.9%) from the Ministry's decryption of the time (item 10) and the taotai's clear text (item 8), collated by hand on 20 Dec 2026, 3 groups short of the bar, every hole with a named blocker; the four others are decoded, not read: 44-59% of their groups with K1 and K5, a layer fixed by that collation that passed a stamped held-out test. All five telegrams, counting settled transcriptions only: K1 alone 456 of 1,291 groups, 35.3%; K1 and K5 743, 57.6%; see "Finish work of 20 Dec 2026"). The key is a partial reconstruction of the 午 book, a re-ordered four-figure telegraph code book
of the Qing Foreign Ministry; it is not a shift or digit substitution of the public standard telegraph code. Catalogue
7142 is known in full from the Ministry's own decipherment, quoted in its 咨 of Guangxu 34/7 (item 10); our key decodes
36% of its groups (88), and 86 of them agree with item 10 or with the taotai's clear text (item 8), counting 烟/煙 and
于/於 as the same; the other two, the signature 方 and 口 after it, stand outside both texts. The other four telegrams are decoded, not read (32-46% of groups with K1 alone, 44-59% with K1 and K5).

Three points first:
- **No timestamp.** Both held-out tests were written down and their key hashed before they were run, but the FreeTSA
  timestamp failed (HTTP 500, frozen/FREETSA_ATTEMPT.txt). The order of freeze and run rests on local file times only
  (9 Dec 2026 EST): test 1 key and plan hashed 04:15:02, run 04:15:46; test 2 plan and crib written 04:42:29, run
  04:42:50. The test 2 plan's hash entered the manifest only at 04:51, after the run.
- **One telegram seen in development.** Catalogue 7151 was decoded once with an early 150-entry subset of the key before
  the freeze. It is reported, but it is not part of the held-out set.
- **All readers are AI agents** (Claude). No person has checked the images.

## Documents

First Historical Archives of China (中國第一歷史檔案館), ed., 晚清國際會議檔案 (Guangling shushe, 2008), vol. 7, scanned on
Wikimedia Commons as `SSID-12447211_晚清國際會議檔案_7_part_NN.pdf`. Page numbers are PDF pages within each part. No
images are included.

| Catalogue | Item | Sender, date | Forms | Words field |
|---|---|---|---|---|
| (key source) | 133, telegram no. 267 | Duanfang to the anti-opium ministers, Foreign Ministry, Revenue Ministry, Nanking, Xuantong 1/1/28 (18 Feb 1909) | part 06 pp. 29-35 | 678 |
| (key source) | 134, attachment | Ministry's clear copy of no. 267 (抄錄兩江總督端方電文) | part 06 pp. 38-40 | |
| 7142 | 4 | Duanfang to the Foreign Ministry, Guangxu 34/7/18 (14 Aug 1908) | part 01 pp. 11-13 (cover p. 10) | 255 |
| (crib) | 8 | Shanghai taotai Cai Naihuang to Duanfang, Guangxu 34/7/17, clear copy (督院電報) | part 01 pp. 21-22 | |
| (Ministry's text of 7142) | 10 | Foreign Ministry 咨 to Duanfang, Guangxu 34/7: "光緒三十四年七月十八日接准電稱據滬道電稟日領函稱…" | part 01 p. 25 | |
| 7151 | 109, no. 90 | Opium commissioners, received Xuantong 1/1/7 (28 Jan 1909) | part 05 p. 4 | 114 |
| 7146 | 127, no. 196 | Liu Yulin and colleagues, received Xuantong 1/1/20 (10 Feb 1909) | part 06 pp. 8-9 | 135? |
| 7147 | 130, no. 220 | Liu Yulin and colleagues, received Xuantong 1/1/23 (13 Feb 1909) | part 06 pp. 19-20 | 175? |
| 7152 | 135, no. 273 | Duanfang, Xuantong 1/1/29 (19 Feb 1909) | part 06 pp. 42-46, part 07 pp. 1-2 (seven forms) | 684 |

Each telegram's address is in the public code (外務部鈞鑒, 外務部丞參堂均鑒 and so on) followed by 0582 = 午 (in 7147
and no. 267 by 0582 1378 = 午密, both in the public code); the body is in the 午 book. The cover of 7142 is marked 午.

## Transcription

Three AI readers worked from the Commons scans, each without seeing the others' readings:
- A, the agent that built the key, read all five telegrams in full and pp. 29-31 of no. 267.
- B, a helper agent, read everything blind and decoded nothing.
- C, a second blind helper agent, read pp. 31-35 of no. 267, the 79 groups of 7152 where A and B differ, and the year on
  the cover of 7142.

Files: transcription_A/, transcription_B/, transcription_C/. The comparison is in data/settled_<cat>.tsv, made by
scripts/compare.py and, for 7152, scripts/settle_third.py.

| Catalogue | Body groups | Settled by two or three readers | Unsettled |
|---|---|---|---|
| 7142 | 247 | 245 | 2 |
| 7151 | 103 | 103 | 0 (two groups A undecided, B's reading kept) |
| 7146 | 113 | 110 | 3 |
| 7147 | 162 | 154 | 8 |
| 7152 | 666 | 630 (44 settled by reader C) | 36 |

The hand confuses 1/4/9, 3/5/8, 0/6 and 2/7. No. 267 is the weakest image: pp. 31-35 are faint and partly struck out
(reader C marked 413 of 478 groups there as uncertain; those readings were not used to change the key), and even pp.
29-30 are faint in places (see the independent check below).

**Independent check (our own model check, a separate AI agent, Claude, 9 Dec 2026).** A checker that built none of this
fixed a sample by rule before opening the key (every group of no. 267 p. 29 and the first six rows of p. 30: 129 cipher
groups after 午密), read the groups itself and the clear copy (p. 38) itself, with a further blind agent reading the
clear copy:
- clear copy: the two blind readings agree on every character of p. 38 but one (臣/正 in 為正當辦法, settled 正 on the image);
- cipher, checker against reader B: 70 of 129 groups identical, 32 compatible (a digit unread by one of them), 27 differ;
- checker against K1, position by position: 70 identical, 32 compatible, 19 one digit off (all at faint groups the
  checker could not settle on the enlarged image), 4 different (美 9772 at p. 29 row 11 where 美 is 3773 twice elsewhere;
  止 5051 where K1 has 3151; 慮, 必 unreadable), 2 not in K1 (幫 unreadable; 韙, whose code 1876 K1 gives to 伏);
- one K1 entry is mislabelled: code 5880, which K1 gives as 預 (reader A's clear copy, data/T267_clear.txt, has 預 there), stands in the clear copy at 頒 (告已頒令與止進口; both
  blind readers and the enlarged image read 頒). key.tsv gives 5880 as 頒 (marked as a departure from the frozen file);
  K1's own 頒 = 4880 (grade B) is then doubtful. Code 5880 does not occur in the five telegrams.
- 7142 p. 11 (93 groups) read by the checker: 92 identical with the settled transcription (2 of the 4 differences are
  digits the checker left unread); decoded with K1 unchanged and aligned to item 8, 36 of 39 decoded groups fall on the
  same character and the other 3 on its variant form (烟 for 煙); in order: 稱禁烟事 … 各國 … 助中國 … 力 … 明年 … 各國 …
  派員會議烟禁事宜 (the inverted 烟禁 of the clear text reproduced) … 實 … 請查 … 明正在 … 國禁烟大會 … 美國 … 早.
- The settled transcriptions of the other telegrams were not re-read; the reading of no. 267 pp. 29-30 is only fair, so
  grade A in K1 means "read so on 267", not "certainly the book's code".

## Key (key.tsv; layers kept apart)

- **K1, frozen** (frozen/K1_wu_key.tsv, 314 entries, of which 299 graded A or B are used).
  - Source: no. 267 aligned with the Ministry's clear copy (`python3 scripts/nwalign2.py data/T267_clear.txt
    transcription_B/T267.tsv data/T267_seed_A.tsv 13 data/T267_align2.tsv`, then `python3 scripts/buildkey.py`, which
    writes data/K1_wu_key.tsv, identical to the frozen file). Inputs are reader B's blind readings plus A's readings of
    pp. 29-31 (data/T267_seed_A.tsv). The skip index 13 is the group 1378 (密) of 午密, which the clear copy omits.
  - A = at least two agreeing places, or clear on the image to reader A; B = one place; C = weak or losing a code
    collision (not used).
  - Two code collisions remain among the used entries: 4462 報/暗 and 8870 公/語 (both B). Removing them, 5880 and 1735
    changes no test verdict (coverage of 7152 0.292, coherence 0.235 against a null maximum 0.059; the others unchanged).
  - The clear copy differs from the cipher in a few places: it adds 雖 (美情形雖不同) and omits the 密 of 午密. In 頒令與止進口
    both the cipher (4202, the code of 與 in 中國與美) and the clear copy have 與 where the sense wants 禁.
- **K3, from a second pair** (data/K3_wu_key.tsv, 52 entries).
  - Source: 7142 aligned with item 8, the Shanghai taotai's clear telegram of the day before, which Duanfang forwards almost
    word for word. The Ministry's 咨 (item 10) quotes the same text as received from Duanfang.
  - M = the same code aligned to the same character at two or more places; S = one place next to a K1 match.
  - Derived only after K1 passed test 2 (below). Not itself tested on held-out text.
- **K2, inferred** (data/K2_wu_key.tsv, 12 entries used).
  - Corrections and one new character, inferred after the K1 test from repeated contexts in the five telegrams. Examples:
    賣 4991 from 專賣 eleven times; 辦 4922 from 議辦專賣 and 無切實辦法 (also 竭力舉辦 in 7142 against item 8).
  - Seven of the eleven corrections replace K1 entries graded A (已, 前, 此, 行, 辦, 賣, 洋), not only grade B. Each
    differs by one digit, in the confusions of this hand. Whether no. 267 really has the K1 codes (a slip of its encoder or
    of our readings) or the book has the K2 codes is not settled; the checker read 4911, 1910, 4122 and 0351 on p. 29-30
    where K2 has 4991, 1970, 4922 and 0356, but 5059 (K2) where K1 has 3059.
  - Probable only, marked { } in the reading. K1's codes stay active beside them.

**Suspect K1 entry: 1735 允.** In 7152 the code 1735 occurs twelve times, mostly in the pair 8170 1735, where 允 makes no
sense. It is shown as (允?) and counted as unread.

**Structure of the book.** Over short runs, characters keep the order of the public code (一 9141, 丁 9143, 三 9146,
不 9148; 分 1955, 切 1956), but blocks are moved and spaced. The structure is not regular enough to predict unknown codes,
and no code was assigned from it.

## Tests (frozen/, scripts/; inputs named by path within this folder)

frozen/MANIFEST.sha256 lists the frozen files; the SHA-256 of its first two lines (K1 and its plan) is
fde23c3ba66364c7abbc6dfd8e883eb4c09f328396a51e845e03b24d4f50ffe8, the imprint of the timestamp query frozen/manifest.tsq.
The plans name reader B's files by their working path `helper_B/T<cat>.tsv`; here they are transcription_B/T<cat>.tsv.

**Test 1, K1 on four unseen 午 telegrams** (frozen/PREREG_K1.md; scripts/heldout_test.py; output in
data/heldout_K1_stdout.txt).
- Input: reader B's blind transcriptions, primary reading only. Body = the groups after 午 (and 密).
- Measure: the share of adjacent decoded pairs that form a bigram found in the 267 clear copy. Null: 1,000 permutations of
  K1's code-to-character assignment.
- Pass mark, fixed in advance: at least the null maximum and at least three times the null mean; under 20 decoded pairs
  is undecided.

| Telegram | Body | K1 coverage | Pairs (hits) | Coherence | Null mean / max | Verdict |
|---|---|---|---|---|---|---|
| 7146 | 113 | 45% | 25 (8) | 0.32 | 0.006 / 0.08 | pass |
| 7147 | 161 | 40% | 27 (7) | 0.26 | 0.006 / 0.11 | pass |
| 7142 | 247 | 35% | 43 (18) | 0.42 | 0.007 / 0.14 | pass |
| 7152 | 566 | 31% | 53 (12) | 0.23 | 0.006 / 0.06 | pass |
| 7151 (development exposure, not counted) | 110 | 36% | 17 (6) | 0.35 | 0.006 / 0.12 | undecided |

All four held-out telegrams pass. The counts are small (7 to 18 bigram hits each). The 7152 run used the six forms reader
B had read at the time (transcription_B/T7152_as_tested.tsv); with form 5 (part 06 p. 46), read afterwards, coherence is
0.265 against a null maximum of 0.059 (not registered).

**Control added by the independent check (not registered; scripts/control_common.py, output data/control_common.txt).**
Could a key that only maps common codes to common characters pass this measure? Two controls on the same inputs: a rank
key (codes ranked by frequency in the telegram, K1's characters by frequency in the 267 clear copy) scores 0.00-0.04 on the
four held-out telegrams; 1,000 keys that shuffle K1's characters only within bands of ten of similar frequency score at
most 0.13-0.23 (mean 0.03-0.04), and none reaches the real key on any telegram. The measure is not passed by frequency
alone, though the margin is narrower than against free permutations (7147: 0.26 against 0.22).

Secondary checks, not part of the pass mark, with K1 alone:
- 7151 (not held out) closes 玉麟 and 7146 and 7147 close 麟 (Liu Yulin, the docketed sender). The 等 after it is K2,
  inferred from these closings; the group before 麟 in 7146 is read 6221 by both readers, one digit from 玉 7221.
- 7152 ends with 方 (Duanfang).
- The edition's captions fit the decoded subjects: 7151 美員憤于英員無心協助禁烟已將此情電告政府
  (K1 decodes 美會員 … 助禁烟 … 美政府·告); 7146 縮短洋藥土藥年限並行專賣 (縮短年限 … 進口); 7147 專賣烟膏及縮短年限
  (不能得效 … 中國禁烟); 7152 議辦專賣並擬請明降諭旨令內地于年底禁種 (先請明降·旨 … 禁種).

**Test 2, K1 on 7142 against the taotai telegram it forwards** (frozen/PREREG_K1_test2_item8.md; scripts/crib_test.py;
output in data/test2_7142_result.json).
- The crib is item 8, not used to build K1; 7142 itself had already been decoded in test 1. The crib was transcribed by
  reader A, who had seen that decode; an independent blind reading of item 8 agrees with it character for character
  (the only difference is 将来/將來).
- Result: 70 of the 88 K1-decoded groups (79.5%) fall on the same character as the aligned clear text, against a null
  mean of 4.3% and maximum of 14.8%. The pass mark was at least 50% and at least the null maximum: pass.

## Reading share (data/fractions.json, scripts/fractions.py)

Counted in code groups: one group is one character. The read bar for a group: the code is in K1 (grade A or B), except
1735. K3 and K2 are shown separately. For 7142 the K3 characters come from the clear text Duanfang forwards, so they are
probable, not read; the whole of 7142 is known from the Ministry's quotation (item 10).

| Telegram | Body | K1 | K1+K3 | K1+K3+K2 | State |
|---|---|---|---|---|---|
| 7142 | 247 | 35.6% | 67.2% | 74.9% | read in part; text known from item 10 |
| 7151 | 103 | 39.8% | 48.5% | 56.3% | decoded, not read |
| 7146 | 113 | 46.9% | 47.8% | 59.3% | decoded, not read |
| 7147 | 162 | 41.4% | 46.3% | 54.9% | decoded, not read |
| 7152 | 666 | 31.7% | 36.3% | 42.8% | decoded, not read |
| All | 1,291 | 35.6% | 45.5% | 53.0% | |

readings/SUMMARY.txt counts code 1735 as K1 and so shows 7152 at 33%/45% and all at 37%/54%.

## Finish work of 20 Dec 2026 (`finish_2026-12-20/`)

AI agent Claude Opus 5.5 with key-blind helpers (readers D and E, Claude Opus 5.5, given no readings); corrected the same day after an independent check by a separate Claude Opus 5.5 agent. No person has checked the images. Full account, files and rerun commands in `finish_2026-12-20/README.md`.

- **7142 collated by hand** with item 10 (the Ministry's decryption) and item 8 (for the passages item 10 leaves out): 232 of 247 body groups read (93.9%; `finish_2026-12-20/collation_7142/collation_manual_7142.tsv`). Further key-blind readings (D on eight disputed groups, E on four): 63 is 2923 查 and 245 is 7141 口; 144 (3583) and 237 (7527) are settled but stay holes as slips; 231 is unsettled (1853, 1553, 1653). The 15 holes: no clear text (5807 before 據, and the postscript 7386 5142 8104 3109, which the contributor reads 馬非均加口旁 from code order and sense); a faint digit the readers disagree on (2, 231); the encoder's slip or a mis-decoding (27: 5033 for 歷, 5033 being 擬 twice; 134: 8183 for 之; 144: 3583 for 覘, 3583 being 西 at 26; 237: 7527 for 飭, which is 9227 in K1 grade A; 214: item 10 writes 給 where the code is 起 at group 81, both texts agreeing there); and three codes that differ from a K1 grade-A code read on no. 267 (104 嚴 1789/1781, 126 似 1847/1807, 228 鈞 5430/4630).
- **K5**: the 141 codes the collation fixes (43 new; 1001 務 replaces K3-S 外; 97 confirm K1, K3 or K2). In `key.tsv` as layer K5-P. **1853 何** (replacing K3-S 蒞) is **provisional** and not counted: it rests on one faint group read 1853, 1553 and 1653 by three readers. K5 agrees with the contributor's key on all 137 codes both hold.
  - Held-out test, plan and inputs stamped by DigiCert (20:19:15 GMT) before the run (`finish_2026-12-20/tests/k4b_k5/PREREG_K5.md`), run on the K5 of 142 codes (1853 included): on 7146, 7147, 7151 and 7152, against bigrams of no. 267's clear copy and items 128 and 129 (not items 8 or 10), 17 of 88 pairs (0.193) against a permuted maximum of 0.080 and a random-code mean of 0.015: pass. After the run, not registered: without every code K2 ever held, 13 of 78.
- **K4 audited.** 10 of the 41 K4 values are wrong (`finish_2026-12-20/collation_7142/k5_compare.txt`): 5 are one-place slips at the end of the taotai's text, 示俾憑轉達至禱 (body 203-207: 2498, 3261, 4793, 8035, 9483), where item 10 has no 至禱; the other 5 (7126, 7110, 6105, 8429, 8478, body 145-155) are item-10 characters (報 次 日 函 詢) that the aligner placed across the passage item 10 leaves out (殆為覘吾意向對於此事是否踴躍), whose true characters item 8 gives (吾 向 對 踴 躍). 4 more are not fixed (1006, 3109, 5430, 8104). The 34 untested K4 values were tested against the new clear texts (stamped 20:10:40 GMT): 13 pairs, undecided by the registered rule.
- **AB-BA page-pair law** (stamped 20:05:27 GMT, `finish_2026-12-20/tests/abba/`): predicting the page of each K3 code from its nearest K1 neighbour in standard-code order gets the page pair right for 28.9% of 52 codes, against a shuffled-key maximum of 13.5%; but random pairings of the 100 pages do as well as AB with BA (mean 27.7%, maximum 34.6%), so the mirror is not supported. The 205 code-order values stay holes.
- **Structure** (plants, nulls, then the data; `finish_2026-12-20/structure/structure_results.txt`): pages group characters by radical, but the order inside a page carries no usable information. Leave-one-out bracketing of a known code between its known neighbours on its page holds it far less often than in plant books whose runs keep the standard order (94-99%, spans 3-6, at our data volume with 10% digit noise; plants of runs of 1-3 give 52-58%) and no better than within-page shuffles. Bracketing holds 10 of 24 (median span 68 codes), within-page shuffles 25-50%. No global relabelling of columns and rows fits (178, inside the range 120-212 of within-page shuffles; plants recovered, the column permutation exactly). No value is inferred from code order. Rerun after the check with K5 in place of the faulty K4 values.
- **Item 128** read a second time, blind (reader D): 589 of 592 characters agree with reader B (differences only in the recipients' names and a closing formula). Collated with 7146 it is not a parallel text: only short phrases are shared (洋藥進口, 各國會員, 縮短年限, 提議). No value taken.
- **Item 129** (part 06 pp. 12-17), Duanfang's clear telegram of Xuantong 1/1/21 (11 Feb 1909) to the anti-opium ministers, the Foreign Ministry and the Revenue Ministry on the monopoly, read twice, blind (readers D and E; 710 of 848 characters agree as first choices, 767 counting alternatives, 81 open; `finish_2026-12-20/sources/item129_settled_DE.txt`), and Duanfang's opening speech as printed in 申報 of 2 Feb 1909 (Wikisource): 7147 paraphrases one passage of each (中國非專賣不能禁煙 … 十年期滿 … 未能禁絕; 專賣不能行而禁烟之目的不能達). Not parallel texts; no value taken.
- **Unsettled groups**: reader E read the 22 unsettled groups of 7146, 7147 and 7152 that have a reading the key would decode; 11 are now settled by two readers, 11 stay open (`finish_2026-12-20/settlement/SETTLEMENT_E.tsv`).

| Telegram | Body | K1 alone | K1 + K5 |
|---|---|---|---|
| 7142 | 247 | 34.8% | 232 read by the collation (93.9%) |
| 7151 | 103 | 39.8% | 56.3% |
| 7146 | 113 | 46.0% | 57.5% |
| 7147 | 162 | 41.4% | 58.6% |
| 7152 | 666 | 31.5% | 44.0% |
| All | 1,291 | 35.3% | 57.6% |

The texts behind these figures are in `reading.md` and `finish_2026-12-20/decode/`, written by `finish_2026-12-20/scripts/write_texts.py` from the collation of 7142 and from the settled transcriptions.

(`finish_2026-12-20/scripts/count.py`, `count.json`: the settled transcription of each group, a group the readers disagree on counting as unread unless settled by reader E; K1 and K5 only; 7142 from its collation. The 35.6% of "Reading share" above took reader A's reading where readers disagreed.)

## Values and counts sent by Jason Yao (issue #2190, 14 Dec 2026)

Jason Yao (`yao`, with Gemini) answered the maintainers' five questions of 13 Dec 2026 with four tables, kept as sent in
`yao_2026-12-14/` (README there: files, what reproduces). **Nothing is merged: `key.tsv` and the reading shares in "Reading share" are
unchanged** (7142 35.6% with K1, all five 35.6%). No person has seen a scan; his replay script was not run (his tables were checked by
`yao_2026-12-14/verify_yao_2190.py`). He withdraws "100%" and the 95.89% headline, accepts the repository's hole rule (a value from code order and sense, a
clerk's slip and an open group are holes) and now counts strictly. His counts, not ours:

| Telegram | Groups | Fixed by a parallel text (his count) | Recomputed from his key and `data/settled_*.tsv` | Holes (his): code order / slip / open |
|---|---|---|---|---|
| 7142 | 247 | 232 (93.9%) | 230 (93.1%) | 9 / 5 / 1 |
| 7151 | 103 | 60 (58.3%) | 60 | 35 / 3 / 5 |
| 7146 | 113 | 65 (57.5%) | 64 | 43 / 3 / 2 |
| 7147 | 162 | 99 (61.1%) | 97 | 46 / 14 / 3 |
| 7152 | 666 | 289 (43.4%) | not recomputed (377 holes listed one by one, 243 + 91 + 43) | 243 / 91 / 43 |
| All | 1,291 | 745 (57.7%) | | |

The 95.82% and 95.89% in his text count 376 code-order groups and 116 slips as read; they are not a read share. 7142 has 15 holes by his count against our floor of 12 (5% of 247, at least 2), so it is
not read; three of its six slip and open positions (slips #3, #15, #124, #135, #238 and the open #145) settled on the scan would bring it to 12 holes and over (235 of 247 fixed). The gaps in the recount (two unsettled groups in 7142, a few
groups in 7146 and 7147 with no row in his key) are listed in the README there. His contradictions in 7142 are repaired as asked (3583 西 with pos 145 a hole, 5033 擬 / 5055 歷, 滬 1206 with pos 3 a hole, 由 6210
with pos 15 a hole, 之 9183 with pos 135 a hole, 馬非 literal); eighthball888 (credit name Luxia) caught four of the earlier errors (7135 同 against 7131 商, 4864 許 against 4868 詢, unflagged slips in 7152, the dispatch date
of 7152, 18 Feb 1909), all adopted by him. Both say they do not work together; this cannot be tested here.

**Open questions** (not decided; `yao_2026-12-14/conflicts_with_main.tsv`). His key has 431 rows and differs from `key.tsv` at six of the 187 codes both hold:
- 1001: `key.tsv` had 外 (K3-S, from item 8) against 務; taken as 務 on 20 Dec 2026 (K5). The collation of 7142 with the Ministry's text (item 10) already here (`item10_k4/results/align_7142_item10.tsv`, group 175)
  puts 1001 between 外 6153 and 部 4379 (外務部); item 8 has only 外部 there. His value is the one the collation gives.
- 1853: `key.tsv` had 蒞 (K3-S) against 何; 何 is now held as provisional (K5-provisional, not counted): the one group it rests on is read 1853, 1553 and 1653 by three readers. The same collation has 作何預備 at group 232; item 8 has 蒞滬. His value is the one the collation gives.
- 1735: `key.tsv` 允 (K1-B, already marked suspect above, twelve places in 7152 that do not fit) against 司. His value comes from code order only; it agrees with Luxia's chain 瑞藩司蔡道 (7219 5398 1735 5388 9404), which was not checked here.
- 6110: 乞 (K1-B) against 希, and 7274: 沉 (K1-B) against 盼; both of his values rest on code order and the sense (7152 pos 660, 7146 pos 109), neither is fixed by a parallel text.
- 0123: 減 (K1-B) against 减, the variant with 冫 (standard code 0409), which he keeps apart from 1299 = 減 (standard code 3253); a variant, not a conflict of sense.
- The 205 values that rest on code order and sense depend on one idea: each Wu page pairs with its digit-reversed page (AB with BA) in the order of the standard telegraph code. Tested on 20 Dec 2026 against the K3 codes of 7142 (see "Finish work"): the page prediction beats shuffled keys, the mirror pairing does not beat random pairings. Those values stay holes.
- 7152 gap list (`wu_2190_7152_gaps.tsv`): the 43 open groups (with the readers' transcriptions and scan places) are the first to look at on the scan.

## Catalogue notes (proposals; the maintainers edit the catalogue)

**7142: the date is Guangxu 34/7/18 (14 Aug 1908), not 1907.**
- The Ministry's 咨 (item 10, p. 25) opens 光緒三十四年七月十八日接准電稱據滬道電稟 and quotes this telegram.
- The handwritten cover (p. 10) reads 光緒卅四年 (two readers; the second gives 卅四 about 90%).
- The body forwards the Shanghai taotai's clear telegram, dated in its own date line 光緒三十四年七月十七日 (item 8,
  pp. 21-22), and the Ministry's reply is dated Guangxu 34/7/19 (item 9, p. 23).

The edition's caption (光緒三十三年七月十八日) and index give Guangxu 33; the catalogue has 1907-08-26.

**Other entries of this group.** 7144, 7145, 7148, 7150 and 7153 are in a different code book (marker 洪, 3163); 7143 has
no marker; 7149 (Wu Tingfang) is in five-figure groups. K1 decodes the 洪 telegrams at chance level (2-9% coverage).

## Prior readers and credits

- The Foreign Ministry's decoding clerks read these telegrams on receipt. For 7142 their text survives: the Ministry's 咨
  of Guangxu 34/7 (item 10) quotes the decrypted telegram. For the others the decrypts are not in the volume (7146's
  docket says 缺譯件).
- The First Historical Archives of China edited and published the facsimiles, the dockets and the captions. The clear
  copies used here (items 8, 10, 134) are in its edition.
- Jason Yao (`yao`, with Gemini, 14 Dec 2026, issue #2190): a key of 431 values with its basis, a table of 170 group changes, the 124 code-order groups, the gap list of 7152, and the repair of the 7142 contradictions;
  eighthball888 (credit name Luxia, not yet in contributors.json) audited the first version independently. Held apart in `yao_2026-12-14/`, not merged.
- Daniel Bourdeau, with an AI agent, catalogued the group on 7-8 Dec 2026 (research/sweep_2026-12-07_500_qing_shanghai
  and _followup). His catalogue entries and sweep notes record that 0582 reads 午 after the address and link the study below, that item 134 holds an explicit copy of Duanfang's telegram
  of the 18th (item 133, no. 267, the pair K1 comes from), that item 128 is a closely matching clear letter beside 7146,
  and that item 108 is printed in Sheng Xuanhuai's works.
- Reader D (a key-blind AI helper, Claude Opus 5.5, 20 Dec 2026) read items 128 and 129 and eight disputed groups of 7142; 申報 of 2 Feb 1909 (Wikisource transcription) printed Duanfang's speech.
- Wang Dong (王东), in 《新闻与传播研究》 2025 no. 3 (seen only as reposted on Sohu, https://m.sohu.com/a/1025340852_523187/,
  the link the catalogue gives), dates the 洪 book to 1902 and the 午 book to September 1906, both issued by the Foreign
  Ministry, and reports that a ring in 1906-08 worked out the 午 book by comparing cipher telegrams with texts printed in
  newspapers, the same kind of crib used here. As reported, the article prints no code table and decodes no telegram.
- No modern reading of any of these bodies, and no modern edition of the 午 book, was found (searches of 9 Dec 2026, in
  Chinese and English, for 午字本, 洪字本, 外務部密電本, the telegrams and the conference; not exhaustive: CNKI and the
  First Historical Archives' own catalogue were not searched).

## Remaining gaps

- 7142, 5 groups with no clear text: 5807 before 據 and the postscript 7386 5142 8104 3109 (the contributor reads 頃 and 篠? 馬非均加口旁 from code order and sense) - blocker: no-key-material; neither item 8 nor item 10 contains them, and code order cannot fix a value (tested 20 Dec 2026); a period decryption of the postscript or another 午 text with these codes
- 7142, 2 groups whose faint digit the readers dispute (body 2, four readers; body 231, three readers: 1853/1553/1653, so 1853 何 is provisional) and 36 unsettled groups of the other telegrams after reader E's reading (11 of them with a reading that would decode; `data/settled_<cat>.tsv`, `finish_2026-12-20/settlement/SETTLEMENT_E.tsv`), including the rest of the contributor's 43 open groups of 7152 - blocker: needs-physical-access; the Commons scan of the edition is the only image found; the First Historical Archives' originals would settle them
- 7142, 3 groups whose code differs from a K1 grade-A code read on no. 267 (嚴 1789/1781, 似 1847/1807, 鈞 5430/4630), and the one-digit conflicts between K1 and K2 - blocker: needs-physical-access; a better image of no. 267 pp. 29-35 (First Historical Archives of China); no other digitised copy found (Commons, Internet Archive, Wikisource searched 20 Dec 2026)
- 7142, 5 groups that are slips or mis-decodings of the time (body 27, 134, 144, 237, 214) - blocker: no-key-material; the written code is itself the encoder's slip (27, 134, 144, 237) or differs from the Ministry's decryption (214), so no source can make these read groups under the repository's rule
- 7151, 7146, 7147, 7152: 41-56% of groups have no K1 or K5 value (listed by `finish_2026-12-20/scripts/count.py`) - blocker: needs-physical-access; the Ministry's decryptions of these four telegrams are not in the volume (7146's docket: 缺譯件). They may survive in the Foreign Ministry archive (First Historical Archives of China) or in the Waiwubu files of the Academia Sinica Institute of Modern History Archives, whose online catalogue does not admit automated access; a person searching either for the Shanghai commission of 1909 would settle whether they exist. Items 128 and 129 and Duanfang's speech of 1 Feb 1909 were collated and are not parallel texts
- code 1735 (允? in K1; the contributor's 司, in 公司 ten times in 7152), 6110 and 7274 - blocker: no-key-material; code order and sense only, and code order cannot fix a value
- the 34 K4 values not tested on 11 Dec: tested on 20 Dec 2026 against new clear texts, undecided (13 pairs); 10 of the 41 K4 values were alignment errors (5 one-place slips, 5 placed across the passage item 10 leaves out) and are superseded by K5 - blocker: no-key-material; more 午 text with these codes
- item 129: two blind readings agree on 767 of 848 characters, 81 open - blocker: illegible; running hand on the only image; it is a paraphrase, not a parallel text, and no value rests on it

## 7142 collated with item 10; K4 tested (11 Dec 2026, Andrew Beling)

`item10_k4/README.md`. The pre-registration was written and stamped by DigiCert's RFC 3161 service before item 10 was
transcribed (19:26:58 GMT). Item 10 was then transcribed twice: one reader key-blind, 226 of 239 characters agreeing as
written, 5 left open. Its quotation was aligned with 7142's body, and K4 (41 values) was frozen and stamped (19:33:05
GMT) before the held-out test ran. The order of the steps after each stamp rests on local file times.
- Collation: 170 of 247 body groups face the Ministry's text, and all 58 K1-decoded groups among them give its
  character. The 77 others lie in passages the Ministry left out when quoting the taotai. Item 8 gives those
  passages, and its characters are what K1 decodes there. Duanfang's own closing is known only from item 10.
- Test: K1 + K4 on 7146, 7147 and 7152 gives 13 of 42 K4 pairs in the reference bigrams (0.310). Permuted K4 reaches
  at most 0.214, and random codes average 0.008: a pass by the registered rule, mainly on 7152 (11 of 27); 7146 and
  7147 are too short to decide alone. A check after the run (`item10_k4/scripts/k4_hits.py`) shows that all 13 hits
  involve 7 values K2 already held (0356, 1593, 3695, 3871, 4922, 6449, 7364), inferred earlier from these same
  telegrams, so for them the test is not held out; without them K4 gives 11 pairs and no hit. The test therefore does
  not support the 34 other values. The alignment does give those 7 K2 values independently of K2.
- K4 is not merged into `key.tsv`, and the reading shares are unchanged.

## Escalation

- [x] siblings: the volume index (vol. 1 part 02 pp. 20-39) checked for other 午 telegrams with clear copies (none in vol. 7 besides no. 267 and 7142); neighbouring items of each telegram opened; the 洪 telegrams separated
- [x] clear-pages: items 8, 10 and 134 found and used; items 128 and 129 read and collated on 20 Dec 2026 (not parallel texts)
- [x] known-keys: public standard code (Unihan kTaiwanTelegraph, kMainlandTelegraph) and simple shifts fail (also in the catalogue sweep); K1 decodes the 洪 telegrams at chance level
- [x] print: searched for modern editions and studies of the code books and the telegrams (see Prior readers); Sheng Xuanhuai's works print item 108 (catalogue 7150, a 洪 telegram); none of the 午 telegrams was found in print; 20 Dec 2026: 申報 of 2 Feb and 30 June 1909 (Wikisource) print Duanfang's speech and the Revenue Ministry's memorial on his monopoly plan, paraphrases only
- [x] key-rebuild: K3 from the 7142/item 8 pair, K2 from repeated contexts, kept as separate layers
- [x] retry: every telegram decoded again with K1+K3+K2 (readings/); 20 Dec 2026: 7142 collated by hand with items 10 and 8 (K5, tested), K4 audited, the AB-BA law and the book's structure tested with plants and nulls, items 128 and 129 and Duanfang's printed speech collated with 7146, 7147 and 7152, eight disputed 7142 groups read by a third key-blind reader

## Transcription doubts

All groups where the readers disagree are listed with every reading in data/settled_<cat>.tsv (status DIFF; those settled
by reader C are marked settled_AC or settled_BC). The doubts that bear on the reading:
- 6221 (7146, last line, before 麟) - read: 6221 (A and B; A also 7221); checked: image, decode, transcription (two readers); 7221 would give 玉, so the closing is 麟 with 玉 possible but unread
- 1735 (7152, twelve places) - read: 1735 by both readers; checked: image, decode; K1 gives 允, which does not fit; counted as unread
- 9772 (no. 267, p. 29 row 11 group 1, aligned to 美) - read: 9772 (reader B and the checker), 3773 as B's alternative; checked: image, decode, transcription (two readers); 美 is 3773 twice elsewhere; not used for the key
- 5880 (no. 267, p. 29 row 11 group 6) - read: 5880 (B and the checker); checked: image, decode, transcription; the clear copy has 頒 here (two blind readers), not 預 as in frozen K1
- 卅四 (7142 cover, p. 10) - read: 卅四 (readers A and C, and the checker); checked: image, decode (the body forwards a telegram dated Guangxu 34), transcription (item 10's date line)

## Scripts (run from this folder)

- `python3 scripts/nwalign2.py data/T267_clear.txt transcription_B/T267.tsv data/T267_seed_A.tsv 13 data/T267_align2.tsv`, then `python3 scripts/buildkey.py` rebuild the alignment and K1.
- `python3 scripts/compare.py <cat> [B file]`, then `python3 scripts/settle_third.py` for 7152.
- `python3 scripts/heldout_test.py 7146 7147 7142 7152 7151` reproduces test 1.
- `python3 scripts/crib_test.py 7142 data/item8_taotai_clear.txt 日領函稱` reproduces test 2.
- `python3 scripts/write_readings2.py` writes readings/; `python3 scripts/fractions.py` writes data/fractions.json.
- `python3 scripts/control_common.py 7146 7147 7142 7152 7151` runs the frequency control.

All of these were run twice from a clean copy by the independent check, with identical outputs, equal to the files here.

Public code table: Unicode Unihan (kTaiwanTelegraph, kMainlandTelegraph), data/ctc_unihan.json, built from Unihan.zip
(SHA-256 4c93ea9c1f636451729a840978f1667a53886af37ba854fdcce109721c63d43e).

## Review (maintainer, round 31, 9 Dec 2026)
- Integrated from PR #1616 (Andrew Beling, ajbeling, with AI agents); the 7142 date correction of issue #1620 is filed
  as a proposal in `research/catalogue_corrections_2026-12-07_ajbeling/catalogue_corrections.json`. The new
  `contributors.json` entry `fhac` (First Historical Archives of China) is kept.
- Not finished, so not written up: 7151, 7146, 7147 and 7152 are decoded, not read (32-47% of groups with K1); 7142 is
  read in part and its sentences rest largely on K3, which was taken from the clear telegram it forwards (item 8), so
  those characters are probable, not read. Gaps such as the collation of 7142 with item 10 and of 7146 with item 128 are
  work not yet done, not outside blockers.
- Test order: no RFC 3161 token (FreeTSA failed) and no issue comment, so the order of freeze and run rests on local
  file times only; the test 2 plan entered the manifest after its run. A later result needs a second proof (README
  Conventions, held-out tests); neither test is in `tools/holdout/` form.
- Outcome method kept for the key: key recovered based on adjacent plaintext (no. 267 and its clear copy, item 134, in
  the same volume). For 7142 the text itself is the Ministry's decipherment (item 10); when written up, 7142's entry
  should say so.
- Wikimedia Commons scans were not opened at review; transcriptions are AI readers' only.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Liu Yulin and colleagues to Foreign Ministry, 10 February 1909](https://www.ww1ciphers.com/m/4332). 50% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Liu Yulin and colleagues to Foreign Ministry, 13 February 1909](https://www.ww1ciphers.com/m/4333). 51% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Duanfang to Anti-opium ministers, Foreign Ministry and Revenue Ministry, 19 February 1909](https://www.ww1ciphers.com/m/4334). 50% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [anti-opium commissioners 禁烟專員, Shanghai, to Waiwubu 外務部, Peking, 28 January 1909](https://www.ww1ciphers.com/m/6984). 50% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
