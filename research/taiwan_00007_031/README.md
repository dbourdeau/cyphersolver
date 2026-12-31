# Telegram 002-090101-00007-031 (March 1927, code named 達密): pairs, and a renumbering of the public telegraph code

國史館 / Academia Historica, Taipei, volume 002-090101-00007. 楊樹莊 to 蔣中正, catalogued 13 March 1927; the form is marked Mamoi, 252 words. Two pages carry four-digit groups with a Chinese character written on or beside each one, so the sheets hold both the cipher and its plaintext. The address, in the public Chinese telegraph code, names the code: 達密 (6671 1378). Our own register had read 迭密 from the abbreviated 達; the number 6671 is 達 in the public code, and 迭 would be 6613.

**In one line.** The body is not in the public code and has no repeating additive key. The rule fixed before the copying **failed** its measure (26 of 60, bar 0.85). Afterwards we saw why: it lacked one feature. With that feature the rule fits 149 of 178 readable places, but it was found on these same sheets and has **not** been tested on another telegram.

## Measures fixed beforehand

Learned on page 2, measured once on page 3. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30; fewer than 12 cases, no verdict. The number of cases was counted before the measure.

| | agree | best shuffle | verdict |
|---|---|---|---|
| (a) same number, same character | 9 of 10 | 0.500 | **no verdict** (10 cases, 12 needed) |
| (b) additive key without carry, period 1 to 12 (period 1 kept) | 2 of 80 | 0.025 | **failed** |
| (c) best other link chosen on page 2, on characters absent from page 2 | 26 of 60 (0.433) | 0.017 | **failed** |

- On page 2, none of the twelve periods gives a single right group when each character is predicted from the others.
- Secondary count for (a), starting from the character and allowing one unread digit: 14 of 19 (0.737), failed.
- Without any key, the public code gives 0 of 178 body places; in the address it gives 7 of 7.
- The eight private rules known from other telegrams of these years (革密, 新革密, 戰密, 相密, 帷密, 集密, 平密, 參密) give 0 on page 2.
- The rule kept for (c): new page = 96 - page, one table for the tens digit, one for the units digit, on the public number minus one.

**What was known before the protocol.** The writer had opened page 2 and the top of page 3, had seen several numbers come back with the same character, and had noticed by eye that page numbers seemed to add up to 96. The idea behind (c) therefore came partly from page 3. The tables were learned by program from page 2 alone. The protocol and programs were hashed before any copying (`a03e3d804c58199ba14c9fc85784fba8fd34d2495ece875ab84217833e5a8943`, a local hash with no outside timestamp).

## The rule found afterwards (exploratory)

Take the public number minus one, and split it into page (two digits), tens, units.

- page: 96 - page
- units: table E
- tens: table E if the page is even, table O if it is odd

| digit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| E | 8 | 6 | 4 | 2 | 0 | 1 | 3 | 5 | 7 | 9 |
| O | 9 | 7 | 5 | 3 | 1 | 0 | 2 | 4 | 6 | 8 |

Examples: 令 is 0109, so 0108: page 01 gives 95, odd page, 0 gives 9, 8 gives 7: **9597**. 及 is 0644, so 0643: page 06 gives 90, even page, 4 gives 0, 3 gives 2: **9002**.

| | whole groups | with at most one digit unread |
|---|---|---|
| page 2 | 57 of 67 | 77 of 88 |
| page 3 | 64 of 80 | 72 of 90 |

In 200 shuffles of the public numbers the best is below 10 each time. With the two tens tables learned from page 2 alone, 52 of the 60 new characters of page 3 can be predicted, and 41 of them agree (0.788, still under 0.85). These are counts made after the fact, not a verdict.

## Places that do not fit

29 places, left as copied in `pairs.tsv`. In 16 of them a single digit differs. In others the rule points to a character that looks like the one copied, or sounds like it, which suggests a misread character rather than a wrong rule:

| group | copied as | the rule gives |
|---|---|---|
| 2639 | 閩 | 關 |
| 7631 | 臧 | 截 |
| 5522 | 看 | 省 |
| 4574 | 間 | 聞 |
| 9685 (beside 下, once) | 下 | 不 |
| 8748 | 鈞 | 均 |

These suggestions come from the rule, not from the image, and have not been checked against the sheet. Some misses may be slips of the sender or of the clerk.

## What this does and does not say

- Fact: the numbers and characters in `pairs.tsv` were copied from the two pages, by AI readers.
- Analysis: the rule explains most of the body, so this is a renumbered public code rather than a book without order.
- Hypothesis: that the rule is what 達密 means in general. Pages 97 to 99 of the public code do not occur here.
- Next test: telegrams 032 to 036 of the same volume, catalogued under the same sender. They were not used here. The rule was written down and hashed before they are opened. Our notes give another code name, 中密, for 032, so the rule may well not apply there.
- The message was readable without this work, since the characters are on the sheets. The running text is not given here.

## Earlier work

We searched `targets/`, `research/`, the catalogue and the leads of this repository for the item number, 楊樹莊, 迭密 and 達密, and our own notes on the Taipei telegrams. Nothing was found in the repository. In our notes only the misread name 迭密 appears, in the register entry for this item. We have not searched the printed literature.

## How it was copied

Two AI readers (Claude) per page, four in all, worked separately, with no table, no rule and no sight of another copy. A third reader per page read again the places in dispute or in doubt, without being told the values.

| | places | same group | same character | read again |
|---|---|---|---|---|
| page 2 | 97 | 87 | 93 | 33 |
| page 3 | 100 | 89 | 93 | 29 |

- Each digit and each character needs two readings that agree; otherwise it is `?`.
- The black ink often hides a digit, and some characters at the right edge of page 3 are cut off in our images.
- The characters are written on the numbers, so the copying of the numbers was **not blind to the characters**.
- No person has checked the copies. The readers are one model family and can share an error, and may know parts of the public code; they were told not to use it.

## Files

- `pairs.tsv`: the pairs sorted by group, `?` for what was not settled. Variant forms of a character are merged. `measured_c` marks the 60 places of measure (c).
- `key.tsv`: tables E and O.
- `replay.py`: recounts the figures; the shuffles of the measures (a) to (c) are not replayed. The public tables are `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition.

No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.
