# qingwu1909: finish work of 20 Dec 2026

Work of 20 Dec 2026 by an AI agent of ours (Claude Opus 5.5), with key-blind helpers (reader D, then reader E after the independent check; both Claude Opus 5.5, neither given any reading), for
Andrew Beling. Corrected the same day after an independent check by a separate AI agent of ours (Claude Opus 5.5). No person has checked the images. Everything here answers the "Remaining gaps" of `../NOTES.md`.

## Result

- **7142 collated by hand, group by group,** with the Ministry's decryption of the time (item 10) and the taotai's clear telegram that it forwards (item 8).
  - Item 8 supplies the passages that item 10 leaves out.
  - 232 of 247 body groups are read (93.9%), 3 short of the 95% bar (235). Each of the 15 holes has a named blocker (below).
  - Files: `collation_7142/collation_manual_7142.tsv`, made by `collate_manual.py`.
- **K5: 141 codes fixed by that collation.**
  - Of these, 43 are new; 1001 is 務, not 外 (a K3 correction); the other 97 confirm K1, K3 or K2.
  - 1853 何 (K3 had 蒞) is **provisional** and not counted: it rests on one faint group (body 231) that three readers read 1853, 1553 and 1653.
  - K5 passed a held-out test, stamped before the run, on 7146, 7147, 7151 and 7152, scored against clear texts that K5 was not built from:
    - 17 of 88 pairs (0.193). Permuted keys reached at most 0.080; random codes averaged 0.015.
    - A check after the run, not registered: without every code K2 ever held, the score is 13 of 78.
  - The test was run on the K5 of 142 codes, before 1853 was found doubtful (`tests/k4b_k5/K5_frozen.tsv`).
  - K5 is in `../key.tsv` as layer `K5-P` (1853 as `K5-provisional`).
  - K5 agrees with Jason Yao's key on all 137 codes the two share.
- **The read share of the five telegrams rises from 35.3% (K1 alone) to 57.6% (743 of 1,291 groups)** (`scripts/count.py`, `count.json`). The count takes each group's settled transcription (a group the readers do not agree on is unread unless `settlement/SETTLEMENT_E.tsv` settles it), counts K1 and K5 only, and counts 7142 from its collation, so that groups where a key value contradicts the period texts stay holes. The figure of 35.6% given before counted reader A's reading where readers disagreed. By telegram:

  | Telegram | K1 alone | K1 + K5 |
  |---|---|---|
  | 7142 | 34.8% | 232 of 247 read by collation (93.9%) |
  | 7151 | 39.8% | 56.3% |
  | 7146 | 46.0% | 57.5% |
  | 7147 | 41.4% | 58.6% |
  | 7152 | 31.5% | 44.0% |

- **K4 corrected.** 10 of its 41 values are wrong:
  - 5 are one-place slips at the end of the taotai's text, 示俾憑轉達至禱 (body 203-207), where item 10 has no 至禱.
  - 5 (7126, 7110, 6105, 8429, 8478, body 145-155) are item-10 characters (報 次 日 函 詢) that the aligner placed across the passage item 10 leaves out (殆為覘吾意向對於此事是否踴躍); item 8 gives the true characters 吾 向 對 踴 躍.
  - The full list is in `collation_7142/k5_compare.txt`.
  - 4 more values (1006, 3109, 5430, 8104) are not fixed by the collation.
  - The 34 K4 values that had not been tested were put to a stamped test against new clear texts. It was **undecided**: 13 pairs, under the registered 20.
- **The AB-BA page-pair law was tested** (`tests/abba/`, stamped before the run):
  - The page of a code can be predicted from its neighbours in standard-code order better than with shuffled keys. The page pair is right for 28.9% of 52 K3 codes; shuffled keys reach at most 13.5%.
  - **The mirror itself fails.** Pairing page AB with BA does no better than random pairings of the 100 pages (mean 27.7%, maximum 34.6%).
  - The 205 code-order values therefore stay holes.
- **Structure of the book.** Plants first, then nulls, then the real data (`structure/`, `scripts/`):
  - Numbers below are from the rerun after the independent check, with K5 in place of K4 in the pool (`structure/structure_results.txt`).
  - **Pages are grouped by radical.** The nearest neighbour in standard-code order gives the right page 50% of the time.
  - **The order within a page carries no usable information.** Take each known code, leave it out, and bracket it between its known neighbours on the same page:
    - The bracket holds the true code 10 times in 24, with a median span of 68 codes.
    - Within-page shuffles give 25% to 50%.
    - Plant books whose runs keep the standard order (runs of 2-25) give 89-99%, with spans of 4-8, at the same data volume, with or without 10% digit noise; plants of runs of 1-3 give 50-51%.
  - **No global relabelling of columns and rows** (the 辰密 kind) fits:
    - Real score 178, inside the range of 10 within-page shuffles (120-212).
    - Plants were recovered with scores of 596-601; the column permutation came back exactly, the row permutation in part.
  - So no value can be inferred from code order.
- **New sources.**
  - Item 128 was read a second time, blind (reader D): 589 of 592 characters agree; the differences are in the recipients' names and a closing formula. Collated with 7146, it is not a parallel text: only short phrases are shared (洋藥進口, 各國會員, 縮短年限, 提議). No value was taken from it.
  - Item 129 had not been used before. It is Duanfang's clear telegram of Xuantong 1/1/21 (11 Feb 1909) to the anti-opium ministers, the Foreign Ministry and the Revenue Ministry, about the monopoly (part 06 pp. 12-17, 848 characters). Two blind readings (D, and E after the check) agree on 710 characters as first choices and on 767 counting each reader's alternatives; the 81 others stay open (`sources/item129_settled_DE.txt`). Reader E found the running hand hard (181 doubtful cells).
  - Duanfang's speech at the opening is printed in 申報 of 2 Feb 1909 (Wikisource).
  - 7147 paraphrases one passage of item 129 and one of the speech: 中國非專賣不能禁煙 … 十年期滿 … 未能禁絕, and 專賣不能行而禁烟之目的不能達. These paraphrases support Jason Yao's 7291 目 at one place, but they are not parallel texts, and no value was taken from them.

## The 15 holes of 7142 and what would settle them

| Groups (body index) | Why open | What would settle it |
|---|---|---|
| 0 (5807), 240 (7386), 243 (5142), 244 (8104), 246 (3109) | No clear text: a formula word before 據 and the postscript, which Jason Yao reads 馬非均加口旁 from code order and sense | A period decryption of the postscript. It is not in the volume. |
| 2 (1006 or 1306; 滬 is 1206 elsewhere), 231 (1853, 1553 or 1653; item 10 何) | The readers disagree on a faint digit on the only image (four readers on 2, three on 231) | The First Historical Archives' original, or a better photograph |
| 27 (5033 for 歷), 134 (8183 for 之), 144 (3583 for 覘; 3583 is 西 at 26), 237 (7527 for 飭; 飭 is 9227, K1 grade A), 214 (6371: item 10 writes 給; the same code is 起 at 81, where both texts agree) | The written code is the encoder's slip, or the Ministry's text differs from the code | Nothing: holes by the repository's rule |
| 104 (1789 嚴), 126 (1847 似), 228 (5430 鈞) | 7142's code differs from a K1 grade-A code read on no. 267 | A better image of no. 267 (pp. 29-35), to see whether K1 misread these |

Further key-blind readings settled four groups: 63 is 2923 查 (B and D), 245 is 7141 口 (A and D), 144 is 3583 (A, B and E) and 237 is 7527 (B, D and E); the last two stay holes as slips. 231 became unsettled (E reads 1653). See `collation_7142/SETTLEMENT_7142.tsv`, `sources/D_groups_7142.tsv` and `sources/E_groups.tsv`. Reader E also read the 22 unsettled groups of the other telegrams that have a reading the key would decode: 11 are now settled by two readers, 11 stay open (`settlement/SETTLEMENT_E.tsv`).

## How to rerun

- `python3 -X utf8 -I collation_7142/collate_manual.py`, then `python3 -X utf8 -I collation_7142/k5.py`: the collation, the count and K5.
- `python3 -X utf8 -I scripts/count.py`: the shares by layer (`count.json`).
- `python3 -X utf8 -I tests/replay.py`: rebuilds the frozen layout in a temporary folder, checks every manifest and reruns the AB-BA, K4b and K5 tests. All three must say `same`.
- Each prereg's manifest was stamped by DigiCert's RFC 3161 service before its run:

  | Test | Prereg | Stamp (GMT) | Token |
  |---|---|---|---|
  | AB-BA | `tests/abba/PREREG_ABBA.md` | 20:05:27 | `tests/abba/manifest.digicert.tsr` |
  | K4b | `tests/k4b_k5/PREREG_K4b.md` | 20:10:40 | `tests/k4b_k5/manifest.digicert.tsr` |
  | K5 | `tests/k4b_k5/PREREG_K5.md` | 20:19:15 | `tests/k4b_k5/manifest_K5.digicert.tsr` |

  To read a token: `openssl ts -reply -in <tsr> -text`.
- Structure tests:
  - `python3 -X utf8 -I scripts/pool.py`. Set `UNIHAN_DIR` to fill the radical columns; nothing else depends on them.
  - `python3 -X utf8 -I scripts/perm_search.py [seed|plantN]`, `python3 -X utf8 -I scripts/interp.py 10` and `python3 -X utf8 -I scripts/plants.py`.
  - The outputs are in `structure/structure_results.txt`.

## Limits

- The K5 test was planned after the K4b test had run, and after earlier decodes of the held-out telegrams had been seen (with K1, K3 and K2).
- The values of K5 come only from 7142.
- Item 129 serves only as a reference text in the K4b and K5 tests, in reader D's reading (frozen before reader E read it).
- 38 groups of the five telegrams remain unsettled on the only image (12 of them would decode under one reading).

## Credits

- The Foreign Ministry's decoding clerks, whose decryption of 7142 survives as item 10.
- The Shanghai taotai Cai Naihuang's office, for the clear telegram (item 8).
- The First Historical Archives of China, which edited the volume.
- Daniel Bourdeau's sweep notes, which named items 128, 129 and 134.
- Jason Yao (`yao`), whose key the collation confirms on 137 codes, and eighthball888 (Luxia), who audited it.
- The 申報 of 2 Feb 1909 (Wikisource transcription), which printed Duanfang's speech.
