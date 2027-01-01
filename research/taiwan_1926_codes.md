# The private codes of 1926 and 1927 in the Academia Historica, Taipei: which rule stands where

Overview by the maintainers, 31 December 2026, of the forty pull requests by Brice Dudout (#5687 to #5822) in the folders `research/taiwan_*`. The telegrams are in the papers of 蔣中正
at 國史館 (Academia Historica), series 002. On the sheets a decoder of the time wrote a Chinese character beside the four-figure groups. So a sheet holds cipher and clear text together:
what is found here is a **key**, not a new reading.

**How the codes work.** Each one is the public telegraph code with its pages, tens and units renumbered. A name before 密 at the head of the telegram says which code it is.

**What the figures mean.** They are our own count: distinct pairs of a group and a character with three or more settled figures, and how many of them the rule gives ("64/72" = 64 of 72 agree).
Where two copies of a sheet exist, two counts are given or the first copy is used. The author counts another way (the first place of each character), so the READMEs have slightly other numbers.
Every `replay.py` ran without an error. We did not see the images (they need a reader's account), so the copies are not checked.

**Result.** On every sheet at most one rule fits; about 35 rules were tried on each, and no other goes over 15%. The sheets are named by volume and item.

## Codes seen on several telegrams

| Code | Where the rule is | Sheets that fit | Together |
|---|---|---|---|
| 東密 | `taiwan_00002_wangjun` (first written in `taiwan_00007_1927` for 007 and 008) | 29 | 2241 of 2665 |
| 戰密 | `targets/gemi1927/zhanmi_018` | 19 | 1346 of 1694 |
| 師密 | `taiwan_00002_wangjun` (item 00002-003), `taiwan_zhang_tan` | 12 | 825 of 1062 |
| 希密 | `taiwan_zhang_tan`, tested in `taiwan_xi_mi_092` | 8 (one in two copies) | 451 of 546 |
| 勝密 | `taiwan_li_jishen` | 8 | 415 of 499 |
| 新軍密 | `taiwan_zhu_peide`, `taiwan_cheng_8`, `taiwan_li_zongren_3` (the same rule, written three times) | 6 | counts below |
| 京密 | `taiwan_00007_027`, tested in `taiwan_00007_033_034` | 5 | 347 of 396 |
| 傑密 | `taiwan_tan_00003_009` | 5 | counts below |
| 帷密 | `taiwan_00007_025`, `taiwan_wangjun_indep` | 4 | counts below; the sheet the rule was made from is not in the repository |
| 俊密 | `taiwan_wangjun_indep` | 3 | counts below |
| 新演密 | `taiwan_deng_yanda`, `taiwan_tang_3` | 2 | counts below |
| 革密, 新革密 | `targets/gemi1927` | 5 in `taiwan_0048_code1927` | counts below |

## Folder by folder

| Folder | Pull request | Rule and count |
|---|---|---|
| `taiwan_0048_code1927` | #5687 | 新革密: -015 50/52, -016 73/78, -017 24/30. 革密: -040 150/158, -030 48/65. Four of the five telegrams were already in `targets/gemi1927/xingemi_rule` |
| `taiwan_00007_wang` | #5698 | public code: -014 21/24, -016 31/32. No rule fits -015 |
| `taiwan_00007_1927`, `taiwan_00007_serie1` | #5700, #5738 | the same eight telegrams twice. Own rules: 002 80/97 and 83/99, 005 108/130 and 114/140, 006 92/108 and 91/117, 009 21/31 and 55/77, 010 54/71 and 55/73. 東密: 007 80/99 and 160/204, 008 36/60 and 79/111. Public code: 013 38/44 and 126/149 |
| `taiwan_00007_020` | #5702 | no rule of the series fits |
| `taiwan_00007_017_018` | #5713 | public code: 017 73/90, 018 64/74. Own rule: 019 146/175 |
| `taiwan_00007_027` | #5717 | 京密: 027 66/70, 028 58/64 |
| `taiwan_00007_023` | #5722 | own rule 60/73 |
| `taiwan_00007_031` | #5725 | own rule (達密) 130/159 |
| `taiwan_00007_033_034` | #5731 | 京密: 033 55/61, 034 83/103, 035 85/98 |
| `taiwan_00007_025` | #5733 | 帷密: 207/234 and 73/83 (replay only; the file has no public numbers) |
| `taiwan_00007_039` | #5734 | own rule 60/64 |
| `taiwan_00007_030_032` | #5736 | no rule fits 030 (30 pairs) or 032 (34) |
| `taiwan_00002_wangjun` | #5754 | 東密: 001 64/72, 002 112/138, 004 112/135, 005 35/47, 096 53/63, 097 172/185. 師密: 003 39/45 |
| `taiwan_chenyi` | #5757 | the page table of 00007-005: 045 24/35, 041 21/34, 042 14/17 (和密; pages missing from the table count as misses) |
| `taiwan_zhang_tan` | #5761 | 師密 053 83/90; 戰密 010 63/76; 希密 008 24/32 and 35/42 |
| `taiwan_wangjun_indep` | #5763 | 東密 on nine sheets of 王俊 (75 to 95%) and 00010-102 26/28; 師密 00008-035 19/25; 帷密 137/168, 48/56; 俊密 52/61, 33/39, 81/104 |
| `taiwan_xue_yue` | #5764 | 東密: 003 45/47, 051 82/91. Public code: 089 41/46 |
| `taiwan_26_008` | #5769 | 東密 111/120 |
| `taiwan_ye_chucang` | #5775 | public code 34/40, 41/47 |
| `taiwan_xi_mi_092` | #5781 | 希密 on seven sheets: 34/41, 15/19, 18/25, 64/70, 166/208, 68/77, 27/32 |
| `taiwan_li_zongren` | #5785 | 師密 00026-026 76/99; 黨密 92/103, on the sheet it was made from |
| `taiwan_cheng_bai` | #5786 | 東密: 066 79/109, 067 83/98, 103 51/66, 104 40/49. 戰密: 095 48/58, 105 63/75. 師密: 098 17/23, 106 46/58. Public code: 108 66/69 |
| `taiwan_yuan_zuming` | #5787 | own rule 97/117; second copy 55/62 |
| `taiwan_tang_shengzhi` | #5791 | 師密 76/106, 75/101 |
| `taiwan_tan_00003_009` | #5793 | 傑密 30/34, 37/42, 6/8, 18/26, 47/59; 戰密 00026-020 31/32; 師密 00002-044 12/15 |
| `taiwan_li_jishen` | #5794 | 勝密: 00026-004 40/48, 00002-024 80/89, -029 68/76, -038 28/38, -053 76/102, 00005-019 80/88, 00005-004 13/19, 00003-014 30/39. 戰密: 00011-017 108/155 |
| `taiwan_huang_shaohong` | #5795 | the table of 會密: 048 103/113 (its own sheet), 054 63/88 |
| `taiwan_deng_yanda` | #5796 | 新演密 93/128; 須密 51/72; both on their own sheets |
| `taiwan_he_yingqin` | #5797 | 戰密: 004 107/123, 00002-051 33/34, -042 20/30, -047 28/38. 東密: 027 142/165, 036 53/75, 037 18/19, 050 129/140. 師密: 047 65/75, 081 106/139, 088 156/196. No rule fits 082 (153 pairs) or 087 (122) |
| `taiwan_he_9` | #5800 | 戰密: 032 119/141, 023 39/45, 022 119/164, 037 40/44 |
| `taiwan_wang_boling` | #5803 | 師密 32/35 |
| `taiwan_tang_3` | #5809 | 新演密 80/92 |
| `taiwan_zhu_peide` | #5810 | 益密 155/179; 新軍密 00008-011 110/127 |
| `taiwan_cheng_8` | #5813 | 新軍密: 047 93/125, 017 74/88 and 79/92, 014 32/39 |
| `taiwan_li_zongren_3` | #5814 | 新軍密: 00003-013 76/97, 00002-011 23/26 and 28/31 |
| `taiwan_li_15` | #5818 | 戰密: 015 194/238, 014 85/105 |
| `taiwan_zhanmi_variant` | #5820 | 戰密: 014 85/105, 015 194/237, 017 111/159 |
| `taiwan_chen_mingshu` | #5821 | 師密 144/214, 149/205 |
| `taiwan_he_11` | #5822 | 戰密: 006 93/115 and 93/114, 007 109/150, 009 42/62 |
| `taiwan_junmi` | #5825 | 新軍密, one key: -021 91/101, -022 79/91, -027 143/200, -030 102/127, -032 134/144; -027 and -030 are weak copies, not another key |
| `taiwan_zhanmi_pool` | #5826 | 戰密, 17 telegrams already counted above, taken together: no shared variant found |
| `taiwan_niu_yongjian` | #5828 | 會密 (the table of #5795): 00003-007 87/108 and 73/99, 00003-003 12/20 |

Older folders of the same archive: `taiwan_0046_009`, `taiwan_0048_014`, `taiwan_kong_xiangxi_1927`.

## Read with care

- **Counted more than once.** 00002-011 stands in #5794, #5813 and #5814; the eight telegrams of volume 00007 in #5700 and #5738; 00011-014, -015 and -017 in #5794, #5818 and #5820. 00010-009 is a second copy of a message.
- **"Passed" and "failed"** in the READMEs, for sheets of one code, come from how well the figures can be read (about 80 to 98% agree), not from another key.
- **Rules made on the sheet they are counted on** ("own rule", "own sheet") are not tested. Some rules had seen a part of their test data; the READMEs say where.
- Some frozen tables named in #5814, #5818, #5821 and #5822 are not in the repository, so their zero counts cannot be run again.

## Open

- 新軍密: was each of the three rules written without sight of the others?
- No rule: 00007-015, 00007-020, 00007-030, 00007-032, and 082 and 087 of `taiwan_he_yingqin`.
- 益密, 黨密, 須密 and the own rules of single sheets need a second telegram.
- 帷密: the sheet the rule came from should be added.
- Folders under `targets/`, one per code, for 東密, 戰密, 師密, 希密, 勝密, 新軍密 and 京密. None was made yet.
