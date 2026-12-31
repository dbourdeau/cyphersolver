# Telegram 118-010100-0048-014 (28 August 1927): the groups follow the public telegraph code, bar missed

國史館 / Academia Historica, Taipei. The catalogue gives 龔浩 as sender, 汪兆銘 and others as addressees, 28 August 1927. Two forms of the 中國電報局 with four-digit groups in blue and one brush character by each group, so the pairs of group and character can be compared with known codes. The sheet with the seal is page 1 of the archive's file; the sheet with the address is page 2.

**In one line.** The groups are mostly the *public* telegraph numbers of their characters, in the body as well as in the address, and none of the eight private rules we know gives a single group. The accord on the held-out page is 46 of 57 (0.807): **under the bar of 0.85 we had set, so the test failed** and we claim no verdict from it.

## The measure

Protocol hashed before the images were opened (local hash, no outside timestamp: `b41d17f45fb86e5ae83adf8de45d256a7fdd83374fee354dbee62f0a51914f06`). Page 1 chooses the rule, page 2 is held out and measured once. Unit: different settled pairs of group and character, whole group. Bar: 0.85, and the best of 200 shuffles + 0.30.

| | pairs | public number | accord | best of 200 shuffles | |
|---|---|---|---|---|---|
| page 1, used to choose | 62 | 56 | 0.903 | | not a test |
| **page 2, body, the measure** | 57 | **46** | **0.807** | 0.070 | **failed** (0.85) |
| page 2, first 20 places (address) | 8 | 8 | 1.000 | | too few |

The second half of the bar is passed (0.807 against 0.070 + 0.30), the first is not. The eight rules 革密, 新革密, 戰密, 相密, 帷密, 集密, 平密 and 參密 give 0 whole groups on both pages. Other telegrams of the same sender and days (0048-015, -016, -017) are in 新革密; this one is not.

## The 17 groups that differ

Nothing was corrected. Looked at after the measure, so exploratory:

- 10 are one digit away from the public number (愉 0938 for 1938, 給 1822 for 4822, 赴 6386 for 6384...). A slip in transmission, by the writer or by our readers would all look like this.
- Some are the public number of a character that looks or sounds like the one read: 5120 is 職 (read 賊), 5281 is 興 (read 奧), 1919 is 惟 (read 維), 3216 is 淆 (read 渚), and 6690, one of the ten above, is 遵 (read 道). Our copyists hesitated on several of these.
- 7402 is the number of 养 in one of the two public tables and not of 養.
- 7193, the number of 電, stands by 便 at one place, and 1783, the number of 從, by 重. We have no explanation.

The brush covers the last digit of many groups. Where both copies read the same three digits, these fit the public number in 33 of 42 pairs on page 1 (best shuffle 3) and in 4 of 5 in the body of page 2 (best shuffle 3; too few to say anything). Also counted afterwards.

## What this does and does not say

- The evidence points to a telegram sent in the public code, coded but not enciphered. The planned test does not confirm it at the level we asked for.
- There is no sign of a private renumbering or of a substitution table, so none was rebuilt.
- The text is not given here.

## How it was copied

Two copies of each page, each by a separate AI reader (Claude) who saw one page only, no table and no other copy; a third read the places where they differed, without being told the values. The two copies give the same group at 117 of 136 places and the same character at 134 of 136 on page 1; 82 and 96 of 102 on page 2. 83 groups (63 and 20) stay unsettled, most of them because the brush hides a digit, and are in no whole-group count.

- No person has checked the copies. All readers are the same model family and can share an error. They may know parts of the public code by heart; they were told not to use it, and we cannot prove that they did not.
- **Departure from the protocol.** It had left out groups equal to the public number, as address and signature. On opening the images to cut them we saw public numbers in the body of page 1. An addendum, hashed before any copying (`71f83fd0649a704285493244e192f4ef626782c5aca2f272d12a39c8309cc3fb`), added the public code as a ninth candidate and set the first 20 places of page 2 apart if no 密 or 鑒 marked the end of the address. The result was therefore expected, not a surprise.
- In line 9 of page 1 one copy had not counted a struck-out character; its places were shifted by one before the comparison.

## Files

- `pairs.tsv`: the settled pairs, sorted by group, with the number of places on each page. Misses are kept.
- `pairs_three_digits.tsv`: groups with one hidden digit (`?`), same in both copies.
- `replay.py`: recounts the figures. The public tables are `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition.

No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.
