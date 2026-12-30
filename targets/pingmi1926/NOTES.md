# pingmi1926: the 平密 code of Wang Zhiping (王治平) to Yan Xishan (閻錫山), 1926

Status: key recovered as a rule, from telegrams deciphered at the time. 116-010108-0566-005 is **decoded, not read**: deciphered at the time, plaintext not found.

## Source

國史館 / Academia Historica, Taipei, papers of Yan Xishan. No image is included. All the telegrams are of 1926.

| Shelfmark | Date | Role | Places compared | Pairs kept |
|---|---|---|---|---|
| 116-010108-0568-014 | 25 January | phase 1; table | 164 | 88 |
| 116-010108-0568-019 | 2 February | **held out in phase 2** | 181 | 154 |
| 116-010108-0568-028 | 13 February | table | 240 | 219 |
| 116-010108-0568-032 | 21 February | table | 168 | 129 |
| 116-010108-0568-040 | 10 March | table | 139 | 131 |
| 116-010108-0568-047 | 28 March | table | 235 | 212 |
| 116-010108-0569-005 | 29 April | table | 319 | 235 |
| 116-010108-0614-012 | 21 July | table | 240 | 181 |
| 116-010108-0614-043 | 3 August | table | 243 | 190 |
| 116-010108-0615-002 | 8 August | **held out in phase 2** | 81 | 79 |
| 116-010108-0634-012 | 16 October | table | 29 | 29 |
| 116-010108-0566-005 | 16 May | target, no plaintext | 105 | none |

The dates come from the catalogue and the slips. 0566-005 is a message of Wang Zhiping relayed by Kong Fanwei (孔繁霨) and Li Demao (李德懋).
"Pairs kept" are the places where two independent copies give the same four digits and the same character: 1,647 in all, 590 different groups.

## The rule

Take the public telegraph number *n* of the character, m = n - 1 and p = m div 100.

| digit | value |
|---|---|
| 1st | (p div 9) + 1 |
| 2nd | (p mod 9) + 1 |
| 3rd | `0864297531`, indexed by the tens digit of m |
| 4th | `2468013579`, indexed by the units digit of m |

Example: 軍 is 6511, so m = 6510, p = 65, and the group is 8382. `rule.py` does both directions. SHA-256 of `rule.py`:
`b10e03ad37821f468e26bc4a62a6c3ff96f2be782712e264f6973396eb4d636d`. It is a clean rewrite of the program frozen before phase 2 (`scripts/mesure.py` in
`GEL-3-CRITERE.sha256` and `GEL-6-CRITERE2.sha256`), which held local paths. Both give the same result for every number and every group.

`key.tsv` lists the 590 groups. `public_number` is `-` for five characters absent from the public tables (欵 粵 蘊 衛 陝). Variants were merged
before counting, so 溤 stands for 馮 and 竝 for 並 and 并. 514 of the 590 groups follow the rule; the 76 others are kept as read. Eighteen
groups of the table of the nine have two characters (`verification/table_nine.tsv`); `key.tsv` keeps the more frequent one, or the first met when equal.

## Phase 1: failed

The rule was found by looking at one pair, 0568-014. Criterion `CRITERE.md`, hashed before the measurement:

- M1, fit on that pair: 73/89 = 0.820, bar 0.85, best control 0.045. **Failed.**
- M2, share of the characters of 0566-005 that belong to a vocabulary of the same papers: 30/95 = 0.316, bar 0.50, best control 0.126. **Failed.**

The bars were not changed, and the rule was frozen as it stood.

## Phase 2: passed

A new criterion, `CRITERE-PHASE2.md`, was hashed before the measuring agent opened the new images. Two telegrams were drawn by hash (`TIRAGE.txt`) and
held out. Two independent copies of each telegram were hashed before comparison.

- **M3, the rule, whole groups: 222/229 = 0.969**, best of 200 shuffles 0.026. By telegram: 147/153 and 75/76.
- **M4, the table of the nine others: 166/167 = 0.994**, best of 200 shuffles 0.036. The one miss is 9563, 魯 for 曹.

The key is stable from January to October: 158 groups common to both halves of the year, 1 disagreement (9563).

**Characters the table had never met.** Of the 229 occurrences, 52 have a character absent from the table of the nine. The rule gives
48 of them (0.923), or 41 of 45 different pairs. This is where the rule adds something to the table. It was counted after the measurement and had
no bar. If characters seen by only one of the two copies of the nine are also removed, 35 of 39 remain (31 of 35 different pairs); that
count needs the full copies, which are not here.

**The seven misses of M3**

| telegram | character | read | rule | remark |
|---|---|---|---|---|
| 0568-019 | 回 | 1244 | 2144 | twice; first two digits exchanged |
| 0568-019 | 初 | 1528 | 1526 | last digit |
| 0568-019 | 皖 | 5882 | 5682 | second digit |
| 0568-019 | 總 | 6569 | 6589 | third digit |
| 0568-019 | 遂 | 8491 | 8497 | last digit |
| 0615-002 | 蓋 | 5621 | 7291 | 5621 is the group of the variant 葢 |

## What the rule does not cover

- **Public numbers above 8100: not attested.** There p is 81 or more and the first digit would be 10. The modern tables have such numbers (up to 9798), but no
  character kept in the eleven telegrams needs one. The highest attested is 7893 (龍). We do not know what the code did with them. Pages p = 12, 79 and 80 are not attested either.
- The rule never puts 0 in the first or second place. Two such groups were read, once each: 0661 叩, which is simply its public number, and 3062 李, where the rule gives 3962.
- In 0566-005 three groups are in the table against the rule: 2191 圍 (rule 圖), 8990 佳 (rule 隹), 6382 軍 (rule 籫).

## 116-010108-0566-005

105 private groups. The table of the eleven covers 40 (38%), against 73% and 68% for the held-out telegrams with the table of the nine. With the rule, 93 have a character
and 12 are holes. Only 29 characters are sure, and only short runs follow: 成見等, 兄已允, 已於□日, 反攻已被□軍擊退云. See `0566-005_partial.md`.

**This was not a blind test.** The telegram had already gone through the rule in phase 1, and there is no plaintext to check it against.

## The other 平密

The 20 level-1 pairs of 平密 in `targets/yanxishan` (116-010108-0725-028, #4800) belong to another code with the same name: 14 of their characters are also
in our table, no group is compatible, and none of the 20 follows the rule.

An error of use, as it happened: the agent used these 20 pairs before learning that they were to be kept aside. It compared them in phase 1, tried the rule on them (0 of
40, levels 1 and 2), and their characters, without the groups, were part of the vocabulary of M2, which failed. They had no effect on the rule or on phase 2.

## Transcription doubts

- 76?5 (0566-005 p. 2, line 2, group 4) - read: 7635 or 7675; checked: decode; open
- 29?5 (0566-005 p. 2, line 5, group 8) - read: 2975 or 2935; checked: decode; open
- 25?6 (0566-005 p. 2, line 7, group 4) - read: 2576 or 2536; checked: decode; open
- 36?? (0566-005 p. 2, line 8, group 3) - read: 3627 or 3679; checked: decode; open
- 753? (0566-005 p. 2, line 10, group 7) - read: 7533 or 7537; checked: decode; open
- ?2?0 (0566-005 p. 2, line 12, group 8) - read: ?230 or ?250; checked: decode; open
- 291? (0566-005 p. 3, line 2, group 5) - read: 2917 or 2913; checked: decode; open
- the other doubtful digits of 0566-005 are marked in `0566-005_groups.tsv`; none was settled by a person

## Limits

- All readings are by AI agents. No person checked them. The readers of the pairs could see the plaintext; the readers of 0566-005 saw neither the pairs nor any plaintext.
- The measurements count only the places where both copies agree. They test the rule, not the quality of the copies.
- The hashes are local. No outside timestamp shows that the criterion came before the measurement; the order rests on our own record.
- Another agent had opened these items earlier to list them (date, code name, length). It took no part in the measurement.
- The public code is a modern table, not an edition of 1926.
- The captures stop before the foot of most pages, and 0615-002 and 0634-012 are captured only in part.

## Files and replay

`python replay.py` recounts every figure above that can be recounted from this folder. `verification/measure_phase1.py` and
`verification/measure_phase2.py` replay the two measurements. The files in `verification/frozen/` are kept as hashed, in French. The original programs and the full copies are
not included: the programs hold local paths, and the copies would give the plaintext telegrams entire. Manifest lines naming them cannot be checked here. The pairs published are
sorted by group; the shuffles of M3 and M4 therefore start from another order, and their best control differs slightly from the frozen 0.026 and 0.036.

## Remaining gaps

- 0566-005: 12 holes, and 53 characters that rest on the rule alone - blocker: illegible; the full page images or the plaintext of the time would settle them
- public numbers above 8100 - blocker: no-key-material

## Credits

國史館 / Academia Historica, Taipei: the documents. The clerks of 1926: the plaintexts written on the telegrams. Brice Dudout, with Claude agents: copies, table, rule and tests here, and the
pairs of #4800 and #4974. Daniel Bourdeau: the public code tables in `targets/sunyatsen`, and the maintenance of `targets/yanxishan`.
