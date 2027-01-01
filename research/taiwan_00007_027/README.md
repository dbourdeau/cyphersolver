# Telegrams 002-090101-00007-027 and -028 (April 1927): the 京密 code is a renumbering of the public telegraph code

國史館 / Academia Historica, Taipei, papers of 蔣中正 (Chiang Kai-shek). The catalogue gives 楊慶貞 as sender and 蔣中正 as addressee, 15 April 1927 for -027 and 19 April 1927 for -028 (forms dated the 14th and the 15th). By the catalogue, -027 is about naval vessels on their way to Dongliu (東流, Anhui). A character is written on or beside each four-digit group, so the sheets carry both the cipher and its plaintext.

**In one line.** Address and signature are in the public Chinese telegraph code. The body is in a private code, named 京密 in the address. A rule found on -027 alone gives the whole group of **40 of 45 characters** of -028 that do not occur in -027 (0.889; best of 200 shuffles 0.044; bar 0.85). It is a fixed renumbering, not a repeating additive key.

## The rule

Take the public number *n* of the character, m = n - 1, p = the hundreds of m, t its tens digit, u its units digit.

| | value |
|---|---|
| digits 1-2, p from 0 to 8 | 10(p + 1) + 9 |
| digits 1-2, p from 9 to 17 | 10(p - 8) |
| digits 1-2, p from 18 to 89 | with q = p - 18: 10(q div 8 + 1) + 8 - (q mod 8) |
| digit 3, by t | p even: `1920685347`; p odd: `8751243069` |
| digit 4, by u | p even: `3692580147`; p odd: `1372584609` |

Example: 軍 is 6511, so m = 6510, p = 65, and the group is 6171. `rule.py` works in both directions; the 9000 public numbers give 9000 different groups.

What is seen and what is extended: 50 of the 90 pages occur in the pairs that agree with the rule (42 on -027, 34 on -028). The others come from the formula. On -027 three digits of the tables had no example (even t = 8, odd t = 3, odd u = 4) and were filled by elimination before -028 was opened; -028 then has examples of all three, and they agree.

## The measures

Everything was learned on -027. Pairs, rule, additive key and programs were hashed before the writer opened the images or the copies of -028. Bar for each: at least 0.85, and at least the best of 200 shuffles + 0.30; fewer than 12 usable places, no verdict. Each was run once.

| measure on -028 | usable, counted beforehand | result | best shuffle | |
|---|---|---|---|---|
| 1. same number, same character as in -027 | 21 places, 15 numbers | **21 of 21** | 0.143 | passed |
| 2. repeating additive key, digit by digit without carry, period 1 to 12 | 72 places | **0 of 72** | 0.028 | **failed** |
| 3. the rule, whole group, characters not in -027 | 45 characters | **40 of 45** | 0.044 | passed |

- The additive key was the question first asked, after telegram 118-010100-0046-009. On -027 itself no period from 1 to 12 predicts any of the 77 body groups when the character is left out, so period 1 was kept by the tie rule only.
- 慶, 貞 and 率 are left out of the measures: they had been named to the writer as common to both sheets.
- In measure 3 the shuffles exchange the public numbers among the characters; the rule itself is not searched again in each shuffle.
- 團 was copied as 1044 and later as 1046. The protocol counts a character where it is first met. By distinct pairs the figure is 40 of 46 (0.870).

Counted afterwards, not tests: of the 45 characters, 10 are on pages of the public code never met in -027, and all 10 agree. The rule fits 72 of 77 body places on -027 (where it was found) and 69 of 75 on -028. No group carries two characters on either sheet. The public code fits none of the 152 body places. In 55 groups of -028 one or more digits are hidden under the ink; their visible digits agree with the rule in 40 (at most 5 when the characters are shuffled).

## Pairs that do not fit

Kept as copied, nothing corrected. The right-hand column is what the rule makes of the group; it comes from the rule, not from the image.

| item | group | copied as | the group under the rule |
|---|---|---|---|
| 027 | 2814 | 手 | 2609 本 |
| 027 | 4151 | 續 | 4921 績 |
| 027 | 5954 (twice) | 前 | 0469, a rare character; 前 would be 5950 |
| 027 | 6365 | 趕 | 6385 赶, the short form of 趕 |
| 028 | 4266 | 徑 | 4842 經 |
| 028 | 1046 | 團 | 0958 圜; 團 would be 1044 |
| 028 | 7153 | 領 | 7322 頎; 領 would be 7155 |
| 028 | 4775 | 雖 | 4315 確 |
| 028 | 2303 | 沃 | 3172 活 |
| 028 | 2319 | 注 | 3140 泮; 注 would be 2314 |

Our analysis: some look like a character miscopied by us (手 for 本), others like one digit misread or mistransmitted. We have not checked them one by one.

## What was known before the protocol

The writer had opened the two images of -027 and seen that several numbers come back with the same character, and that the differences with the public code are not constant. So measure 1 was expected to pass and measure 2 to fail. The protocol first asked for was to split -027 in two; it was replaced by the test on -028, a separate telegram, before anything was hashed. Protocol manifest `53c4f214c314b0e2e56944cbdf03fce8498ea15fd8d7e209e798172469d2f864`; manifest of the rule and key, made before -028 was opened, `a3a9293ee3efa4a00af9199bcf7a3c4b9fae402de3f23e0224a119134e339069` (local hashes, no outside timestamp).

## How it was copied

For each sheet two AI readers (Claude) copied separately, with no table, no rule and no sight of the other copy; a third read again the places in doubt without being told the values.

| | places | same group | same character | groups not settled |
|---|---|---|---|---|
| 027 | 94 | 92 | 91 | 1 |
| 028 | 151 | 129 | 149 | 60 |

- Most unsettled groups of -028 have a last digit hidden by the character. They are out of the measures and out of `pairs.tsv`.
- Struck places are left out by a rule written beforehand: six on -028 and one on -027, where one reader saw a character struck and rewritten.
- The character lies on the number, so the numbers were **not copied blind to the characters**. The sense helped with a few characters.
- No person has checked the copies. The readers are one model family and can share an error.

## Limits and earlier work

- Two telegrams, one sender, the same week. Both are readable without this work, since the characters are on the sheets; what is added is the code. The running text is not given here.
- 1378 is simply the public number of 密, so the ending 密 says nothing by itself about which code is used. Our local notes list 京密 also in the address of two telegrams to 汪兆銘 (118-010100-0004-065 and 118-010100-0009-013). We have not tested the rule on them, and one name may cover two codes.
- We found no mention of -027, of 楊慶貞 or of 京密 in `targets/`, `research/`, the catalogue or the leads of this repository (searched 31 December 2026). The literature on Chinese telegraph codes of 1927 was not searched.
- The rule is of the same kind as those of 革密, 平密 and 集密 (`targets/gemi1927`, `targets/pingmi1926`), which also renumber the public code by page, tens and units. None of the eight rules we had fits more than 1 of the 77 body groups of -027. Here the tables of the tens and units change with the parity of the page.
- The public code used is a modern table (`targets/sunyatsen/cn.csv`, `tw.csv`), not an edition of 1927.
- The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheets were opened with Brice Dudout's own reader's account. No image is included.

## Files

- `pairs.tsv`: the settled pairs of both sheets, sorted by group, misses kept. The place on the form is not given.
- `rule.py`: the rule, both directions.
- `replay.py`: recounts the figures from `pairs.tsv`.

Prepared with Claude agents, for Brice Dudout.
